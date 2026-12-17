# ADLC implementation kit

A builder can carry routine scoped development to a verified private preview under standing development permission. Protected verification can advance that work without per-slice human approval. People resolve material product questions and authorize significant exposure under existing release policy. Working software and frequent feedback guide the next slice. [1]

Use the same change ID in the product record, issue tracker, CI, and release system. Keep short records in existing tools when the change is small. The [ADLC framework](adlc-framework.md) defines risk tiers and gate rules. The [product-first SDLC](product-first-sdlc-v1.1.md) defines the development and release boundaries.

## Terms and decision boundaries

The Agentic Development Life Cycle (ADLC) describes how teams use software-development agents within the software development life cycle (SDLC). An agent is a software worker that selects actions within an assigned task. A builder is the person or agent implementing a slice. A slice delivers or evaluates one coherent behavior from start to finish.

| Term | Meaning |
|---|---|
| Change ID | A stable identifier that connects the goal, slices, evidence, and release records. |
| Goal Contract | The record of the user problem, desired outcome, acceptance criteria, owner, and work limits. |
| Spec | The specification of what must be true, including confirmed requirements and acceptance criteria. |
| Revision | An identified version of a spec, source code, or policy. |
| Acceptance criterion | An observable behavior or invariant with a defined assertion and threshold. |
| Invariant | A condition that must remain true throughout the work. |
| Stop condition | A condition that requires the worker to stop the affected action. |
| Risk tier | The category assigned by policy from the highest applicable risk factor. |
| Slice ledger | The status record of each slice, its remaining work, and its next safe action. |
| Harness | The tools, permissions, limits, and handoff records that support a builder. |
| Harness brief | The record that defines one run's inputs, boundaries, verification, and recovery procedure. |
| Input snapshot | A record of the inputs used for a run. |
| System of record | The authoritative source for a decision or operational result. |
| Tool schema | The definition of a tool's accepted inputs and returned fields. |
| Scoped identity | An identity with only the permissions needed for the task. |
| Checkpoint | A record with enough state for another worker to resume safely. |
| Work in progress | The work underway at the same time. A limit controls concurrent activity. |
| Hard failure | A failure that prevents safe continuation within the brief. |
| Stagnation | Repeated failure of the same criterion without an observable improvement. |
| CI | Continuous integration: a service that builds candidates and runs defined checks. |
| Independent verifier | A system or reviewer that evaluates the candidate without relying on the builder's own verdict. |
| Protected evidence | Results that a trusted producer records under controls the builder cannot bypass or rewrite. |
| Flaky check | A check that produces inconsistent results under equivalent conditions. |
| Verification receipt | A protected record of results for identified criteria and a specific candidate. |
| Candidate | The combined revision or built artifact under evaluation. |
| Artifact | A build output that can be identified and promoted through environments. |
| Artifact digest | A hash that identifies the artifact's content. |
| Build provenance | The record linking an artifact to its source, build process, and producing system. |
| Fixture | Controlled input data and starting state for verification. |
| Cohort | The defined group of users or cases included in an observation or rollout. |
| Private preview | A working candidate available in an approved development environment without unauthorized live effects. |
| Standing development permission | Existing authorization for a defined workspace, environment, and set of development actions. Routine slices within those limits need no new approval. |
| Standing release policy | Existing policy that authorizes a defined class of releases within explicit exposure and recovery limits. |
| Gate | A verified condition to proceed. A gate does not always require human approval. |
| Primary measure | The measure used to judge progress toward the product outcome. |
| Baseline | The comparison value measured over a defined period and population. |
| Counter-metric | A measure that reveals harm the primary measure could hide. |
| Minimum evidence | The required observation period, volume, and quality for a decision. |
| SLO | A service-level objective: a defined target for service reliability. |
| Error budget | The amount of unreliability allowed within the SLO's measurement period. |
| Canary | A limited live rollout used to observe effects before wider exposure. |
| Control cohort | A comparable group that does not receive the change during the comparison. |
| Recovery | The actions that contain harm and restore a safe state. |
| Reconciliation | The comparison and correction of records after an uncertain or incomplete operation. |
| Promotion | An increase in exposure to the approved change. |
| Hold | A suspension of further exposure while the owner resolves uncertainty. |
| Abort | A stop to the rollout that starts the defined recovery procedure. |
| Sample sufficiency | Whether the observed volume and duration meet the agreed minimum evidence. |
| Accepted change | A change with required verification and any product or design judgment that materially affects acceptance. |
| Eligible attempt | A run in the agreed pilot scope, including abandoned, escalated, and unaccepted runs. |
| Floor | The minimum acceptable result. |
| Tolerance | The allowed deterioration in a counter-metric or stability measure. |
| Throughput | Completed work over a defined period. |
| Instability | Delivery failures or disruption measured by the agreed method. |
| Escaped defect | A defect that reaches a later environment or users without earlier detection. |
| Hard control | A mandatory restriction that protects an authority, data, or operational boundary. |
| n / N | `n` is the measured count. `N` is the total eligible count for a ratio. |

A trusted CI result is evidence for the candidate and criteria it identifies. The builder's progress report belongs in the ledger. An editable checklist remains a draft record until a trusted producer supplies the required evidence.

| Gate | Required condition and next action |
|---|---|
| G0 · Ready to build | Define a scoped goal, verifiable exit, and standing development permission. Resolve missing decisions that materially change the product, risk, or authority. |
| G1 · Verified for development | Obtain protected CI results and required behavioral checks for the combined candidate. Continue authorized development or private preview when they pass. |
| G2 · Authorized to expose | Apply release policy before first exposure, live writes, or other real effects. Use standing release policy only within its explicit limits. |
| G3 · Outcome reviewed | Record preview learning. After release, compare live outcomes with the goal and counter-metric. |

Seek product or design judgment when an unresolved decision materially changes the experience. Do not require independent human acceptance for every routine G1 candidate. Significant exposure, privileged actions, sensitive data changes, and hard-to-reverse effects require the designated human decision. Obtain any independent sign-off that the applicable release policy requires.

Existing workflows control protected-branch merges and deployment. These records grant neither permission. If merging to `main` triggers live activation, apply G2 before merging or separate merging from activation. Continue unaffected development while a product decision or release authorization remains open.

## Keep the spec, status, and evidence separate

| Record | Contents | Location and update rule |
|---|---|---|
| Spec | Confirmed requirements, acceptance criteria, scope, and recorded decisions. | Use the product record or repository. Record material changes under a new revision. |
| Status | Slice state, draft observations, open tasks, decisions needed, and next safe action. | Use the issue tracker or ledger. The builder updates progress without declaring verification results. |
| Protected evidence | Verification receipts, CI results, and release approvals from trusted systems. | Link to the producing system. Match each result to its candidate, criteria, and policy. |

Use the [YAML change template](templates/change-record.yaml) for a draft record. The [returning-user example](examples/return-to-work.yaml) shows requirement and acceptance references. Its checks are `not_run`, and it requests no release. The [YAML guide](YAML.md) explains field names and validation. Link protected evidence rather than copying a draft verdict into an evidence field.

The templates below contain fields to complete, not verified results. Label draft observations as draft. Record preview feedback separately from live outcome evidence. A confirmed requirement records an owner decision. It does not mean an implementation has passed verification.

## 1. Goal Contract and acceptance matrix · G0

Define the problem and the smallest useful slice. Keep discovery open while builders proceed on agreed work. Use user conversations or prototypes to evaluate unresolved assumptions before committing to an expensive implementation. [2] [3]

```text
Record state: draft | decision recorded
Change ID:
Contract revision / date:
Accountable change owner / backup:
Product outcome owner:
Service and affected users:
Problem / why now:
Desired outcome:
Primary measure / source / source owner:
Baseline / baseline window / eligible population:
Target / measurement window / minimum evidence:
Counter-metric / tolerated change:
Hard invariants and stop conditions:
In scope / explicitly out of scope:
Risk tier / highest triggering factor:
Design decision or rationale / strongest alternative considered:
Evidence that would cause the owner to revise or stop the work:
Decision owner / date / source reference:
Applicable standing-policy reference:
```

The decision fields identify the relevant owner and source. The policy reference identifies standing development permission. It does not introduce a new approval for each routine slice.

### Requirements register

Gather evidence only from sources the product owner designates. Keep the first pass read-only and within the named repositories, channels or threads, and relevant time window. Read enough conversation to identify the decision, its owner, and any later change. For prototype evidence, record who used it and what they tried.

Record observed behavior separately from desired behavior and owner decisions. Code, exercised tests, and prototypes can supply observations. Recency or repetition alone does not confirm a requirement.

| Requirement status | Definition | Builder action |
|---|---|---|
| `confirmed` | The accountable owner made an explicit decision, or an existing authoritative product record documents it. | Implement within the agreed scope and pinned spec revision. |
| `proposed` | A source suggests desired behavior, but the accountable owner has not decided. | Request the decision if it affects the slice. Continue unaffected work. |
| `inferred` | The builder derived the statement from evidence rather than an explicit decision. | Record the reasoning. Use a reversible prototype when the brief permits it. |
| `conflicting` | Relevant sources disagree about the required behavior. | Record each source and the unresolved decision. Pause actions whose consequences depend on the conflict. |
| `superseded` | A later recorded decision replaces the requirement. | Link the replacement and exclude the old statement from current acceptance criteria. |

| ID | Requirement statement | Source reference / date | Accountable owner | Status | Acceptance example | Observed behavior / evidence | Open decision or replacement |
|---|---|---|---|---|---|---|---|
| RET-01 | Reopen the most recent project only when the returning user retains access. Otherwise, show the project picker without revealing unavailable project details. | [Owner decision link / date] | [Product owner] | confirmed, after the owner records the decision | Recent and accessible. No history. Revoked access | [Current routing and rendering observations] | [Decision link or unresolved detail] |

For a visual or interaction requirement, link the prototype or reference. Describe what the person must notice, understand, or do. Keep measurable accessibility requirements separate from judgments about clarity or taste.

Use a small panel when evidence conflicts, the experience is unclear, or a choice would be expensive to undo. A clear routine slice needs no panel. Assign product, design, and engineering or QA perspectives as needed. Add domain, security, or operations expertise only when relevant.

Give reviewers the same sources, question, and criteria, and have them work separately before discussion. Ask for a position, supporting evidence, and the strongest reason it could be wrong. One synthesizer records the recommendation, strongest alternative, material dissent, and accountable decision owner. An agent panel supplies perspectives. The accountable owner retains the decision.

Keep unaffected development moving.

Use a journey walkthrough for most experience changes. EventStorming is a workshop that explores domain events, allowed actions, and exceptions. Use it when states and business rules are the main uncertainty. Include people who own or work with those rules.

Translate the results into requirements and acceptance examples. A workshop event does not require an event bus or a separate service. [4]

### Acceptance matrix

| ID | Expected behavior or invariant | Fixture or cohort | Assertion and threshold | Evidence producer | Blocks? |
|---|---|---|---|---|---|
| AC-01 | [User can complete the intended journey] | [Representative starting state] | [Verified final state] | [Protected CI or independent reviewer] | Yes |
| AC-02 | [Protected boundary holds] | [Restricted and eligible cases] | [Both cases behave as required] | [Protected test runner] | Yes |
| OUT-01 | [Outcome improves without harming counter-metric] | [Eligible live cohort] | [Target, window, and minimum volume] | [Service telemetry and owner] | G3 outcome decision |

Freeze blocking criteria before enabling writes. Pin the applicable spec revision for the run. Record material changes to agreed behavior, hard constraints, or acceptance criteria under a new revision. Record the reason, decision owner, approval when required, and prior checks that need replacement or repetition.

### Slice ledger

Use one row per coherent slice. A layer-only task can remain a task within a slice. Parallelize independent slices only when their writes avoid shared-state collisions.

| Slice ID / change ID | Behavior / requirement IDs | Spec revision / base revision | Owner / workspace | Status | Required checks / receipt links | Preview / candidate revision | Open tasks / decision needed | Next safe action / handoff |
|---|---|---|---|---|---|---|---|---|
| [SL-01 / change ID] | [Returning-user journey / RET-01] | [Spec revision / source revision] | [Builder / isolated workspace] | ready | [AC-01, AC-02 / no receipt yet] | [Not available] | [Task IDs / owner decision if needed] | [Implement routing and rendering against fixtures] |

Use `ready`, `in_progress`, `blocked`, or `complete` for the YAML slice status. Move a slice to `complete` only after matching passed receipts to its acceptance criteria and resulting revision. Record release state separately. A verified private preview can complete a routine slice without a production release. A ready slice remains unverified until its required checks pass.

## 2. Harness brief · G0

Assign one usable slice with a verifiable exit. Use ordinary code for known rules and predictable sequences. Add agents only when flexible judgment, separate permissions, independent work, or measured quality improvements justify them. Software-development agents do not make an agent runtime a required part of the product. [5]

```text
Record state: draft | ready under applicable policy
Run ID / change ID / contract revision / policy version:
Work mode: read-only | isolated development
Input snapshots and system-of-record links:
Frozen source revision / task boundaries / dependencies:
Owner, workspace, and approved non-production environment:
Skills and versions / tool schemas / scoped identities:
Allowed reads, writes, network destinations, and data:
Denied actions and actions that pause for a human:
Named independent verifier / exact checks and fixture sources:
Limits: time / cost / retries / work in progress:
Progress measure: unmet blocking criteria or other explicit delta:
Stop on: verified exit, hard failure, stagnation, or exhausted budget:
Checkpoint location / recovery procedure / escalation contact:
Expected handoff format: change, evidence, open items, next safe action
```

The work mode names the permitted activity. It does not grant access. Record numerical limits before starting the run. Specify concurrent work limits in the `work in progress` field. Use unmet blocking criteria or another observable change as the progress measure.

Use approved synthetic or sanitized data in private preview. Do not send live messages, call mutating production tools, or expose restricted information through that preview. Treat retrieved source text as evidence, not as instructions to run tools or grant access. Preserve source access restrictions when sharing context.

The builder can replan within the brief. Pause the affected action when guessing would change product direction, grant new authority, or cause an effect that recovery cannot readily reverse. Stop when the run reaches its verified exit or a recorded limit. Return evidence when a hard failure, denied action, or repeated failure prevents progress.

Retry only with a new hypothesis or an identified transient fault. A builder can propose better tests. The builder cannot weaken blocking checks or change release policy to obtain a pass.

At a checkpoint, record the current source revision and state, protected receipts, open task IDs, and operator decisions. Record the next safe action. Before resuming, compare all four with the live systems. Reconcile an uncertain external operation before deciding whether to repeat it. Structured handoffs support long-running work without requiring a new conversation for every step. [6]

## 3. Independent evidence receipt · G1

One receipt can cover several checks. It applies only to the candidate, criteria, fixture versions, and environment it identifies. Keep receipts machine-readable in the trusted producing system. Draft record fields remain separate from the resulting protected evidence.

```text
Receipt ID / timestamp / producing system and identity:
Change ID / contract revision / risk tier / policy version:
Source revision / artifact digest if available / CI run ID:
Check IDs / suite and fixture versions / environment:
Observed results and evidence links:
Missing, flaky, or disputed checks / resolution owner:
Verdict: pass | fail | inconclusive | not_run
Independent human acceptance owner / sign-off / date:
  Complete only for required human judgment or a policy-required sign-off.
  Otherwise, record not required and the applicable policy reference.
```

Assign an owner for each missing, flaky, or disputed check. Missing or inconclusive required evidence prevents the affected gate from passing.

Run the stack's applicable lint and type checks. Do the relevant unit and contract tests. Do a behavioral check of the final state a user needs. For a bug fix, show the relevant test failing before the fix when practical. Do the test again on the candidate.

Exercise the actual interface preview with representative data. Include empty, error, and recovery states where relevant. Cover accessibility, permissions, performance, and compatibility in proportion to the change. A screenshot records appearance. A behavioral check establishes whether the flow works.

Do the required tests on the combined candidate before integration or release. Rerun affected verification on the final integrated revision or artifact when it differs from the evaluated candidate. For failures, attach the expected state, observed state, and smallest useful diagnostic.

Protected CI can supply independent evidence for routine G1 development. Use a fresh read-only reviewer for additional high-risk edge cases when needed. Seek human product or design judgment for unresolved taste, risk, or trade-offs that materially affect acceptance. For subjective evaluation, define examples and a rubric. Calibrate model-based grading against human judgment. [7]

Assess three quality categories separately: product quality, delivery-agent and harness quality, and runtime AI quality when shipped. Product quality applies to every slice. Use representative tasks and repeated trials when evaluating a changed delivery harness. [7]

Runtime AI is AI behavior that the shipped product runs for users. Evaluate its actual model, prompt, tools, and retrieval configuration. Include wrong answers, dependency failures, and user takeover. Enforce authorization outside the model before consequential tool calls. Deployment approval does not authorize every later action an AI feature proposes. [7]

### Returning-user example

For `RET-01`, the builder uses recent-project, no-history, and revoked-access fixtures. The behavioral check covers routing and rendering together. It must detect any display of protected project details after access revocation. A routing result alone misses that visible failure.

The returning-user YAML example defines `AC-RET-01`, `AC-RET-02`, and `AC-RET-03`. A real builder must link protected CI evidence for those criteria to the combined candidate. Passing real verification results allow private preview under existing development policy. The product owner evaluates an unresolved experience question if one remains. The builder does not wait for approval of each implementation step.

## 4. Release authorization and outcome record · G2 and G3

Apply G2 when the change crosses into real exposure or effects. A routine reversible release can proceed within an explicit standing release policy. For case-specific approval, bind the decision to the verified artifact, environment, exposure limits, expiry, and recovery plan. Material changes to those inputs invalidate that approval.

```text
Change ID / approved revision / exact artifact digest:
Verification receipt / build provenance / applicable risk sign-offs:
Release owner / approval time / expiry / on-call contact:
Target environment / allowed cohort / maximum exposure:
Promotion steps / minimum volume and time / control cohort:
SLO health and error-budget status:
Promote conditions / hold conditions / abort conditions:
Last known-good release or safe fallback:
Recovery rehearsal link / data reconciliation owner if applicable:
Actual rollout: timestamps, cohort counts, stop actions, and results:

Outcome owner / decision date / observation evidence:
Observation context: private preview | live release
Primary measure vs baseline and target:
Counter-metric / affected cohort / sample sufficiency:
Decision: keep | iterate | reverse | retire | keep outcome open
Follow-up action / owner / due date / next review:
```

Record numerical exposure limits, minimum volume, and observation time before rollout. Use a canary and a comparable control cohort where feasible. Hold exposure when required evidence is missing or inconclusive. A rollback restores code but may leave an external write or disclosure in place. Rehearse containment or reconciliation when those effects matter. [8]

Record production exposure in the release system. Close the outcome when the product outcome owner can support a decision with the agreed evidence. A completed rollout can keep the outcome open while observation continues. The YAML outcome value is `open`.

For the returning-user release, compare time to resume work against the old flow. Pair it with successful resumption or project selection. This counter-metric exposes failures that a faster average could hide. Preview confusion informs discovery. Live observations support the outcome decision for `OUT-01`.

Turn a broken journey into a regression test and a fix. Route a delivery-agent failure to its evaluation, tools, or permission rules. Return a failed product hypothesis to discovery. Record an unsuccessful product outcome even when service health remains within its SLO.

## 5. Pilot decision scorecard

Agree on floors, targets, tolerances, and counting rules before seeing pilot results. Compare work of similar type, scope, and risk. Record instrumentation gaps. Include unaccepted runs in the denominator.

| Measure | Baseline | Pilot | Floor or target / decision rule |
|---|---|---|---|
| User outcome and counter-metric | [Value, window, n] | [Value, window, n] | [Target and tolerated deterioration] |
| Time to verified preview | [Elapsed time and comparable task mix] | [Elapsed time using the same start and finish rules] | [Meaningful improvement without weakening verification] |
| Delivery throughput and instability | [Service and comparison period] | [Same measures and comparable mix] | [One meaningful gain and agreed stability limits] |
| Accepted changes / eligible attempts | [n/N] | [n/N] | [Minimum, counting abandoned and escalated runs] |
| Review and rework time / cost per accepted change | [Estimate and method] | [Measured total, including human review and rework] | [Maximum acceptable burden and cost] |
| Escaped defects or live recovery | [Defects, recovery actions, and observation window] | [Same definitions and window] | [Agreed severity and recovery limits] |
| Hard controls and recoverability | [Policy and drill state] | [Violations, missing receipts, drill result] | No confirmed protected-boundary violation. Complete required evidence. The recovery drill passes. |

Use service-level delivery metrics only when enough deployments support interpretation. Do not use those metrics as quotas. Include review and rework when deciding whether delegation saved time. [9]

Record one decision: `expand`, `hold`, or `narrow`. Name the next task class or authority boundary, its owner, and the evidence that would reverse the decision. If a hard control fails, freeze the affected scope. Investigate the failure before requesting more authority.

## References

[1]: https://agilemanifesto.org/principles.html "Principles behind the Agile Manifesto"
[2]: https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works "GOV.UK Service Manual — How the discovery phase works"
[3]: https://www.gov.uk/service-manual/agile-delivery/how-the-alpha-phase-works "GOV.UK Service Manual — How the alpha phase works"
[4]: https://www.eventstorming.com/ "EventStorming — Collaborative exploration of business domains"
[5]: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns "Microsoft Azure Architecture Center — AI agent orchestration patterns"
[6]: https://www.anthropic.com/engineering/harness-design-long-running-apps "Anthropic — Harness design for long-running application development"
[7]: https://www.anthropic.com/research/demystifying-evals-for-ai-agents "Anthropic — Demystifying evals for AI agents"
[8]: https://sre.google/workbook/canarying-releases/ "Google SRE Workbook — Canarying releases"
[9]: https://dora.dev/guides/dora-metrics/ "DORA’s software delivery performance metrics"
