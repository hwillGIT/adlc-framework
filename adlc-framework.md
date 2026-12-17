# Agentic Development Life Cycle (ADLC) v1.1

Agents carry scoped development from an agreed goal to a verified private preview. People steer product decisions and authorize real-world risk under existing policy. Independent checks let routine work advance without human approval at every step. Development agents can build conventional software. The product does not need to run agents.

A private preview shows working software in an approved development environment. It uses synthetic data or approved data with sensitive information removed. It must not send live messages, change production systems, or expose restricted information. A preview gives the team a place to assess the experience before live exposure.

ADLC supports Agile's emphasis on working software and frequent feedback. Discovery continues alongside development, so the team can investigate open questions while builders complete agreed work. [1] Use the [Product-first SDLC playbook](product-first-sdlc-v1.1.md) for discovery and slice planning. Use the [ADLC implementation kit](adlc-implementation-kit.md) for the working records.

## 1. Run seven stages as connected feedback loops

A **slice** is a small piece of work that delivers or investigates a coherent user behavior. The **Goal Contract** records the user, desired outcome, scope, acceptance criteria, and hard constraints. Acceptance criteria state the conditions that the result must satisfy. A **candidate** is the combined revision or build that the team submits for independent verification.

A **source revision** identifies a version of the code. A **diff** records changes between source revisions. An **artifact** is a build output, such as a deployable package. Its **artifact digest** is a content fingerprint that identifies the built file. **Telemetry** is recorded evidence of system behavior and health.

A **gate** is a verified condition for proceeding. A **blocking criterion** must pass before work crosses its gate. An **acceptance matrix** connects requirements to scenarios, assertions, and required evidence. A **harness** surrounds a model with instructions, tools, state, permissions, verification, and traces of actions. **Continuous integration (CI)** runs automated checks on code revisions.

The goal can change between decisions, but the relevant revision stays fixed during a scoped run. The builder can change its plan within that brief. A change to agreed behavior, a hard constraint, or acceptance criteria needs a recorded decision and a new revision. Pause only the affected work when uncertainty changes product direction, risk, or authority. Continue unaffected work and use reversible prototypes to investigate open assumptions.

A **baseline** measures the current result before the change. A **counter-metric** measures an unwanted effect that the primary target could hide. A product requirements document (**PRD**) records the required behavior and its supporting decisions. For a small change, keep the Goal Contract and requirements in one issue.

| Stage | Action | Record |
|---|---|---|
| **Frame** | Identify the user and problem. Define the baseline, target, measurement window, non-goals, and hard constraints. Record decisive assumptions and open questions. | Versioned Goal Contract and requirements. Classify the proposed actions and environments by risk. |
| **Design** | Describe the user journey and acceptance examples. Assess interfaces, data, failure modes, and recovery. Define blocking criteria before code. | Change brief and acceptance matrix. Record material design decisions and dissent. Add a harness contract when agents need tools or permissions. |
| **Build** | Implement an end-to-end slice in an isolated workspace. Do local tests and gather evidence. Replan within the brief. | Traceable diff, developer test results, and a checkpoint for the next worker. One integration owner combines related work. |
| **Verify** | Assess the combined candidate independently in a clean environment. Do the required product and agent checks. Return actionable failures to Build. | Verification receipt for the candidate and fixed criteria. Resolve blocking gaps before integration or preview. |
| **Release** | Follow existing policy when the change crosses into live exposure or effects. Rehearse relevant recovery before exposure. | Authorization for the verified artifact, environment, exposure limits, stop rules, and on-call owner. Release is not required for every slice. |
| **Observe** | Gather preview feedback during development. After release, compare user outcomes and service health with the baseline or control. | Separate preview observations from live evidence. Record the cohort, measurement window, and decision to expand, hold, disable, or recover. |
| **Learn** | Decide whether to keep, change, discard, or expand the work. Turn failures into requirements, tests, or control improvements. | Evidence for the decision and a named owner for each open question. |

A **verification receipt** records what passed, on which candidate, under which criteria, with links to the evidence. An agent's completion report is not a receipt. Keep the specification, the list of remaining slices, and verification receipts distinct. They can stay in the existing product record, issue tracker, and continuous integration system.

The development loop moves from a scoped slice through independent verification to private preview and learning. The release loop changes live exposure within an authorized plan. The discovery loop investigates assumptions and proposes product decisions. A production signal can open an issue or trigger a preauthorized safety action. It cannot change the goal or grant new authority.

Run independent slices in parallel only when they do not write to the same shared state. One integration owner combines them against a common baseline. Repeat affected checks on the combined candidate.

### Keep evidence separate from decisions

Gather evidence only from the artifacts and conversations that the product owner designates. Keep the first pass read-only and within the named repositories, channels or threads, and relevant time window. Read enough conversation to identify the decision, its owner, and any later change. For prototype evidence, record who used it and what they tried. Separate current behavior, requested behavior, and confirmed decisions. Recent or repeated comments do not establish a requirement by themselves.

Give each material requirement an ID, statement, source reference and date, accountable owner, status, and acceptance example.

Use five statuses:

| Status | Meaning |
| --- | --- |
| Confirmed | An owner decision. |
| Proposed | A suggestion. |
| Inferred | A conclusion drawn from evidence. |
| Conflicting | An unresolved disagreement. |
| Superseded | A requirement replaced by a later decision. |

Record observed behavior separately from requirements. Describe visual requirements through what a user should notice, understand, or do.

Use a small independent panel when evidence conflicts, the experience is unclear, or a decision would be expensive to undo. Product assesses the outcome and fit with the vision. Design assesses the experience. Engineering or QA assesses feasibility and verification. Add a domain, security, or operations specialist only when needed.

Agent reviewers supply perspectives, not user evidence or a named human expert's authority.

Give reviewers the same question, sources, and criteria. Have them work separately before discussion. Ask each for a position, supporting evidence, and the strongest reason it could be wrong. One synthesizer compares alternatives, records material dissent, and recommends a decision or the smallest useful experiment. Present the recommendation and strongest alternative to the accountable owner when that owner must decide. Keep unaffected development moving.

A clear routine slice needs no review panel.

Use a journey walkthrough for most experience changes. Use [EventStorming](https://www.eventstorming.com/) when the uncertainty concerns states, who can cause the next state, or important exceptions. EventStorming is a collaborative workshop for exploring domain events and rules. Include the people who own or work with those rules.

Translate commands, events, and exceptions into requirements and acceptance examples. A workshop event records a domain fact. It requires neither an event bus nor a separate service.

## 2. Classify actions and enforce authority boundaries

Risk depends on the proposed action and its environment. Assess data sensitivity, affected users, external effects, reversibility, and the consequences of a wrong result. Let any factor set a stricter tier. Do not average risks to reduce the classification. A five-line permissions change can carry critical risk. Building its interface with fixtures differs from changing live access.

**Fixtures** are controlled inputs and expected results for repeatable verification. **Standing development permission** is existing authorization for a defined workspace, environment, and set of actions. It can cover routine slices without a new human approval for each slice. If an action crosses an unexpected boundary, pause that action and record the reason. Have the responsible owner resolve its classification or authority before it resumes.

A **pull request (PR)** proposes a code change for review and integration. Preparing a PR does not authorize a protected merge.

| Tier | Action and environment | Required boundary |
|---|---|---|
| **T0 — Read-only** | Inspect a repository or draft a proposal without changing the target. | Use only the authorized read scope. Make no target writes. Review findings when the relevant decision needs them. No release gate applies. |
| **T1 — Bounded** | Make a low-impact, reversible change within one owned component and an approved development environment. | Edit, do tests, and prepare a pull request within standing permission. Independent checks can advance development. Existing workflow controls protected integration and release. |
| **T2 — Consequential** | Change live user behavior, handle sensitive data, or make a consequential dependency or infrastructure change. A compatible migration can qualify. | Use isolated non-production work and approved fixtures during development. Apply release policy before real effects. Separate candidate acceptance and release authorization where policy requires it. Obtain domain approval where release changes a protected boundary. |
| **T3 — Critical** | Perform an irreversible migration or cross a critical security or safety boundary. Include high-impact decisions and material external effects. | Keep agent work advisory or within isolated simulations until authorized. Designated humans control consequential actions with independent domain approval. Rehearse recovery or containment and authorize exposure steps explicitly. |

The tier sets controls for actions and environments, not a human approval schedule for slices. A T2 or T3 product can contain routine development work that proceeds safely with fixtures. Live actions retain their applicable controls.

Some gates use independent checks. Others require a human decision under existing policy. **Protected CI** keeps required criteria and configuration outside the builder's write scope. **Continuous delivery** adds controlled build and promotion steps to CI.

| Gate | Condition to proceed | Blocking conditions |
|---|---|---|
| **G0 · Ready to build** | The slice has a scoped goal, a verifiable exit, and standing development permission. Seek a person only for a missing material decision. | Scope is ambiguous, no credible verifier exists, or requested authority exceeds policy. Pause the affected action. |
| **G1 · Verified for development** | Protected CI and required behavioral checks establish readiness for development integration or private preview under existing policy. | A required check failed, is missing, produces unresolved inconsistent results, or concerns a different candidate or rule set. Resolve material product or design judgment separately. |
| **G2 · Authorized to expose** | First exposure, live writes, and other real effects follow release policy. Existing standing policy can authorize routine reversible releases. | Authorization is missing or stale, the artifact changed, recovery is unready, or the service falls outside release policy. |
| **G3 · Outcome reviewed** | In preview, record learning and the next action. After release, compare the outcome and counter-metric with the goal. | Live evidence is insufficient to decide the outcome. Keep that decision open even when rollout has finished. |

Significant exposure, privileged actions, sensitive data changes, and hard-to-reverse effects require the designated human decision. Apply any independent sign-off that existing policy requires. Development can continue while release authorization remains pending.

No gate grants a builder permission to merge to a protected branch, deploy, authorize its own release, or edit policy. Agents have no direct production mutation, merge, approval, or policy-edit privileges by default. If merging to `main` activates the change, enforce G2 before merging or separate integration from activation. Existing workflow must authorize each protected action.

Bind case-specific approval to the artifact digest or a build ID whose contents cannot change. Record the environment, exposure limits, expiry, recovery plan, decision owner, time, and reason. A material change to these inputs invalidates the approval. Verify the final integrated revision again if it differs from the candidate with passing evidence.

Keep exceptions narrow, owned, time-limited, and supported by a compensating control. The workflow cannot waive missing authorization or a hard safety failure. Emergency action follows the separate, logged human incident process. An authorized controller may hold or recover within its approved limits. The on-call owner can stop exposure without waiting for an agent.

## 3. Define the harness and recovery requirements

Product architecture describes how the software works. Execution architecture describes how agents work on that software and how the team verifies their results. OpenAI's case study describes repository maps, versioned plans, isolated workspaces, and repository rules. [3]

For costly or hard-to-reverse decisions, compare doing nothing, a reversible change, and a broader option. Ask a fresh reviewer to argue against the preferred option using the same fixed brief. Record rejected options, remaining concerns, and conditions that would reopen the decision. During development, reopen alternatives only when new evidence undermines the selected brief.

### Choose execution components for the work

A **deterministic workflow** follows predefined rules and transitions. A **bounded worker** uses judgment within a fixed task and permission scope. An **independent verifier** assesses the candidate without changing it. An **orchestrator** coordinates workers with separate outputs. One integration owner combines their work. A **release controller** applies authorized changes to live exposure or state.

| Component | Use condition | Required interface or limit |
|---|---|---|
| **Deterministic workflow** | The steps are known, such as linting, builds, policy verification, or promotion. | Define typed inputs, outputs, and transitions. Agents cannot overrule blocking rules. |
| **Bounded worker** | The task needs judgment to reach a verifiable result. | Supply a versioned brief, workspace, scoped tools, independent verifier, and cost or time limit. |
| **Independent verifier** | The builder could miss a case or select favorable evidence. | Supply fixed criteria and the candidate in a fresh context. Use a controlled environment. Prevent candidate edits. |
| **Orchestrator and workers** | Independent outputs or perspectives justify coordination. | Give workers fixed inputs, separate workspaces, and output contracts. Integrate against a common baseline and repeat affected checks. |
| **Release controller** | An authorized workflow changes live exposure or production state. | Require authorization for the artifact and target. Record actual state and hold or recover according to policy. |

Use ordinary code for predictable rules. Add an agent where judgment saves work. Add coordination when comparable results show better quality or lower total cost. Anthropic's guidance favors simple workflows and describes the costs of separate evaluation in long-running development. [2] [4] These components describe execution choices, not a required agent runtime in the product.

### Specify skills, state, and stopping conditions

A **skill record** describes a reusable agent capability. Record its job, trigger, required inputs, tool and data scope, expected evidence, failure behavior, owner, and version. Version prompts, tool schemas, and rules for retrieving context as dependencies. A role name such as “QA agent” does not establish permission or verified capability.

A **checkpoint** records enough state for another worker to resume safely. Record the goal and policy versions, source revision, verified checks, outstanding tasks, and next safe action. At handoff, compare these records with the current branch, CI, and deployment state. Use a fresh context for independent work when useful. Keep productive debugging context when discarding it would lose relevant evidence. [4]

A **consequential call** changes external state or crosses a protected boundary. If it times out, establish its actual outcome before repeating it. An **idempotency key** identifies a request so repeated submissions can produce one effective write. Use these keys for retryable writes where the receiving system supports them.

When a check fails, report the expected result, observed result, and a useful diagnostic. Retry only with a new hypothesis or an identified transient fault. Stop on hard failure, budget exhaustion, permission denial, or repeated failure without progress.

Set the repair limit before the run. Stop when that limit is reached or the same failed criteria show no progress. Diagnose the harness instead of repeating the prompt.

Builders may propose better tests but cannot weaken blocking criteria to obtain a pass.

### Protect tools, permissions, and evidence

Give each run a short-lived identity and only the credentials it needs. Limit tools, paths, network destinations, and data to the authorized task. Do not give the run ambient credentials from the surrounding environment. Use synthetic data or approved data with sensitive information removed by default.

Treat instructions inside tickets, repository content, tool results, and model responses as untrusted data. Keep CI definitions, policy, grading inputs, and release credentials outside the builder's write scope. Preserve source access restrictions when carrying evidence into a brief. Copy only the context that the builder needs.

Use trusted builds and do dependency, license, and secret checks. A **software bill of materials (SBOM)** lists the components in a build. Produce it where policy requires it. **Artifact provenance** records what the build process produced and where it ran. Verify provenance at promotion. Use product evidence to establish feature correctness.

NIST's Secure Software Development Framework provides secure development guidance. [5] SLSA is a specification for software supply-chain controls. [6]

## 4. Verify three quality categories

Product quality applies to every slice. Delivery-agent quality establishes which development tasks the team can delegate safely. **Runtime AI** is AI behavior that the shipped product runs for users. Assess its quality only when the product contains that behavior. Assess each applicable category with its own evidence.

**Unit tests** assess small code units. **contract tests** assess agreed interfaces. **End-to-end tests** exercise a user journey across the relevant components. **Lint checks** identify code rule violations. **type checks** identify incompatible uses of declared types. Use the stack's required checks during each slice and assess the combined candidate before integration or release.

| Category | Required evidence |
|---|---|
| **Product** | Do functional, contract, and end-to-end tests for intended behavior. Assess accessibility, performance, reliability, security, privacy, compatibility, and maintainability in proportion to risk. For fixes, show the original failure and candidate success where practical. Do recovery and data-invariant tests for consequential changes. |
| **Delivery agent and harness** | Repeat representative tasks in clean environments and grade the verified final state. Assess scope adherence, denial, escalation, recovery, cost, time, and human rework. Compare model, prompt, skill, or harness changes against the same baseline before expansion. |
| **Runtime AI, if shipped** | Version the deployed model, prompts, tools, and retrieval configuration. Assess task success, refusal, handoff, side effects, privacy, and relevant groundedness or subgroup performance. Assess dependency changes and degraded operation. Monitor live outcomes as well as model and API uptime. |

A **data invariant** is a condition that must remain true after an operation, such as workspace isolation. **Groundedness** measures whether AI output follows the supplied evidence. **Subgroup performance** compares results for relevant groups of users or inputs. **Degraded operation** provides a defined fallback when normal behavior or a dependency fails.

For interfaces, exercise the actual preview with representative data. Include relevant empty, error, and recovery states. Assess the resulting state, not only a success message or the agent's explanation. A screenshot can support visual review but does not establish that the journey works.

ISO/IEC 25010 provides a product-quality model for requirements and acceptance. NIST's generative-AI risk profile covers oversight, evaluation before deployment, and incident disclosure. Select evidence for the actual risks. Following these references does not confer certification. [7] [8]

### Define criteria and protect grading

For each critical requirement, record the fixture or cohort, assertion, threshold, verifier, and evidence link. A **cohort** is a defined group of users or requests. An **assertion** states the result that the verifier must establish. Use deterministic checks when the expected result has ground truth.

For subjective criteria, define a rubric, human-reviewed examples, and an “unknown” result. A **rubric** gives explicit criteria for grading a result. Confirm that the grader accepts a known good solution and rejects a relevant bad one. Keep grading rules and held-out cases outside the builder's write scope.

**Held-out cases** are evaluation examples that the builder does not use during implementation. Explain the required behavior even when the builder cannot see hidden examples. [9]

Keep capability evaluations separate from regression tests. Capability evaluations measure performance on representative tasks. Regression tests detect a return of previously addressed failures. A fresh read-only reviewer can investigate consequential edge cases. Refer unresolved product taste, risk, or trade-offs to the relevant human decision owner.

For consequential runtime tool calls, enforce authorization outside the model before the action. Product deployment approval does not authorize every later action that an AI feature proposes.

### Report reliability and the cost of retries

Report first-attempt success and repeated-run reliability. `pass@k` measures whether at least one of `k` attempts succeeds. Use it when a verifier can select a successful candidate. `pass^k` measures whether every attempt succeeds. Use it when each run must be reliable. [9]

Publish the trial count, task mix, and uncertainty when sample size affects interpretation. Count costly retries, abandoned runs, and human rescues. An average success rate cannot offset a hard policy, data, or authorization failure.

## 5. Release with live evidence and a recovery path

A **canary** exposes a change to a limited, representative cohort before broader release. A **control** is a comparable cohort using the previous behavior. Set the observation window, minimum volume, expansion conditions, and abort conditions before exposure. Use a canary and control where the product allows a meaningful comparison. Missing or inconclusive telemetry requires a hold on exposure. [10]

A **service-level objective (SLO)** defines an agreed reliability target over a measurement window. Its **error budget** is the amount of failure that the service can tolerate within that window. If the budget is exhausted, follow the service's release policy rather than continuing feature rollout by default. [11]

Link the change ID to the agent run, source revision, artifact digest, release, and telemetry. Record tool decisions, outcome evidence, and costs without retaining raw secrets or restricted user data. Limit evidence access and set retention and expiry under policy. Give an operator authority to pause builds, revoke agent access, or disable a bad release.

**Rollback** restores an earlier software version. It does not undo a completed disclosure, migration, or external write. **Containment** limits further harm. **reconciliation** repairs affected data or external state. Rehearse data recovery, containment, or reconciliation where relevant. State which effects the recovery plan cannot reverse.

For runtime AI, monitor changes in input traffic and verified outcomes. Sample and replay affected cases when the input mix changes. Apply the agreed hold or fallback rule when task success falls or harmful outcomes rise. Treat model, tool, prompt, or retrieval changes as new release candidates, even without application code changes. [8] [9]

Route feedback to the part of the system that failed:

- A broken user journey needs a product regression test and a fix.
- A delivery-agent failure needs an evaluation case or a tighter tool or permission rule.
- A failed or unclear product hypothesis needs discovery and a proposed Goal Contract revision.
- Unused automation needs retirement, revoked identities, and data handling under retention policy.

Record the owner and next action. Healthy service telemetry can accompany a missed product goal.

## 6. Measure user outcomes and the delivery system

DORA publishes research and metrics for software delivery. Its 2025 findings describe AI as an amplifier of existing organizational conditions. [12] Its 2026 return on investment (ROI) report includes verification and rework costs in the return calculation. [13] METR's initial study found a slowdown for the people and tools in that study. Its follow-up describes selection and measurement problems that limited estimates of the newer effect. [14] Use a local baseline for comparable work.

**Time to verified preview** measures the interval from an agreed slice to verified private preview. Pair it with human review and rework, escaped defects, and live recovery during an initial pilot. An **escaped defect** reaches a later environment or users without earlier detection. Use service-level deployment measures when the deployment volume supports interpretation.

| Question | Measures and interpretation |
|---|---|
| **Did users benefit?** | Record one primary outcome and a counter-metric from the Goal Contract. Report the cohort, denominator, and window. Include failed and abandoned attempts. |
| **Did delivery improve?** | Use DORA's service-level measures: change lead time, deployment frequency, failed deployment recovery time, change fail rate, and deployment rework rate. Pair throughput with instability. Avoid deployment quotas and team rankings. [15] |
| **Did delegation save effort or cost?** | Divide independently accepted outputs by all eligible attempts, including failed, escalated, and abandoned runs. Track median review and rework time. Divide total pilot spend by accepted changes. Include model, tooling, compute, and human costs across successes and misses. State how shared costs are allocated. |
| **Did controls work?** | Record confirmed policy breaches, blocked actions, and unauthorized actions separately. Track missing gate evidence, escaped defects by severity, and recovery drill results. A confirmed protected-boundary failure requires review regardless of throughput gains. |

DORA's measures describe different parts of service delivery: [15]

- **Change lead time:** Time for a code change to reach production.
- **Deployment frequency:** How often the service reaches production with a deployment.
- **Failed deployment recovery time:** Time to recover from a failed deployment that requires intervention.
- **Change fail rate:** The share of deployments that require immediate intervention.
- **Deployment rework rate:** The share of unplanned deployments that address user-facing problems.

Compare work of similar scope and risk on the same service. Use a concurrent comparison or randomly assign comparable work where practical. For historical comparisons, separate task types and risk tiers and identify changes in the task mix. Count review queues and rework as delivery cost. Faster code production with a longer review queue may not reduce delivery time.

## 7. Example: make workspace exports faster

Support teams wait for ticket exports. The team proposes an asynchronous path that creates the file after accepting the request. A **feature flag** lets an authorized operator enable or disable that path. The existing exporter remains available as a fallback. The feature covers workspaces exporting up to 10,000 rows.

The following targets and observation limits are fictional. They illustrate a product decision, not a policy requirement or measured result.

| Measure or constraint | Fictional target or boundary |
|---|---|
| **Primary outcome** | Reduce the 95th-percentile time from request to usable file for completed exports from 90 seconds to 30 seconds. Measure over two weeks. |
| **Completion counter-metric** | Track the share of eligible requests that deliver a usable file within five minutes. Stalled attempts remain in the denominator. |
| **Hard constraints** | Preserve workspace isolation and export correctness. |
| **Initial live observation** | Hold for at least 24 hours and 200 eligible requests per cohort before considering expansion. |

The 95th percentile describes a time within which 95% of completed exports finish. Completed exports alone can hide stalled or failed requests. The completion counter-metric makes those failures visible.

### Build and verify in private development

Classify real support-data handling as T2. Use synthetic multi-workspace fixtures for isolated development and private preview. G0 needs a fixed goal, scope, criteria, verifier, and standing development permission. It does not require a new human approval for each slice.

Keep the existing authorization service and fallback exporter. Compare tuning the existing exporter, adding the asynchronous path, and doing nothing. One builder implements the job flow in isolation. An independent verifier owns the protected fixtures.

Require the verifier to establish these results:

- The usable file contains the correct rows for the authorized workspace.
- Repeated requests and retries produce one effective export.
- Access revoked after the job enters the queue blocks the later download.
- The combined flow produces a usable file, not only an endpoint response saying “accepted.”

At G1, do the required checks on the combined build and final file in a clean environment. Passing protected checks can advance the slice to private preview under existing policy. The product owner can assess the experience without approving each implementation step.

### Authorize and observe real exposure

Apply G2 before exposing real support data or causing live effects. The release owner authorizes the verified digest, representative canary, exposure limits, and recovery plan under existing policy. Compare equivalent workload slices and service health across the canary and control. Use the fictional observation limits above before considering expansion.

Hold exposure when telemetry is incomplete. Disable the path and start the incident process if any workspace-isolation violation occurs. Disabling the feature flag does not invalidate a file already issued. The response plan must address download revocation and data reconciliation. Rollback cannot remove information that someone already retrieved.

### Review the outcome

At G3, compare the two-week outcome with the primary target and completion counter-metric. If file time improves but completion falls, record that the goal was missed. The product owner decides whether to hold, reverse, or fix the change. Add any missed revoked-access case to the protected regression suite.

## 8. Start with one service and expand from evidence

Choose one service with working CI, usable telemetry, an accountable owner, and a private preview path. Start with one end-to-end slice and the records needed to verify it. Let routine scoped work reach verified preview without interim human approvals. Use readiness evidence to expand scope.

| Scope | Work | Evidence before expansion |
|---|---|---|
| **Read-only or shadow work where needed** | Replay representative tasks without privileged target writes. Establish comparable baselines and assess the verifier. | Denied actions stop. Handoffs preserve state. Known failures produce blocking evidence. Metrics have usable denominators. |
| **Bounded development and private preview** | Build approved slices with fixtures, standing development permission, and independent checks. Follow normal protected integration and release workflows. | Required evidence covers every candidate. No confirmed protected-boundary violation occurs. Recovery is rehearsed where relevant. Gains do not depend on weaker checks or unplanned rework. |
| **Selected consequential work** | Expand one task class or permission at a time. Add domain owners and an on-call recovery plan where applicable. | Agreed quality floors hold. A chosen delivery or cost measure improves. User outcomes and instability stay within agreed bounds. Insufficient samples keep scope at its current level. |

Read-only trials are useful when the team lacks evidence about the harness. They are not a mandatory waiting period for routine development with established controls. Keep a comparison cohort where practical. If review queues grow, improve acceptance examples or CI before adding another human checkpoint.

Use the [ADLC implementation kit](adlc-implementation-kit.md) for a Goal Contract, harness brief, verification receipt, release and outcome record, and pilot scorecard. Keep those records in the systems that already own the work. Add release details only when the work crosses into live use.

## References

[1]: https://agilemanifesto.org/principles.html "Principles behind the Agile Manifesto"
[2]: https://www.anthropic.com/research/building-effective-agents "Anthropic — Building effective agents"
[3]: https://openai.com/index/harness-engineering/ "OpenAI — Harness engineering in an agent-first world"
[4]: https://www.anthropic.com/engineering/harness-design-long-running-apps "Anthropic — Harness design for long-running application development"
[5]: https://csrc.nist.gov/pubs/sp/800/218/final "NIST SP 800-218 — Secure Software Development Framework v1.1"
[6]: https://slsa.dev/spec/v1.2/ "SLSA supply-chain security specification v1.2"
[7]: https://www.iso.org/standard/78176.html "ISO/IEC 25010:2023 — Product quality model"
[8]: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf "NIST AI 600-1 — Generative Artificial Intelligence Profile"
[9]: https://www.anthropic.com/research/demystifying-evals-for-ai-agents "Anthropic — Demystifying evals for AI agents"
[10]: https://sre.google/workbook/canarying-releases/ "Google SRE Workbook — Canarying releases"
[11]: https://sre.google/workbook/error-budget-policy/ "Google SRE Workbook — Example error budget policy"
[12]: https://dora.dev/dora-report-2025/ "DORA — State of AI-assisted Software Development 2025"
[13]: https://services.google.com/fh/files/misc/dora-roi-of-ai-assisted-software-development-2026.pdf "DORA — The ROI of AI-assisted Software Development v2026.1"
[14]: https://metr.org/blog/2026-02-24-uplift-update/ "METR — We are changing our developer productivity experiment design"
[15]: https://dora.dev/guides/dora-metrics/ "DORA’s software delivery performance metrics"
