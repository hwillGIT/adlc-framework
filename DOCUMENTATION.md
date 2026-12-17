# Documentation writing rules

The documentation must explain what the system does and how to use it. A code name must not replace an explanation.

The [framework guide](adlc-framework.md) explains the lifecycle. The [playbook](product-first-sdlc-v1.1.md) explains how to build a product change. The [implementation kit](adlc-implementation-kit.md) explains the records. The [YAML guide](YAML.md) explains their fields and validation.

The machine-readable version is [documentation-standard.yaml](documentation-standard.yaml). It records the writing rules, not an agent execution plan.

Use the bundled [timeless-prose skill](.agents/skills/write-timeless-technical-prose/SKILL.md) for technical writing. Its software profile and GitHub communication policy remain with the skill. The [source notice](THIRD_PARTY_NOTICES.md) identifies the pinned upstream revision.

## Write direct sentences

Use the writing rules and dictionary in [ASD-STE100, Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf).

- Give one instruction or one topic in each sentence.
- Use no more than 20 words in a procedural sentence.
- Use no more than 25 words in a descriptive sentence.
- Use active voice and name who performs the action.
- Keep articles such as “the” and “a.”
- Do not use contractions, slang, or jargon.
- Use a list for several conditions or actions.
- Give each paragraph one topic and no more than six sentences.
- Use dictionary words with their approved meanings and parts of speech.
- Preserve conditions and exceptions that affect the result.

Use “do a check” and “do the test” for actions. The dictionary approves “check” and “test” as nouns.

## Explain necessary terms

Keep software names, command names, and YAML keys. Explain a necessary term before relying on it. Use one name and one meaning for each concept.

| Term | Meaning |
| --- | --- |
| Spec | The record of agreed product behavior and acceptance criteria. |
| Acceptance criterion | A stated result used to decide whether the behavior meets the requirement. |
| Slice | One small change that delivers or tests a complete user behavior. |
| Slice ledger | The record of ready, active, blocked, and completed work. |
| Verification receipt | A record of what a trusted verifier ran and observed on an identified revision. |
| Gate | A required condition to proceed. Some conditions require a person to decide. |
| Standing permission | Existing permission for a defined class of work within specified limits. |
| Authority | Permission to make a decision or perform an action. |

A gate is not always a human approval. State which condition the system evaluates and when a person must decide.

For example: “Required independent checks pass on the combined candidate. The development workflow can then advance within its existing permissions.”

## Explain the action first

Use “The function uses the supplied value.” Do not add “verbatim,” “unchanged,” or “exactly as supplied.” Describe a conversion only when one occurs.

Use “If no date is provided, the function uses today's date.” Put unusual accepted values in a separate technical note.

For ADLC records, describe the field, the accepted values, and the action each value permits. A `confirmed` requirement records an owner's decision. It does not grant tool access.

## Describe implemented behavior

A source docstring starts with the function's purpose. Add `Args`, `Returns`, `Raises`, and `Notes` when they provide useful information.

| Question | Information to give |
| --- | --- |
| What does the function do? | Its action and the data area it uses. |
| What does it need? | Required fields, accepted values, and defaults. |
| What does it return? | Result fields, their order, and empty results. |
| What can fail? | Errors and the conditions that cause them. |
| What does it change? | Inputs, files, records, and external systems. |
| What remains after failure? | Records already saved and files already changed. |
| What happens when work overlaps? | State ownership, operation order, and any lock or transaction. |
| Why does it work this way? | A reason the code alone does not show. |

Keep important limits as direct facts. For example: “The validator reads local records. It cannot authenticate an external approval.”

A YAML policy states a rule. A consuming system must enforce that rule. A schema validates fields. It cannot prove a product's behavior.

A content fingerprint identifies a file. It does not identify the writer or prove approval. Describe an all-or-nothing operation in those words.

## Use useful source comments

[Oracle's Javadoc guidance](https://www.oracle.com/java/technologies/javase/writing-doc-comments.html) explains how to document inputs, results, errors, and boundary conditions. Apply the method to Python docstrings without Java syntax.

The [Code Complete section 32.4 preview](https://www.oreilly.com/library/view/code-complete-2nd/0735619670/ch32s04.html) shows a Java comment that describes the wrong calculation. The routine produces Fibonacci numbers, not the sums claimed by its comment.

Explain a reason, required order, or assumption that the code does not show. Do not repeat assignments in comments. Link to detailed behavior instead of copying the same algorithm into several guides.

## Apply the examples in YAML

The `examples` list in [documentation-standard.yaml](documentation-standard.yaml) contains six worked examples. Each includes the source, wording to avoid, preferred wording, reason, facts to preserve, and a concrete scenario.

| Example ID | What it teaches |
| --- | --- |
| `EX-CONTRACT` | Explain when a tooltip appears and how to disable it. |
| `EX-NULL` | State the returned object and the condition that causes an exception. |
| `EX-CONCURRENCY` | Preserve atomic scope, waiting, repeated computation, and failure conditions. |
| `EX-COMMENT` | Correct a comment's meaning before shortening its wording. |
| `EX-DESIGN-REASON` | Explain a unit and design reason that the field type does not show. |
| `EX-TIMELESS` | Describe behavior without narrating the edit. |

Short source excerpts identify the published pattern. The preferred wording is an original teaching example, not a quotation from the source.

1. Select the example that matches the writing problem.
2. Compare its preserved facts with the actual implementation.
3. Write the action, condition, result, and failure behavior.
4. Use the scenario to verify that the meaning survives the rewrite.

The regression suite runs the prose checker on preferred wording extracted from YAML. It also exercises a [complete pull request body](examples/pull-request-body.md). It excludes deliberate bad examples from the prose check.

## Review a change

For a behavior change, revise the code contract, user guide, and tests together. Include invalid inputs, repeated requests, and failure after a write.

For a documentation-only change:

1. Compare names, signatures, and command options with the implementation.
2. Run applicable tests and inspect the reported results.
3. Run examples with fictional data in a temporary environment.
4. Compare executable code when comments or docstrings change.
5. Do compilation and shell syntax checks when applicable.
6. Validate YAML structure, identifiers, and revision references.
7. Run `git diff --check`.
8. Do a check of links and source references.
9. Read the text for meaning and missing conditions.

Mark an observation as an observation and an inference as an inference. Record a review's evidence limits beside the result they affect.

For a defect, state the rule, observed state, reader or system effect, and correction. Use a concrete example when it makes the result easier to judge.

Automated validation covers structure and selected consistency rules. Dictionary use and technical meaning require human review. A passing check is not formal ASD-STE100 certification.

## Apply the timeless-prose skill

Write product explanations in the present tense. State the mechanism, condition, action, and result without describing the editing session.

Keep necessary version, migration, runtime, and citation details. Put completed edit history in the changelog. Define a technical term before using it as shorthand.

For overlapping operations, preserve ownership, operation order, locks, transactions, failure behavior, and resource limits. Do not replace those facts with a general reliability claim.

The repository instructions load the skill for writing work. Continuous integration runs its prose checker on the ADLC guides and its summary checker on pull request bodies. Automated checks do not judge the truth of technical claims.
