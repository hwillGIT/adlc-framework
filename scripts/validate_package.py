#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate the ADLC files without running agents or changing project state.

The validator reads YAML, local schemas, and Markdown links. It rejects duplicate
keys, aliases, unknown fields, broken references, and unsupported readiness
claims. It cannot authenticate people or verify external test evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError


class PackageError(ValueError):
    """Report a malformed package file or an unsafe local reference."""


@dataclass(frozen=True)
class PackageDocument:
    """Hold a parsed YAML record and the file that supplied it."""

    path: Path
    data: dict


@dataclass(frozen=True)
class ValidationReport:
    """Describe inspected files, inspected schemas, and validation failures."""

    yaml_files: int
    schemas: int
    failures: tuple[str, ...]

    @property
    def passed(self) -> bool:
        """Return whether all performed checks passed."""
        return not self.failures


def reject_duplicate_keys(node: yaml.Node) -> None:
    """Reject duplicate or non-string mapping keys before values are loaded."""
    if isinstance(node, yaml.MappingNode):
        names: set[str] = set()
        for key, value in node.value:
            if not isinstance(key, yaml.ScalarNode) or key.tag != 'tag:yaml.org,2002:str':
                raise PackageError('YAML mapping keys must be strings')
            if key.value in names:
                raise PackageError(f'Duplicate YAML key: {key.value}')
            names.add(key.value)
            reject_duplicate_keys(value)
    elif isinstance(node, yaml.SequenceNode):
        for child in node.value:
            reject_duplicate_keys(child)


def load_document(path: Path) -> PackageDocument:
    """Read one YAML mapping with safe tags, unique keys, and no aliases.

    Raises:
        PackageError: The file is too large or uses an unsupported structure.
        OSError: The file cannot be read.
        yaml.YAMLError: YAML syntax or a tag is invalid.
    """
    if path.stat().st_size > 1_000_000:
        raise PackageError('YAML file exceeds the 1 MB validation limit')
    text = path.read_text(encoding='utf-8')
    for event in yaml.parse(text):
        if isinstance(event, yaml.AliasEvent):
            raise PackageError('YAML aliases are not supported')
    node = yaml.compose(text)
    if node is None:
        raise PackageError('YAML document is empty')
    reject_duplicate_keys(node)
    data = yaml.safe_load(text)
    if not isinstance(data, dict):
        raise PackageError('YAML document must be a mapping')
    return PackageDocument(path, data)


class PackageValidator:
    """Inspect one ADLC package through a read-only validation interface."""

    RECORD_SCHEMAS = {
        'documentation-standard.yaml': 'schemas/documentation-standard.schema.json',
        'framework.yaml': 'schemas/framework.schema.json',
        'templates/change-record.yaml': 'schemas/change-record.schema.json',
        'examples/return-to-work.yaml': 'schemas/change-record.schema.json',
    }
    REQUIRED_DOCUMENTS = {
        'README.md', 'DOCUMENTATION.md', 'YAML.md', 'adlc-framework.md',
        'adlc-implementation-kit.md', 'product-first-sdlc-v1.1.md',
    }

    def __init__(self, root: Path) -> None:
        """Set the package root and initialize the validation results."""
        self.root = root.resolve()
        self.failures: list[str] = []
        self.documents: dict[str, PackageDocument] = {}
        self.schemas: dict[str, Draft202012Validator] = {}

    def local_path(self, reference: str) -> Path:
        """Resolve a package reference without allowing files outside the root."""
        supplied = Path(reference)
        resolved = (self.root / supplied).resolve()
        if supplied.is_absolute() or not resolved.is_relative_to(self.root):
            raise PackageError(f'Reference leaves the package: {reference}')
        return resolved

    def require(self, condition: bool, message: str) -> None:
        """Record a failed validation condition."""
        if not condition:
            self.failures.append(message)

    def inspect_shape(self, name: str, schema_name: str) -> None:
        """Validate one YAML record against its assigned local schema."""
        document = load_document(self.local_path(name))
        if schema_name not in self.schemas:
            definition = json.loads(self.local_path(schema_name).read_text(encoding='utf-8'))
            Draft202012Validator.check_schema(definition)
            self.schemas[schema_name] = Draft202012Validator(definition)
        errors = sorted(self.schemas[schema_name].iter_errors(document.data), key=lambda error: str(error.path))
        for error in errors:
            location = '.'.join(str(part) for part in error.path) or '<root>'
            self.failures.append(f'{name}:{location}: {error.message}')
        if not errors:
            self.documents[name] = document

    def inspect_manifest(self) -> None:
        """Require the declared files and documentation to match this package."""
        data = self.documents['package.yaml'].data
        entries = data['files']
        declared = {entry['path']: entry['schema'] for entry in entries}
        self.require(len(declared) == len(entries), 'package.yaml: Duplicate file entry')
        self.require(declared == self.RECORD_SCHEMAS, 'package.yaml: File and schema assignments differ from the required package')
        self.require(set(data['documents']) == self.REQUIRED_DOCUMENTS, 'package.yaml: Required guide is missing or unexpected')
        self.require(len(data['documents']) == len(set(data['documents'])), 'package.yaml: Duplicate document entry')
        for entry in entries:
            self.require(self.local_path(entry['path']).is_file(), f"Missing file: {entry['path']}")
            self.require(self.local_path(entry['schema']).is_file(), f"Missing schema: {entry['schema']}")
        self.require(self.local_path(data['validation']['dependencies']).is_file(), 'Missing validation dependency file')

    def inspect_links(self) -> None:
        """Require local Markdown destinations and reject temporary file URLs."""
        for name in sorted(self.REQUIRED_DOCUMENTS):
            path = self.local_path(name)
            self.require(path.is_file(), f'Missing guide: {name}')
            if not path.is_file():
                continue
            text = path.read_text(encoding='utf-8')
            self.require(text.endswith('\n'), f'{name}: Missing final newline')
            self.require(text.startswith('# '), f'{name}: Missing document title')
            self.require('manuscdn.com' not in text and 'Signature=' not in text, f'{name}: Temporary download URL remains')
            self.require('/home/ubuntu/' not in text and '/mnt/data/' not in text, f'{name}: Sandbox file path remains')
            for match in re.finditer(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text):
                reference = unquote(match.group(1))
                parsed = urlsplit(reference)
                if parsed.scheme or not parsed.path:
                    continue
                target = (path.parent / parsed.path).resolve()
                self.require(target.is_relative_to(self.root), f'{name}: Link leaves the package: {reference}')
                self.require(target.is_file(), f'{name}: Missing link destination: {reference}')

    def inspect_framework(self) -> None:
        """Require complete, unique lifecycle and vocabulary definitions."""
        data = self.documents['framework.yaml'].data
        for field in ['terms', 'roles', 'stages', 'gates', 'requirement_statuses', 'quality_categories']:
            identities = [item['id'] for item in data[field]]
            self.require(len(identities) == len(set(identities)), f'framework.yaml: Duplicate {field} identity')
        self.require([stage['id'] for stage in data['stages']] == ['frame', 'design', 'build', 'verify', 'release', 'observe', 'learn'], 'framework.yaml: Lifecycle order differs')
        self.require([gate['id'] for gate in data['gates']] == ['G0', 'G1', 'G2', 'G3'], 'framework.yaml: Gate order differs')

    def inspect_change(self, document: PackageDocument) -> None:
        """Validate cross-record references and declared verification results."""
        data = document.data
        prefix = str(document.path.relative_to(self.root))
        requirements = {item['id']: item for item in data['requirements']}
        criteria = {item['id']: item for item in data['spec']['acceptance_criteria']}
        receipts = {item['id']: item for item in data['verification_receipts']}
        slices = {item['id']: item for item in data['slice_ledger']}
        for collection, index in [('requirements', requirements), ('verification_receipts', receipts), ('slice_ledger', slices)]:
            self.require(len(index) == len(data[collection]), f'{prefix}: Duplicate {collection} identity')
        self.require(len(criteria) == len(data['spec']['acceptance_criteria']), f'{prefix}: Duplicate acceptance identity')
        for item in requirements.values():
            self.require(set(item['acceptance_ids']) <= criteria.keys(), f"{prefix}: Unknown acceptance reference in {item['id']}")
            if item['status'] == 'confirmed':
                self.require(bool(item['owner'] and item['source_ref']), f"{prefix}: Confirmed requirement lacks owner or source: {item['id']}")
            if item['status'] == 'superseded':
                self.require(item['superseded_by'] in requirements and item['superseded_by'] != item['id'], f"{prefix}: Superseded requirement lacks a valid replacement: {item['id']}")
        for criterion in criteria.values():
            owner = requirements.get(criterion['requirement_id'])
            self.require(owner is not None and criterion['id'] in owner['acceptance_ids'], f"{prefix}: Acceptance ownership differs: {criterion['id']}")
        for receipt in receipts.values():
            self.inspect_receipt(document, receipt)
        self.inspect_slices(document)

    def inspect_slices(self, document: PackageDocument) -> None:
        """Require slice references and completed results to match evidence."""
        data = document.data
        prefix = str(document.path.relative_to(self.root))
        requirements = {item['id']: item for item in data['requirements']}
        criteria = {item['id']: item for item in data['spec']['acceptance_criteria']}
        receipts = {item['id']: item for item in data['verification_receipts']}
        for item in data['slice_ledger']:
            self.require(set(item['requirement_ids']) <= requirements.keys(), f"{prefix}: Unknown requirement in slice {item['id']}")
            self.require(set(item['acceptance_ids']) <= criteria.keys(), f"{prefix}: Unknown acceptance in slice {item['id']}")
            self.require(set(item['evidence_receipt_ids']) <= receipts.keys(), f"{prefix}: Unknown receipt in slice {item['id']}")
            if item['status'] == 'complete':
                linked = [receipts[identity] for identity in item['evidence_receipt_ids'] if identity in receipts]
                covered = {check['acceptance_id'] for receipt in linked if receipt['result'] == 'pass' for check in receipt['checks'] if check['result'] == 'pass'}
                self.require(bool(item['acceptance_ids']) and set(item['acceptance_ids']) <= covered, f"{prefix}: Complete slice lacks passed evidence: {item['id']}")
                self.require(bool(item['result_revision']) and item['result_revision'] == data['spec']['candidate_revision'], f"{prefix}: Complete slice revision differs: {item['id']}")
        self.inspect_gates(document)

    def inspect_receipt(self, document: PackageDocument, receipt: dict) -> None:
        """Require passed receipts to identify observed checks on this candidate."""
        data = document.data
        prefix = str(document.path.relative_to(self.root))
        checks = receipt['checks']
        identities = [check['acceptance_id'] for check in checks]
        known = {item['id'] for item in data['spec']['acceptance_criteria']}
        self.require(len(identities) == len(set(identities)), f"{prefix}: Duplicate checks in receipt {receipt['id']}")
        self.require(set(identities) <= known, f"{prefix}: Unknown check in receipt {receipt['id']}")
        if receipt['result'] == 'pass':
            self.require(receipt['independent'] and bool(receipt['produced_at']), f"{prefix}: Passed receipt lacks independent production details: {receipt['id']}")
            self.require(receipt['source_revision'] == data['spec']['candidate_revision'] and receipt['spec_revision'] == data['spec']['revision'], f"{prefix}: Passed receipt revision differs: {receipt['id']}")
            self.require(bool(checks) and all(check['result'] == 'pass' and check['observed'] and check['evidence_ref'] for check in checks), f"{prefix}: Passed receipt lacks observed evidence: {receipt['id']}")
            self.require(not receipt['missing_or_disputed_checks'], f"{prefix}: Passed receipt has unresolved checks: {receipt['id']}")

    def inspect_gates(self, document: PackageDocument) -> None:
        """Reject readiness claims that lack the required declared records."""
        data = document.data
        prefix = str(document.path.relative_to(self.root))
        gates = data['gate_status']
        if gates['G0'] == 'ready':
            limits = data['harness']['limits']
            self.require(bool(data['goal']['accountable_owner'] and data['goal']['desired_outcome'] and data['spec']['base_revision'] and data['harness']['policy_version'] and data['spec']['acceptance_criteria']), f'{prefix}: G0 lacks the required goal, scope, or criteria')
            self.require(all(limits[name] is not None for name in ['max_elapsed_seconds', 'max_cost', 'max_repair_attempts']) and bool(limits['cost_currency']), f'{prefix}: G0 lacks configured run limits')
        if gates['G1'] == 'ready' or gates['G2'] == 'authorized':
            required = {item['id'] for item in data['spec']['acceptance_criteria'] if item['blocks']}
            passed = {check['acceptance_id'] for receipt in data['verification_receipts'] if receipt['result'] == 'pass' and receipt['independent'] for check in receipt['checks'] if check['result'] == 'pass'}
            self.require(bool(required) and required <= passed, f'{prefix}: G1/G2 lacks passed blocking checks')
        if gates['G2'] == 'authorized':
            release = data['release']
            self.require(gates['G1'] == 'ready' and release['requested'], f'{prefix}: G2 lacks verified development or a release request')
            self.require(bool((release['artifact_digest'] or release['build_id']) and release['target_environment'] and release['owner'] and release['policy_reference'] and release['exposure_limits'] and release['fallback']), f'{prefix}: G2 lacks artifact, target, policy, or recovery records')
            linked = next((receipt for receipt in data['verification_receipts'] if receipt['id'] == release['verification_receipt_id']), None)
            self.require(linked is not None and linked['result'] == 'pass', f'{prefix}: G2 lacks a passed release receipt')
            if release['artifact_digest'] and linked is not None:
                self.require(linked['artifact_digest'] == release['artifact_digest'], f'{prefix}: Release artifact differs from verification')
            if release['build_id'] and linked is not None:
                self.require(linked['build_id'] == release['build_id'], f'{prefix}: Release build differs from verification')
        if gates['G3'] == 'reviewed':
            outcome = data['outcome']
            self.require(outcome['decision'] != 'open' and outcome['evidence_kind'] in ['preview', 'live'] and bool(outcome['owner'] and outcome['observation_reference']), f'{prefix}: G3 lacks observed outcome evidence')

    def inspect_skill(self) -> None:
        """Require the bundled skill to match its pinned source file hashes."""
        starting_failures = len(self.failures)
        skill = self.documents['package.yaml'].data['skills'][0]
        identities = [entry['path'] for entry in skill['files']]
        self.require(len(identities) == len(set(identities)), 'Duplicate bundled skill file')
        for entry in skill['files']:
            path = self.local_path(entry['path'])
            observed = hashlib.sha256(path.read_bytes()).hexdigest()
            self.require(observed == entry['sha256'], f"Bundled skill differs: {entry['path']}")
        skill_path = self.local_path(skill['path'])
        actual = {str(path.relative_to(self.root)) for path in skill_path.rglob('*') if path.is_file() and '__pycache__' not in path.parts}
        self.require(actual == set(identities), 'Bundled skill file inventory differs')
        if len(self.failures) != starting_failures:
            return
        profile_path = skill_path / 'references/asd-ste100-software.yaml'
        profile = load_document(profile_path).data
        rules = self.documents['documentation-standard.yaml'].data['sentence_rules']
        for local, upstream in [('procedural_max_words', 'procedural_sentence_max_words'), ('descriptive_max_words', 'descriptive_sentence_max_words'), ('paragraph_max_sentences', 'paragraph_max_sentences')]:
            self.require(rules[local] == profile.get(upstream), f'Writing rule differs from skill: {local}')

    def validate(self) -> ValidationReport:
        """Return a report after inspecting all required package files.

        This method performs no writes, network calls, or product execution.
        Unexpected file and syntax errors become reported validation failures.
        """
        self.failures.clear()
        self.documents.clear()
        self.schemas.clear()
        assignments = {'package.yaml': 'schemas/package.schema.json', **self.RECORD_SCHEMAS}
        for name, schema_name in assignments.items():
            try:
                self.inspect_shape(name, schema_name)
            except (OSError, ValueError, yaml.YAMLError, SchemaError) as error:
                self.failures.append(f'{name}: {error}')
        if len(self.documents) == len(assignments):
            try:
                self.inspect_manifest()
                self.inspect_framework()
                self.inspect_skill()
                self.inspect_links()
                for name in ['templates/change-record.yaml', 'examples/return-to-work.yaml']:
                    self.inspect_change(self.documents[name])
            except (OSError, ValueError, yaml.YAMLError) as error:
                self.failures.append(str(error))
        return ValidationReport(len(self.documents), len(self.schemas), tuple(self.failures))


def main() -> int:
    """Print validation results and return zero only when all checks pass."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='ADLC package directory')
    arguments = parser.parse_args()
    report = PackageValidator(arguments.root).validate()
    for failure in report.failures:
        print(f'FAIL: {failure}', file=sys.stderr)
    if report.passed:
        print(f'PASS: {report.yaml_files} YAML files, {report.schemas} schemas, local links, and declared record consistency')
    return 0 if report.passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
