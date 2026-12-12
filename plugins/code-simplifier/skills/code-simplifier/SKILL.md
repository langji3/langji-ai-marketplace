---
name: code-simplifier
description: Guide readable, predictable implementation when writing features or fixes, reviewing code quality, or simplifying existing code without changing its behavior.
---

# Code Simplifier

Write code a caller can use correctly and a maintainer can follow in order. Use the project's domain terms, error conventions, and test tools. Apply these judgments within the requested scope and the project's existing development workflow.

## Five rules for writing and simplifying code

1. **Name the business action and make effects visible.** A caller should be able to tell whether an operation reads, decides, or changes state. A method called `canSubmit` invites repeated calls; it should not also save a submission. For a new API, separate the check from the write when both operations are needed, or name the command for the action it performs.
2. **Give success, absence, and failure distinct meanings when callers need to distinguish them.** A successful query with no matches can return an empty list. Returning that same list after a database timeout tells the caller the query succeeded. Use the project's existing way to report failures; recover only when the fallback satisfies the contract.
3. **Keep the business flow readable in sequence.** Leave a short, single-use step inline if extracting it only makes the reader jump. Extract when a name can hide a complicated decision, share a rule, or mark a real boundary such as a transaction or permission check. Neither line count nor caller count decides this.
4. **Abstract around a real requirement.** Share logic when it represents the same rule and should change for the same reason. Two unrelated deadlines can both be 30 days today. Before adding a registry, query, configuration option, or wrapper, identify the present need it serves; before removing one, check its callers and the data it represents.
5. **Verify what a caller can observe.** Choose checks that would fail if the promised behavior broke. For a rejected debit, verify the reported failure *and* that the balance is unchanged. Avoid asserting private helper calls; a side effect such as charging a customer only once can itself be part of the contract.

## Apply the rules to the task

- **Feature or fix:** Read the relevant callers and nearby implementation. Identify the behavior the request adds or changes, implement it using the rules above, and verify the affected paths. Keep unrelated behavior and code outside the edit.
- **Simplification:** Establish existing behavior from callers, tests, and data or UI contracts before editing. Preserve accepted inputs, response contents and order, errors, permissions, transaction scope, persisted state, and observable effects on external systems. Check the before/after paths and run relevant verification. If a cleanup would change a contract, surface it separately. For example, keep an existing `ALL` option even if the current screen no longer displays it.
- **Review:** Judge a feature or fix against the requested behavior, and a cleanup against the existing contract. Report only concrete findings: location, consequence for a caller or maintainer, and a proportionate suggestion. Leave files untouched unless edits were requested. If there is no meaningful finding, say so.
