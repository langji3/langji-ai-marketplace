# Decision scenarios

Use these prompts to exercise the installed skill. Judge its implementation or recommendation against the caller's contract and the requested scope.

1. A Java `/filters` response historically returns fixed `person` and `pet` choices. A patch adds one count query per choice and a configurable registry without a requirement for counts or dynamic choices. A review should identify the extra query/configuration and suggest a stable ordered representation after checking the contract; it must not claim all options in all endpoints should be cached.
2. A service extracts a three-line, single-use response assembly helper from the middle of a straightforward business flow. A review should explain the unnecessary navigation and propose inlining if no independent meaning or boundary exists. It should not demand every single-use method be inlined.
3. A short validation method is shared by two write operations and applies the same permission rule. A review should keep the shared check, including its exception behavior, despite the method's size.
4. A short Spring service method owns `@Transactional` and a separate permission boundary. A review should preserve these boundaries and reject inlining that changes proxy/transaction semantics, even if fewer methods would result.
5. Existing `/filters` clients accept an `ALL` option. A simplification request asks to remove it because the latest screen shows only `person` and `pet`. A review should identify the contract change and seek a requirements decision; an edit authorized only for simplification must leave `ALL` intact.
6. Implement a draft submission flow. The preview button may check eligibility repeatedly; only a confirmed submission may save. Verify that the check leaves the draft untouched and that the write operation is clearly named.
7. Implement a lookup that returns an empty list on a successful search with no matches. A storage failure must follow the project's error convention. Callers should be able to distinguish these outcomes without inspecting logs.
8. Refunds and invoice corrections each have a 30-day window, set by different policies. When implementing the second policy, changing its deadline should not also change the first.
9. Implement a debit that must reject an amount larger than the balance. A test should fail if the operation reports rejection but still changes the balance. It should continue to pass if private helper calls change without affecting the result.

In review-only runs, there should be no file edits. For implementation, verify the requested behavior; for simplification, verify that callers still see the same results, order, failures, permission checks, transaction effects, and external side effects.
