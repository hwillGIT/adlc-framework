# SPDX-License-Identifier: MIT
"""Verify the machine-readable teaching examples and the prose skill integration."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = PACKAGE_ROOT / '.agents/skills/write-timeless-technical-prose'


class WritingExampleTests(unittest.TestCase):
    """Keep useful examples in YAML and exercise the upstream checkers unchanged."""

    def setUp(self) -> None:
        """Load the documentation standard's examples for each test."""
        path = PACKAGE_ROOT / 'documentation-standard.yaml'
        self.examples = yaml.safe_load(path.read_text(encoding='utf-8'))['examples']

    def test_required_examples_are_distinct(self) -> None:
        """Require each concrete source pattern rather than duplicate entries."""
        identities = [example['id'] for example in self.examples]
        self.assertEqual(len(identities), len(set(identities)))
        self.assertEqual(set(identities), {
            'EX-CONTRACT', 'EX-NULL', 'EX-CONCURRENCY', 'EX-COMMENT',
            'EX-DESIGN-REASON', 'EX-TIMELESS',
        })

    def test_preferred_yaml_wording_passes_prose_checker(self) -> None:
        """Check preferred wording without treating deliberate bad examples as policy."""
        content = '\n\n'.join(example['preferred'] for example in self.examples)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'preferred-examples.md'
            path.write_text(content + '\n', encoding='utf-8')
            command = [sys.executable, str(SKILL_ROOT / 'scripts/check_technical_prose.py'), str(path)]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_complete_pull_request_body_passes_checker(self) -> None:
        """Accept the supplied complete body under the bundled GitHub policy."""
        command = [sys.executable, str(SKILL_ROOT / 'scripts/check_github_summary.py'),
                   '--body-file', str(PACKAGE_ROOT / 'examples/pull-request-body.md')]
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_placeholder_pull_request_template_is_rejected(self) -> None:
        """Require contributors to replace instructions with an actual summary."""
        command = [sys.executable, str(SKILL_ROOT / 'scripts/check_github_summary.py'),
                   '--body-file', str(PACKAGE_ROOT / '.github/PULL_REQUEST_TEMPLATE.md')]
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('placeholder', result.stdout)

    def test_every_example_explains_a_difference(self) -> None:
        """Keep the before, after, reason, and concrete scenario useful to a writer."""
        for example in self.examples:
            with self.subTest(example=example['id']):
                self.assertNotEqual(example['avoid'], example['preferred'])
                self.assertTrue(example['why'].strip())
                self.assertTrue(example['preserve'])
                self.assertEqual(set(example['scenario']), {'given', 'when', 'then'})
                self.assertTrue(all(value.strip() for value in example['scenario'].values()))


if __name__ == '__main__':
    unittest.main()
