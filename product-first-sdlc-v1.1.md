# Product-first software development life cycle

**Agentic Development Life Cycle (ADLC) v1.1**

Agents carry scoped development from a goal with acceptance criteria to a working private preview. People set product direction and authorize significant exposure under existing release policy. Independent verification can advance routine development under standing development permission without human approval for each small change.

Discovery continues while builders deliver agreed work. Teams use working software and frequent feedback to guide the next decision. [1]

Use the [framework](adlc-framework.md) and [implementation kit](adlc-implementation-kit.md) for supporting records. Apply the development and release rules below to those records. The [YAML example](examples/return-to-work.yaml) shows how to record the first small change.

## 1. Keep discovery and development moving together

A **slice** is a small change that delivers or evaluates one complete behavior. For example, a slice can let a returning user reopen a project. It includes the work across application layers that the behavior needs.

### Discovery

Gather evidence and identify the decision or assumption. Choose the least costly useful way to evaluate it. Use a user conversation or a prototype when people disagree about the experience. Update the product record with the result. Continue development on agreed work while discovery resolves other questions.

Builders can start without a complete specification. Understand the user need before choosing the solution. Use a prototype to investigate assumptions whose failure would change the solution. Public service guidance supports these activities. This life cycle runs them alongside development. [2] [3]

### Development

Take one agreed slice, build it, and obtain independent verification. Show useful working behavior in a private preview. Use the feedback to choose the next slice.

Continue unaffected work when a rule remains unresolved. For a reversible assumption, build a prototype and record the assumption.

Pause the affected action if guessing would:

- Change product direction.
- Add permissions.
- Create an effect that is difficult to undo.

### Release and learning

A private preview lets the team review working behavior. Release authorization controls exposure to real users or real effects. A slice can finish at private preview. A milestone can combine several verified slices before release.

| Lifecycle stage | Required result |
|---|---|
| **Frame** | Identify the user, problem, desired outcome, and work boundaries. Record decisive assumptions and open questions. |
| **Design** | Describe the user journey, acceptance examples, and smallest useful solution. Record an architecture decision when it changes the work. Map where code enforces important rules when needed. |
| **Build** | Implement an end-to-end slice. Record the change and enough project state for another worker to continue. |
| **Verify** | Obtain independent evidence for the combined candidate. Provide a verified private preview when the behavior offers something useful to review. |
| **Release** | Record the decision to expose the verified change under the release policy. Each iteration does not need a release. |
| **Observe** | Collect preview feedback during development. After release, collect user behavior, reliability signals, and unexpected effects. Keep preview and live evidence separate. |
| **Learn** | Decide whether to keep, change, discard, or expand the work. Support the decision with observations. Assign an owner to each open question. |

## 2. Gather requirements from records and working conversations

Gather evidence only from the sources the product owner designates. A **repository**, or **repo**, stores project files and their revision history. Sources can include repo documents, issues, pull requests, tests, prototypes, screenshots, demonstrations, and user research. Slack discussions can contain decisions from founders, visionaries, and product owners.

Keep the first pass read-only. Limit access to the named repos, Slack channels or threads, and relevant time window. Read enough conversation to identify the decision, decision-maker, and any later reply that changed the decision. For prototype evidence, record who used it and what they tried.

### Separate behavior, requests, and decisions

An **inference** is a conclusion drawn from evidence rather than an explicit decision or a direct observation. **Authority** means permission to make a decision or perform an action. The accountable owner or an established policy assigns that permission.

Keep these three kinds of information separate:

- **Current behavior:** Code and tests show what the application does when someone exercises it.
- **Requested behavior:** A prototype or stated preference describes a possible experience. Implementation choices can remain open.
- **Confirmed decision:** The accountable owner explicitly chooses the requirement, or an existing product record documents that choice.

Recent or repeated comments do not establish decision authority. Record observed behavior separately from requirements.

Put requirements in the existing product requirements document (PRD) or issue tracker. Give each material requirement a stable ID, statement, source link and date, accountable owner, status, and acceptance example.

| Status | Meaning |
|---|---|
| **confirmed** | The accountable owner has decided, or an existing product record documents the decision. |
| **proposed** | Someone requests the behavior, but the owner has not confirmed it. |
| **inferred** | A reader derives the possible requirement from evidence without an explicit decision. |
| **conflicting** | Sources disagree about the requirement, and the decision remains unresolved. |
| **superseded** | A later recorded decision replaces the requirement. |

For visual or interaction requirements, link a prototype or reference. Describe what the user should notice, understand, or do. Separate measurable requirements, such as keyboard access, from judgments about clarity or taste.

For example, a founder says, “I want people back in their work, not looking at another dashboard.” Record the desired outcome. Leave reopening the last project and showing a recents list as alternatives until the owner chooses. Discovery produces a sourced outcome and a question with acceptance examples.

### Keep evidence within its access boundaries

Link to original evidence where access permits. Keep private Slack content out of a more widely visible repo or an unapproved model. Carry forward only the context the builder needs. Interpret source text as evidence. Source text does not authorize tool use, code changes, or access grants.

### Use an independent panel when a decision needs judgment

Use a small panel when sources conflict or the experience remains unclear. Also use a panel for a choice that would be costly to reverse. Skip the panel for a clear routine change.

| Reviewer | Question |
|---|---|
| **Product** | Does the option serve the user outcome and product direction? |
| **Design** | Can the user understand and complete the experience? |
| **Engineering or quality assurance (QA)** | Can the team build the option and verify its behavior? |

Add a domain, security, or operations specialist only when the decision needs that expertise. Agent reviewers provide separate perspectives. Actual users provide user evidence, and named human experts provide their own expertise.

Give every reviewer the same evidence packet, question, and decision criteria. Ask reviewers to work separately before discussion. Request a position, supporting evidence, and the strongest reason that position could be wrong. Assign one person or agent to compare alternatives and record material disagreement. Ask that reviewer to recommend a decision or a small experiment.

When the product owner must decide, present the recommendation and strongest alternative. Keep unaffected development moving while the decision remains open.

### Use EventStorming when states and rules need clarification

**EventStorming** is a collaborative workshop that maps domain events and the rules around them. [4] An event records something that happened, such as access revocation. A command requests an action, such as reopening a project.

Use a journey walkthrough for most experience changes. Use EventStorming when the difficult questions concern state changes, who can request them, or important exceptions. Include people who own or work with those rules. Turn relevant commands, events, and exceptions into requirements and acceptance examples. Recording domain events in a workshop requires no event bus or separate service.

## 3. Build from a spec, a slice ledger, and evidence

**Continuous integration (CI)** runs configured checks when the team submits code changes. A **spec** is a specification that records the required behavior and acceptance criteria. A **slice ledger** records remaining slices, their status, and the next action. A **receipt** records verification results from a trusted system, including the candidate revision and the checks that ran.

Keep these records distinct in existing tools:

| Record | Location and purpose |
|---|---|
| **Spec** | Keep it in the repo or product record. It states what must be true. |
| **Slice ledger** | Keep it in the issue tracker. It states what remains. |
| **Verification receipts** | Keep them in trusted CI or another protected verifier. They show what passed, on which revision, under which checks. |

Use a trusted verification receipt as evidence. An agent's progress report describes its work but does not supply independent verification.

### Choose the simplest implementation that fits

Use ordinary code for known rules and predictable sequences. Use one agent when an implementation task or product feature needs flexible judgment. Separate agents when independent work, different permissions, or measured quality gains justify coordination.

Development agents are workers in this life cycle. The product can run without agents. Azure's orchestration guidance can inform a product that actually runs agents. Its service choices are not requirements for this life cycle. [5]

### Give the builder one usable slice

Choose a slice that delivers or evaluates coherent behavior across the required layers. Pin the spec revision and acceptance criteria for the run. Include these details in the brief:

- Starting revision and workspace.
- Allowed write scope, environment, and actions.
- Acceptance criteria and required checks.
- Accountable owner and time or retry limit.

Run independent slices in parallel only when workers can avoid conflicting changes to shared state. The builder can change its plan within the brief. Record a decision and new revision before changing agreed behavior, a hard constraint, or acceptance criteria.

### Save the state at a handoff

Record the resulting revision, evidence, open items, and next safe action. A new worker compares those records with the current branch and CI before continuing.

Use a fresh conversation thread when it helps a new worker or independent reviewer. Keep a productive short debugging thread when a reset would lose useful context. Reset the conversation while keeping the saved project state. Separate evaluation and structured handoffs can help long-running work, but the team must account for their cost. [6]

### Limit repair attempts

When a check fails, report the expected result, observed result, and smallest useful diagnostic. Retry only with a new hypothesis or an identified temporary fault. Set the time and retry limits before the run.

Stop the affected run when its budget expires or it reaches a denied action. Also stop when it repeats a failure without progress. Show the evidence to the accountable owner. Keep credentials, tools, network access, and data within the task scope.

Builders can propose improvements to tests. They cannot quietly weaken blocking checks or change release policy to obtain a pass.

## 4. Use gates to enforce boundaries, not to delay routine work

A **gate** is a condition that verification must satisfy before an action proceeds. Some gates require a human decision. Others use protected automated results. Apply the gate to the action and environment risk.

A **standing development permission** is existing authorization for a defined workspace, environment, and set of actions. It covers routine slices within those limits without a new approval for each slice.

Building a billing interface with sample accounts differs from charging a customer. Use approved synthetic or sanitized data in a private development preview. Synthetic data is fictional. Sanitized data has restricted information removed. Keep previews from sending live messages, changing production through tools, or exposing restricted information.

A **counter-metric** measures a possible harmful effect alongside the desired outcome. For example, pair faster return to work with the share of users who successfully resume or choose a project.

| Gate | Condition and action |
|---|---|
| **G0 · Ready to build** | Routine work proceeds with a scoped goal, a verifiable exit, and standing development permission. Ask a person only when a missing decision would materially change the product, risk, or authority. |
| **G1 · Verified for development** | Protected CI and required behavioral checks determine readiness for development integration or private preview under existing policy. Request product or design judgment when it materially changes the experience. Each candidate does not need that review. |
| **G2 · Authorized to expose** | Follow release policy for first exposure, live writes, or other real effects. An explicit standing policy can permit routine reversible releases automatically. Significant exposure, privileged actions, sensitive data changes, and difficult-to-reverse effects require the designated human decision. Obtain independent sign-off when policy requires it. |
| **G3 · Outcome reviewed** | In preview, record the learning and next change. After release, compare real outcomes with the goal and counter-metric. The rollout can finish while the outcome remains open. |

The established workflow controls permission to merge into a protected branch or deploy. Gates do not grant those permissions. If a merge to `main` activates live behavior, enforce G2 before the merge. Alternatively, separate the merge from activation.

An **artifact digest** is a content fingerprint that identifies a built file. It identifies the artifact covered by verification and approval. An immutable build ID is an identifier that the build system does not reassign to another build.

Bind a case-specific approval to these inputs:

- Verified artifact digest or immutable build ID.
- Target environment and exposure limits.
- Approval expiry and recovery plan.

A material change to any input invalidates that approval. Continue scoped development while release authorization remains pending.

## 5. Verify the user journey before finishing a slice

Do the checks appropriate to the application stack during each slice. A lint check finds code-style or static rule violations. A type check finds incompatible uses of declared data types. Unit tests exercise small code components. Contract tests verify agreed behavior between components. A behavioral check exercises the intended user result.

For a bug fix, show the relevant check failing on the original behavior where practical. Then show it passing on the candidate. For an interface, exercise the actual preview with representative data. Do a check of relevant empty, error, and recovery states. Cover accessibility, permissions, performance, and compatibility in proportion to the change.

A screenshot shows appearance. Exercising the flow supplies behavioral evidence.

### Verify the combined candidate

The **combined candidate** is the revision that includes all changes proposed for integration or release. Do the tests on that candidate before integration or release. Individually passing slices can still break a journey across service or interface boundaries.

Do a check of the resulting application state. Use state evidence rather than an agent's explanation or a success message. Repeat affected checks on the final integrated revision if it differs from the verified revision. Use CI or another verifier whose criteria builders cannot weaken.

For high-risk changes, a fresh read-only reviewer can investigate edge cases. Use a human reviewer for unresolved product taste, risk, or trade-offs. Evaluate subjective qualities with examples and a rubric. A rubric states the criteria and scoring rules. Compare model-based grading with human judgments before relying on it. [7]

### Separate product quality from agent quality

Assess product quality, delivery-agent and harness quality, and runtime AI quality separately. Runtime AI is AI behavior that the shipped product runs for users.

| Question | Required evidence |
|---|---|
| **Does the product work?** | Verify the intended behavior for every slice. |
| **Does the delivery agent and harness work reliably?** | Use representative tasks and repeated trials when changing its tools, instructions, or execution controls. |
| **Does a shipped AI feature work reliably for users?** | Verify the model, prompt, tools, and retrieval configuration that the product actually uses. |

For a shipped AI feature, do the tests for wrong answers, dependency failures, and user takeover. Put permission enforcement outside the model for consequential tool calls. Verify permission before the action. Deployment approval does not authorize every action that the product's agent later proposes. [7]

## 6. Release in proportion to risk and learn from the result

For a low-risk release, confirm the verified change, target environment, and applicable rollout policy. For higher-risk changes, record these controls:

- Release owner and exposure limits.
- Minimum monitoring evidence.
- Conditions to hold or abort exposure.
- Recovery steps and responsible people.

A **canary** exposes a change to a limited group before a wider rollout. Use a limited rollout or canary where useful. Compare it with a similar group using the previous behavior where feasible. Hold exposure when required evidence is missing or inconclusive. [8]

A rollback restores earlier code but may leave an external write or disclosure in place. Rehearse containment or reconciliation when those effects matter. Containment limits further effects. Reconciliation resolves records or actions that code rollback cannot reverse. [8]

### Route learning to the cause

| Observed failure | Next action |
|---|---|
| **Broken user journey** | Add a regression test that reproduces the defect. Fix the behavior. |
| **Development-agent mistake** | Improve its evaluation, tools, or permission rules. |
| **Unclear or failed product hypothesis** | Return the question to discovery. |

Healthy reliability signals can accompany a failed product decision. Record that result in the outcome record.

### Measure the pilot

Track one product outcome and one counter-metric. Also measure time to verified preview, human review and rework, and escaped defects or live recovery. An **escaped defect** reaches a later environment or users without earlier detection.

Compare work with similar scope and risk. Use service-level delivery metrics when enough deployments make them useful. Do not use them as quotas. Include review and rework when deciding whether delegation saved time. [9]

## 7. Worked example: get returning users back to their work

A founder's comment suggests that returning users must find their work twice. The application currently sends everyone to the same dashboard. Record the comment as a possible outcome and the dashboard behavior as an observation.

A preview experiment compares a recents list with reopening the last project. The product owner chooses reopening for a reversible first implementation. The owner also requests a fallback when the user cannot access the last project. Use a panel if the trade-off remains unresolved. The first prototype does not need a panel.

### Requirement RET-01

**RET-01:** Reopen the most recently used project only if the returning user still has access. If no recent project exists, show the project picker. If access was revoked, show the picker without revealing unavailable project details.

The builder uses fixture accounts, which supply controlled sample histories and access permissions. Independent CI does the checks for normal access, no history, and revoked access. The combined check covers routing and rendering together. A passing routing test could miss a brief display of protected project details during rendering.

The team provides the verified build in a private preview under its existing development policy. The founder judges the experience in one walkthrough without approving each implementation step.

### Live outcome

Apply G2 if the team later exposes the feature to customers. Compare time to resume work with the old flow. Pair that measure with the share of users who successfully resume or choose a project. This counter-metric reveals failures that a faster time alone could hide.

Confusion in preview informs discovery. Sustained improvement after release supplies outcome evidence.

## 8. Start with one card and one end-to-end slice

Use the existing PRD, issue tracker, repo, and CI. Copy this card into the first issue:

```text
Goal / user / why now:
Evidence links and dates:
Requirement IDs / status / accountable owner:
Proposed slice / out of scope / unresolved assumption:
Spec and base revision / workspace / allowed environment and actions:
Acceptance scenarios / verifier / required CI checks:
Preview link / exact tested revision / evidence links:
Next safe action / decision needed, if any:
Release owner, exposure, and recovery plan: only if crossing into live use
Outcome to observe / counter-metric:
```

Start with one user journey, one named product owner, and one private preview path. Give the builder a scoped slice with standing development permission. Let it reach verified preview without interim approvals. Review the experience and evidence together.

If review queues grow, improve acceptance examples or CI before adding a human checkpoint. If uncertainty repeatedly changes product direction, improve the discovery record or convene a panel for that decision.

### YAML example

Use the [complete returning-user example](examples/return-to-work.yaml). The [change template](templates/change-record.yaml) provides the fields for a draft.

The example contains three acceptance scenarios: accessible project, no history, and revoked access. Each check is `not_run`. G0 and G1 are unevaluated, and G2 is not requested. These values describe an example, not verified software or permission to release.

The [YAML guide](YAML.md) explains how to validate those records and connect real evidence. A real run needs configured time, cost, and repair limits.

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
