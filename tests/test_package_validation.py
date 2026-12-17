# SPDX-License-Identifier: MIT
"""Exercise package validation with temporary copies and fictional records."""
from __future__ import annotations

import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE_ROOT / 'scripts'))
from validate_package import PackageValidator  # noqa: E402


class PackageValidationTests(unittest.TestCase):
    """Require malformed or unsupported records to fail without product calls."""

    def setUp(self) -> None:
        """Copy the package into a separate directory for each test."""
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name) / 'adlc'
        shutil.copytree(PACKAGE_ROOT, self.root, ignore=shutil.ignore_patterns('.git', '.venv', '__pycache__'))
        self.example = self.root / 'examples/return-to-work.yaml'
        self.record = yaml.safe_load(self.example.read_text())

    def tearDown(self) -> None:
        """Remove the disposable package copy."""
        self.temporary.cleanup()

    def save_record(self) -> None:
        """Save this test's fictional change record."""
        self.example.write_text(yaml.safe_dump(self.record, sort_keys=False), encoding='utf-8')

    def assert_rejected(self, message: str) -> None:
        """Require a validation failure containing the expected diagnostic."""
        report = PackageValidator(self.root).validate()
        self.assertFalse(report.passed)
        self.assertTrue(any(message in failure for failure in report.failures), report.failures)

    def supply_passed_receipt(self) -> None:
        """Create fictional passed evidence for tests of declared consistency."""
        receipt = self.record['verification_receipts'][0]
        receipt['result'] = 'pass'
        receipt['produced_at'] = '2026-12-17T00:00:00Z'
        receipt['missing_or_disputed_checks'] = []
        for check in receipt['checks']:
            check['result'] = 'pass'
            check['observed'] = 'Fictional expected state was observed.'
            check['evidence_ref'] = 'example:fictional-test-result'

    def test_supplied_package_passes(self) -> None:
        """Accept the supplied draft and illustrative records."""
        report = PackageValidator(self.root).validate()
        self.assertTrue(report.passed, report.failures)
        self.assertEqual((report.yaml_files, report.schemas), (5, 4))

    def test_validation_does_not_change_files(self) -> None:
        """Leave the package bytes intact after validation."""
        before = {path.relative_to(self.root): path.read_bytes() for path in self.root.rglob('*') if path.is_file()}
        PackageValidator(self.root).validate()
        after = {path.relative_to(self.root): path.read_bytes() for path in self.root.rglob('*') if path.is_file()}
        self.assertEqual(before, after)

    def test_duplicate_yaml_key_is_rejected(self) -> None:
        """Reject silently overwritten YAML values."""
        self.example.write_text(self.example.read_text() + 'change_id: duplicate\n')
        self.assert_rejected('Duplicate YAML key')

    def test_yaml_alias_is_rejected(self) -> None:
        """Reject aliases rather than allowing shared or recursive YAML state."""
        self.example.write_text('kind: &kind ADLCChange\nother: *kind\n')
        self.assert_rejected('aliases')

    def test_unsafe_yaml_tag_is_rejected(self) -> None:
        """Use safe loading and never construct Python objects from YAML."""
        self.example.write_text('!!python/object/apply:os.system [echo forbidden]\n')
        self.assert_rejected('could not determine a constructor')

    def test_unknown_field_is_rejected(self) -> None:
        """Reject spelling mistakes and undeclared fields."""
        self.record['extra_field'] = True
        self.save_record()
        self.assert_rejected('Additional properties')

    def test_per_slice_approval_default_is_rejected(self) -> None:
        """Preserve the v1.1 continuous-development default."""
        path = self.root / 'framework.yaml'
        data = yaml.safe_load(path.read_text())
        data['defaults']['per_slice_human_approval'] = True
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        self.assert_rejected('False was expected')

    def test_duplicate_stage_identity_is_rejected(self) -> None:
        """Require each of the seven lifecycle stages exactly once."""
        path = self.root / 'framework.yaml'
        data = yaml.safe_load(path.read_text())
        data['stages'][1]['id'] = 'frame'
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        self.assert_rejected('Duplicate stages')

    def test_unknown_requirement_reference_is_rejected(self) -> None:
        """Keep slices linked to existing requirements."""
        self.record['slice_ledger'][0]['requirement_ids'] = ['MISSING']
        self.save_record()
        self.assert_rejected('Unknown requirement')

    def test_unknown_acceptance_reference_is_rejected(self) -> None:
        """Keep receipt checks linked to defined criteria."""
        self.record['verification_receipts'][0]['checks'][0]['acceptance_id'] = 'MISSING'
        self.save_record()
        self.assert_rejected('Unknown check')

    def test_confirmed_requirement_without_source_is_rejected(self) -> None:
        """Require declared owner and source details for confirmed requirements."""
        self.record['requirements'][0]['source_ref'] = None
        self.save_record()
        self.assert_rejected('Confirmed requirement lacks owner or source')

    def test_pass_without_observations_is_rejected(self) -> None:
        """Reject a pass label on an unrun example."""
        self.record['verification_receipts'][0]['result'] = 'pass'
        self.save_record()
        self.assert_rejected('lacks observed evidence')

    def test_non_independent_pass_is_rejected(self) -> None:
        """Keep builder claims separate from independent verification."""
        self.supply_passed_receipt()
        self.record['verification_receipts'][0]['independent'] = False
        self.save_record()
        self.assert_rejected('lacks independent production details')

    def test_candidate_revision_mismatch_is_rejected(self) -> None:
        """Reject evidence from a different candidate."""
        self.supply_passed_receipt()
        self.record['verification_receipts'][0]['source_revision'] = 'different-candidate'
        self.save_record()
        self.assert_rejected('Passed receipt revision differs')

    def test_spec_revision_mismatch_is_rejected(self) -> None:
        """Reject evidence from different acceptance criteria."""
        self.supply_passed_receipt()
        self.record['verification_receipts'][0]['spec_revision'] = 'different-spec'
        self.save_record()
        self.assert_rejected('Passed receipt revision differs')

    def test_duplicate_receipt_check_is_rejected(self) -> None:
        """Reject a receipt that repeats one acceptance ID."""
        checks = self.record['verification_receipts'][0]['checks']
        checks.append(copy.deepcopy(checks[0]))
        self.save_record()
        self.assert_rejected('Duplicate checks')

    def test_complete_slice_without_evidence_is_rejected(self) -> None:
        """Require proof for a completed slice rather than a ledger checkbox."""
        self.record['slice_ledger'][0]['status'] = 'complete'
        self.save_record()
        self.assert_rejected('Complete slice lacks passed evidence')

    def test_ready_g0_without_run_limits_is_rejected(self) -> None:
        """Require configured limits before declaring a run ready."""
        self.record['gate_status']['G0'] = 'ready'
        self.save_record()
        self.assert_rejected('G0 lacks configured run limits')

    def test_ready_g1_without_evidence_is_rejected(self) -> None:
        """Reject G1 readiness when blocking checks remain unrun."""
        self.record['gate_status']['G1'] = 'ready'
        self.save_record()
        self.assert_rejected('G1/G2 lacks passed blocking checks')

    def test_declared_g1_with_consistent_fictional_evidence_passes(self) -> None:
        """Accept consistent declarations without claiming to authenticate evidence."""
        self.supply_passed_receipt()
        self.record['gate_status']['G1'] = 'ready'
        self.save_record()
        report = PackageValidator(self.root).validate()
        self.assertTrue(report.passed, report.failures)

    def test_release_without_authority_record_is_rejected(self) -> None:
        """Require release details rather than accepting an authorized label."""
        self.record['gate_status']['G2'] = 'authorized'
        self.save_record()
        self.assert_rejected('G2 lacks artifact, target, policy, or recovery records')

    def test_closed_outcome_without_observations_is_rejected(self) -> None:
        """Keep outcome review open when observations are missing."""
        self.record['gate_status']['G3'] = 'reviewed'
        self.save_record()
        self.assert_rejected('G3 lacks observed outcome evidence')

    def test_manifest_path_escape_is_rejected(self) -> None:
        """Keep package references inside the package directory."""
        path = self.root / 'package.yaml'
        data = yaml.safe_load(path.read_text())
        data['files'][0]['path'] = '../../outside.yaml'
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        self.assert_rejected('Reference leaves the package')

    def test_missing_local_link_is_rejected(self) -> None:
        """Reject missing destinations in the readable guides."""
        path = self.root / 'README.md'
        path.write_text(path.read_text() + '\n[Missing](absent.md)\n')
        self.assert_rejected('Missing link destination')

    def test_invalid_json_schema_is_reported(self) -> None:
        """Return a useful failure instead of crashing on a malformed schema."""
        path = self.root / 'schemas/framework.schema.json'
        data = json.loads(path.read_text())
        data['type'] = 'invalid-type'
        path.write_text(json.dumps(data))
        self.assert_rejected('invalid-type')

    def test_changed_skill_file_is_rejected(self) -> None:
        """Reject a bundled file that differs from its recorded source hash."""
        path = self.root / '.agents/skills/write-timeless-technical-prose/SKILL.md'
        path.write_text(path.read_text() + '\nUnexpected addition.\n')
        self.assert_rejected('Bundled skill differs')

    def test_missing_skill_file_is_rejected(self) -> None:
        """Require the complete bundled skill rather than its instructions alone."""
        path = self.root / '.agents/skills/write-timeless-technical-prose/scripts/check_github_summary.py'
        path.unlink()
        self.assert_rejected('No such file')

    def test_duplicate_skill_file_is_rejected(self) -> None:
        """Reject repeated manifest entries that conceal an omitted file."""
        path = self.root / 'package.yaml'
        data = yaml.safe_load(path.read_text())
        files = data['skills'][0]['files']
        files[1] = copy.deepcopy(files[0])
        path.write_text(yaml.safe_dump(data, sort_keys=False))
        self.assert_rejected('Duplicate bundled skill file')

    def test_unlisted_skill_file_is_rejected(self) -> None:
        """Keep unrelated files out of the bundled skill inventory."""
        path = self.root / '.agents/skills/write-timeless-technical-prose/unlisted.txt'
        path.write_text('Unlisted content.\n')
        self.assert_rejected('Bundled skill file inventory differs')

    def test_malformed_skill_profile_is_reported(self) -> None:
        """Report invalid YAML even when its manifest hash was intentionally revised."""
        manifest_path = self.root / 'package.yaml'
        data = yaml.safe_load(manifest_path.read_text())
        entry = data['skills'][0]['files'][2]
        profile_path = self.root / entry['path']
        profile_path.write_text('profile: [broken\n')
        entry['sha256'] = hashlib.sha256(profile_path.read_bytes()).hexdigest()
        manifest_path.write_text(yaml.safe_dump(data, sort_keys=False))
        self.assert_rejected('while parsing')

    def supply_release(self) -> None:
        """Prepare a consistent fictional release declaration for identity tests."""
        self.supply_passed_receipt()
        receipt = self.record['verification_receipts'][0]
        receipt['build_id'] = 'fictional-verified-build'
        self.record['gate_status']['G1'] = 'ready'
        self.record['gate_status']['G2'] = 'authorized'
        self.record['release'].update({
            'requested': True, 'build_id': receipt['build_id'],
            'verification_receipt_id': receipt['id'],
            'target_environment': 'fictional-test-environment',
            'owner': 'fictional-release-owner', 'policy_reference': 'example:policy',
            'exposure_limits': 'Fictional fixtures only.',
            'fallback': 'Restore the fictional prior build.',
        })

    def test_matching_release_build_is_accepted(self) -> None:
        """Accept matching declarations without authenticating the external build."""
        self.supply_release()
        self.save_record()
        report = PackageValidator(self.root).validate()
        self.assertTrue(report.passed, report.failures)

    def test_different_release_build_is_rejected(self) -> None:
        """Reject a release that names a build other than the verified build."""
        self.supply_release()
        self.record['release']['build_id'] = 'fictional-different-build'
        self.save_record()
        self.assert_rejected('Release build differs from verification')


if __name__ == '__main__':
    unittest.main()
