# When should CommCode refuse to undo its own edit?

A workbench stops halfway through a task. You reopen it, see an interrupted
change in the README and want your original text back. What would show that
restoring it would preserve work done since the interruption?

## Trace a recovery decision

Read the first case in the [recovery tests](test/recovery.test.mjs). It stores
the original README, the Git commit at the start of the task and a digest of
the replacement text. A digest is a fingerprint of the exact file bytes.
The test appends an interrupted change and creates a fresh agent to simulate
a restart.

1. Inspection finds the recorded commit and replacement bytes. The task is a
   `guarded_rollback_candidate`. The test reads the file again and finds the
   replacement still there. Inspection made no edit.
2. A separate rollback request checks the evidence again. In the example it
   restores the original bytes. A fresh inspection finds no interrupted task.

Now read the case called *partial writes and later user edits stay untouched
and require manual review*. The recorded task covers two paths. The README
contains an external edit and the expected new file is absent. The inventory
marks the task `manual_review_required`. The attempted rollback fails, and the
test reads back the external edit intact.

The two cases explain why checking only Git history would miss an important
risk. Someone can save an uncommitted change without moving the current commit.

## Reproduce the comparison

Use a trusted checkout with the [development prerequisites](README.md) and
dependencies installed. From the repository root, run the focused tests.

```sh
node --test test/recovery.test.mjs
```

For each case above, locate the assertion about the file contents after
inspection or refusal. A status label by itself cannot demonstrate that the
operator's bytes survived.

## Try it

1. All recorded files still match, but someone has made another commit. May
   the operator rely on the original recovery candidate?
2. A task passes inspection. A colleague then saves an edit in one affected
   file before the operator requests rollback. What should the operator expect?
3. A workspace contains 495 MiB of logical file data. An ordinary save would
   add 2 MiB net. Should it pass the documented storage check? Does a refusal
   mean the disk is full?

## Answer key

1. No. The changed commit fails the recorded Git HEAD check even if each file
   matches. Inspect the intervening commit and the current working tree.
2. The new bytes should cause the fresh check to refuse rollback. Preserve
   the work and compare the actual diff with the record before reconciling it.
3. Ordinary work has 512 minus 16, or 496 MiB available. The proposed total
   of 497 MiB crosses that threshold. The reserve protects recovery capacity.
   It says nothing about the host's free disk space.

The [recovery guide](docs/RECOVERY.md) describes a single-operator local
application. Its checks cannot exclude every external filesystem race.
The [verification record](docs/VERIFICATION.md) distinguishes controlled
tests from independent operator experience.
