# Contribute to ADLC

Open an issue for a specific problem or submit a focused pull request. Describe the expected result, observed result, and evidence.

## Prepare the environment

Use Python 3.11 or later. Run these commands from the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-validation.txt
```

## Write a change

Read [AGENTS.md](AGENTS.md) and [DOCUMENTATION.md](DOCUMENTATION.md). Apply the bundled [timeless-prose skill](.agents/skills/write-timeless-technical-prose/SKILL.md).

Keep the seven stages, four gates, and product-first development default consistent across the guides, YAML, schemas, and tests. Explain any proposed policy change.

Use one focused branch and pull request. Keep real credentials, personal information, private conversations, and local runtime files out of commits.

## Run verification

```sh
.venv/bin/python scripts/validate_package.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python .agents/skills/write-timeless-technical-prose/scripts/check_technical_prose.py README.md DOCUMENTATION.md YAML.md adlc-framework.md adlc-implementation-kit.md product-first-sdlc-v1.1.md AGENTS.md CONTRIBUTING.md SECURITY.md GOVERNANCE.md
.venv/bin/python -m compileall -q scripts tests
 git diff --check
```

The validator checks record structure and selected consistency rules. The prose checker flags sentence length and selected wording. Neither tool proves technical meaning or formal ASD-STE100 compliance.

Review technical claims against the implementation and relevant primary sources. Add tests for a validator defect and include the failure that the change addresses.

## Submit the pull request

Use the repository's pull request template. Keep its hidden summary markers. Define the main concepts and report the commands actually run.

Validate a prepared body with this command:

```sh
.venv/bin/python .agents/skills/write-timeless-technical-prose/scripts/check_github_summary.py --body-file /path/to/pr-body.md
```

Contributions must be yours to submit under the repository's [MIT license](LICENSE). Preserve third-party notices and the bundled skill's source attribution.

Sign off your commits using `git commit -s`. The sign-off records agreement with the [Developer Certificate of Origin](https://developercertificate.org/).
