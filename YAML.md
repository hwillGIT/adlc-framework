# Use the ADLC YAML records

The YAML files describe the framework and its work records. They do not execute the workflow or grant access.

The [package manifest](package.yaml) lists the files and their schemas. A schema is a set of structural rules for fields and accepted values. The schemas use JSON Schema Draft 2020-12.

## Choose a definition or a change record

| File | Contents | Intended use |
| --- | --- | --- |
| [documentation-standard.yaml](documentation-standard.yaml) | Writing rules, terminology rules, and documentation review requirements. | Configure or review documentation work. |
| [framework.yaml](framework.yaml) | Stages, gates, roles, requirement statuses, and authority limits. | Map ADLC to an existing execution system. |
| [templates/change-record.yaml](templates/change-record.yaml) | Empty fields for one product change. | Start a draft record. |
| [examples/return-to-work.yaml](examples/return-to-work.yaml) | A fictional returning-user change. | Understand field relationships without live data. |

`schema_version` identifies the record format. `framework_version` identifies the ADLC design. These are separate versions.

The supplied format is `1.0`. The ADLC design is `1.1`. Changing a spec revision does not change either version.

## Keep three records separate

The `spec` contains agreed behavior and acceptance criteria. Each criterion has an ID, scenario, expected result, fixture, threshold, and verifier.

The `slice_ledger` contains work status. A slice refers to requirement IDs and acceptance IDs. Its status is `ready`, `in_progress`, `blocked`, or `complete`.

The `verification_receipts` contain observed results. Each receipt names the producing system, source revision, spec revision, and checks. Its result is `pass`, `fail`, `inconclusive`, or `not_run`.

The builder's claim of completion is not verification evidence. A completed slice must reference passing evidence for its acceptance criteria and identify the resulting revision.

## Distinguish a draft from a result

`record_status` has three values:

- `draft`: A work record with fields still to complete.
- `illustrative`: A fictional example that explains the format.
- `active`: A record used for actual work.

A template can pass structural validation while its gates remain unevaluated. Null fields mean the value has not been recorded. They do not mean zero or approval.

The returning-user example has three acceptance scenarios. All three results are `not_run`. Its G1 status is `not_evaluated`, and no release is requested.

Changing those results to `pass` without observations and evidence references causes validation to fail. A passing structural result never proves that a named external test actually ran.

## Record a requirement's status

A requirement has a stable ID, statement, owner, source reference, source date, and acceptance IDs. Record observed behavior separately from the owner's decision.

| Status | Meaning |
| --- | --- |
| `confirmed` | An accountable owner made an explicit decision supported by a source record. |
| `proposed` | Someone suggested the behavior. The owner has not confirmed it. |
| `inferred` | Someone deduced the behavior from evidence. The owner has not confirmed it. |
| `conflicting` | Relevant sources disagree and the question remains open. |
| `superseded` | A later recorded decision replaced the requirement. |

A superseded requirement names its replacement through `superseded_by`. Keep its source and identity so later readers can follow the decision.

The format records labels and references. A consuming system must authenticate the owner and source access.

## Describe the environment and authority

The harness is the instructions, tools, permissions, saved state, and checks around an agent. Its record lists the workspace, allowed actions, data scope, and limits.

The supplied development harness uses `development` or `private_preview`. Data is `fictional` or `approved_sanitized`. The live release record is separate.

Set time, cost, and repair limits before declaring G0 ready. A cost limit also needs a currency. The fictional example leaves cost unset and keeps G0 unevaluated.

G0 records readiness to build. G1 records verification for development. G2 records authority to expose the change. G3 records review of the outcome.

G1 does not grant merge or release permission. Enforce G2 before a merge that activates live software, or separate merge from activation.

The release record names the artifact, target, exposure limits, policy, owner, and recovery path. A standing release policy can authorize a routine reversible release. Consequential actions need the designated decision under policy.

The package does not create or replace that policy. The release system must evaluate authentic authorization for the exact artifact and environment.

## Validate local records

Use the installation and test commands in the [README](README.md). Run the validator from the repository root:

```sh
.venv/bin/python scripts/validate_package.py
```

For a copied package directory:

```sh
.venv/bin/python scripts/validate_package.py --root /path/to/adlc
```

The validator uses only local files. It rejects:

- Invalid YAML, unsafe tags, aliases, duplicate keys, and unknown fields.
- Incorrect framework flags, missing stages, and duplicate identifiers.
- Missing package files or local Markdown destinations.
- Unknown requirement, acceptance, slice, or receipt references.
- Passed receipts without independent production details, observations, and evidence references.
- Passed receipts that identify a different candidate or spec revision.
- Completed slices without the required passed evidence.
- Ready gates without their required declared records.
- Release artifact references that differ from the linked receipt.

The validator rejects file references outside the package. It does not fetch citations or external evidence. It does not authenticate people, verify timestamps, or execute acceptance scenarios.

The sentence rules are documentation requirements. The package validator does not evaluate the entire STE dictionary or certify the prose.

## Integrate without changing the authority model

Keep existing issue, repository, verification, and release systems as the owners of their records. Map YAML fields to those systems instead of creating competing sources of truth.

Keep protected checks and release credentials outside the builder's write scope. Resolve the actual outcome of a timed-out external operation before repeating it.

A recovery action can restore software while leaving a completed external write in place. Add containment or reconciliation when that effect matters.

The package has no resident service and no uninstall process. Removing a copied ADLC directory removes these local files only. It does not reverse product changes or remove external records.

## Keep the prose skill reproducible

The manifest's `skills` list names the bundled skill, source repository, source revision, license, and file hashes. The validator requires every declared file.

The skill supplies instructions, two YAML profiles, and two local checkers. The documentation standard points to its instructions. The repository's agent instructions and CI workflow apply those resources.

Changing a bundled file causes its recorded hash comparison to fail. An intentional upstream update must revise the source record and hashes together.

## Use the writing examples as structured data

The documentation standard includes an `examples` list. Each example has `id`, `rule`, `source`, `avoid`, `preferred`, `why`, `preserve`, and `scenario` fields.

The `source` identifies a publication, URL, location, and short excerpt. The `preferred` field contains an original teaching example. The `preserve` list names conditions that a rewrite must retain.

The scenario separates `given`, `when`, and `then`. These fields state the initial condition, action, and expected result. A writer can use them to review a proposed explanation.

The schema requires these fields. Tests require distinct example IDs and run the bundled checker on preferred wording. They do not run every Java scenario or prove the meaning of a rewrite.

A verification receipt can name `artifact_digest`, `build_id`, or both. An authorized release must match every artifact identifier it declares to the linked passed receipt.
