## Foundations and future direction

CommCode aims to make software creation a capability people can own. Its current single-operator development workbench keeps projects in ordinary Git repositories and combines editing, tests, previews and reviewable model proposals. The revised paper explains current recovery/storage controls, their limits and the evidence still needed for live inference and user benefit.

Read the **[project whitepaper](https://github.com/Albertito-AI/CommCode/wiki/Whitepaper)** for definitions, worked examples and counterexamples, a claim-evidence map, reproduction instructions, related research and teaching questions.

Prepared for Albert Tan Sin Hon with AI assistance. Foundational paper: 2 November 2026; documentation revision: 15 November 2026. The paper separates implementation facts, historical verification and proposed research. It is not independent peer review. Existing project licences and data boundaries remain unchanged.

The [versioned publication source](https://github.com/Albertito-AI/CommCode/blob/main/wiki/Whitepaper.md) and [publication notes](https://github.com/Albertito-AI/CommCode/blob/main/wiki/README.md) identify the update process. The [inspected implementation baseline](https://github.com/Albertito-AI/CommCode/tree/0e5a4e357e6bf357df49250ea745298fb698bfb4) fixes the code discussed in this revision.

## Test the argument

**A colleague edits a file after a proposed change was prepared. Can the proposal still be undone cleanly?**

Make an unrelated edit before applying the proposal. Record what changed and check that rejecting a stale proposal leaves the edited file intact.

[Open the exercise, check the sources and compare your answer](https://albertito-ai.github.io/Albertito-AI/projects/#try-CommCode). The exercise uses a dated source snapshot. Treat the paper and later software changes as separate records.
