# CommCode · Reproducibility exercise

**A colleague edits a file after a proposed change was prepared. Can the proposal still be undone cleanly?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/CommCode/tree/461a44cde72738ff82cc03394761b7168401ebeb). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Compare the original and current revision, identify overlap, and rehearse the reversal in an isolated copy. Retain later independent edits.

**Boundary of the conclusion**
Stop at an unresolved overlap. Never use the working copy as a disposable test.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/CommCode/blob/461a44cde72738ff82cc03394761b7168401ebeb/README.md)
- [docs/VERIFICATION.md](https://github.com/Albertito-AI/CommCode/blob/461a44cde72738ff82cc03394761b7168401ebeb/docs/VERIFICATION.md)
- [docs/TROUBLESHOOTING.md](https://github.com/Albertito-AI/CommCode/blob/461a44cde72738ff82cc03394761b7168401ebeb/docs/TROUBLESHOOTING.md)
- [docs/AI_PROVIDERS.md](https://github.com/Albertito-AI/CommCode/blob/461a44cde72738ff82cc03394761b7168401ebeb/docs/AI_PROVIDERS.md)

## Compare the workflow

Reverse one earlier edit after both independent and conflicting later edits in a disposable repository.

Use [Git revert](https://git-scm.com/docs/git-revert) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Unrelated edits preserved, correctly reported conflicts and intervention time.
- **Scope** Use the same committed history. Report unsaved editor behaviour separately.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
79d41bb93cee75463f81dda282c3febb9b73bd4cdf793f2c4c8d19598e23b0bc  README.md
fa4005392ec6e88f9d82010e4f3e829489a3842dee1f4b58c7e677754a6ac4a9  docs/VERIFICATION.md
e9e51c1ccc1238e88d02f332544d8b0f6f73384f5148732950034c07a7b65e27  docs/TROUBLESHOOTING.md
00c524fdaacef6e575713880037aa0d1855c25cc286976b4b6ac613bfa359219  docs/AI_PROVIDERS.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
