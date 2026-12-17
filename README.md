# ADLC development package

The Agentic Development Life Cycle (ADLC) helps a team build small product changes with agents. Each change moves through independent verification to a private preview. People decide product direction and actions that need additional authority.

Routine development does not require approval after every slice. A slice is one small change that delivers or tests a complete user behavior. Existing repository and company policies govern integration, release, and live actions.

This package contains readable guides, YAML definitions, draft records, and validation tools. It describes a workflow. It does not start agents, grant permissions, merge code, or deploy software.

## Choose the file for your task

| Task | File |
| --- | --- |
| Understand the lifecycle, responsibilities, and evidence | [Framework guide](adlc-framework.md) |
| Follow the product-building loop | [Product-first playbook](product-first-sdlc-v1.1.md) |
| Prepare the records for a change | [Implementation kit](adlc-implementation-kit.md) |
| Write and review the documentation | [Documentation rules](DOCUMENTATION.md) |
| Understand YAML fields and validation | [YAML guide](YAML.md) |
| Read the machine-readable writing rules | [documentation-standard.yaml](documentation-standard.yaml) |
| Read the machine-readable lifecycle | [framework.yaml](framework.yaml) |
| Find package files and execution limits | [package.yaml](package.yaml) |
| Start a draft change record | [Change template](templates/change-record.yaml) |
| See a completed fictional example | [Returning-user example](examples/return-to-work.yaml) |

YAML is a text format for named fields, lists, and nested records. The Markdown guides explain the decisions behind those records.

## Start one development slice

1. Read the product-first playbook.
2. Copy the change template into the product's existing work records.
3. Name the user outcome, accountable owner, source evidence, and acceptance examples.
4. Set the environment, allowed actions, and run limits.
5. Give the builder a separate workspace and the relevant spec revision.
6. Run independent checks on the combined candidate.
7. Review the working private preview when product judgment is useful.
8. Apply release policy only when crossing into real exposure or effects.

The spec records agreed behavior. The slice ledger records work status. Verification receipts record what a trusted verifier observed. Keep those three records separate.

The template is a draft, not permission to start work. The returning-user example uses fictional names and unrun checks. Neither record authorizes a release.

## Validate the supplied package

Clone `hwillGIT/adlc-framework` and open its repository directory. Run these commands from that directory. They use Python 3.11 or later on macOS or Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-validation.txt
.venv/bin/python scripts/validate_package.py
.venv/bin/python -m unittest discover -s tests -v
```

The validator reads files without changing them. It does not make network calls or run a product.

A passing result confirms the supplied package's structure, local file links, and selected record-consistency rules. It does not prove product behavior or authenticate approval. The [YAML guide](YAML.md) describes those limits.

## Connect the records to an execution system

An integration must map these records to its issue tracker, source repository, trusted verification system, and release system. It must authenticate identities and enforce permissions outside the builder's write scope.

Hermes, Manus, and an event broker are optional. Building software with development agents does not require agents in the shipped product.

For a copied package, run the validator with `--root` and the ADLC directory. Keep the directory structure so local links and schemas remain usable.

## Write with the bundled prose skill

The repository includes [write-timeless-technical-prose](.agents/skills/write-timeless-technical-prose/SKILL.md), including its profiles and Python checkers. [AGENTS.md](AGENTS.md) directs development agents to load it.

The [package manifest](package.yaml) records the source revision and file hashes. [Third-party notices](THIRD_PARTY_NOTICES.md) retain its source and MIT license.

The YAML documentation standard includes six worked writing examples. They cover Java API contracts, concurrency, Code Complete comments, design reasons, and timeless prose. Each includes a source, before-and-after wording, and a concrete scenario.

```sh
.venv/bin/python .agents/skills/write-timeless-technical-prose/scripts/check_technical_prose.py README.md DOCUMENTATION.md YAML.md adlc-framework.md adlc-implementation-kit.md product-first-sdlc-v1.1.md
```

The checker flags selected language patterns. A reviewer must still assess technical meaning, definitions, and missing conditions.

## Reuse and contribute

The package uses the [MIT license](LICENSE). Linked standards keep their own terms. See [CONTRIBUTING.md](CONTRIBUTING.md) for the review and verification process.
