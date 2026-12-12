# Code Simplifier

Use Code Simplifier when writing a feature, simplifying existing code, or reviewing a change. It helps you choose names that reveal side effects, distinguish failure from a valid empty result, keep business logic easy to follow, share abstractions when they represent the same rule, and test what callers observe.

Install `code-simplifier` from [Langji AI Marketplace](https://github.com/langji3/langji-ai-marketplace) in Codex or Claude Code. When implementing a feature it follows the requested contract and project conventions. When simplifying it preserves existing behavior. In a review it reports findings without editing files. See the [skill](skills/code-simplifier/SKILL.md) for examples.

To fork it, edit the skill and both plugin manifests, then run `python scripts/validate.py`. The [decision scenarios](tests/scenarios.md), [attribution](NOTICE.md), and [Apache-2.0 license](LICENSE) are included.
