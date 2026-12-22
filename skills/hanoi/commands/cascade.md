---
name: cascade
description: Place one commit on one branch of a stack and replay every branch above it, in a clone, with git rebase --update-refs. Prove that nothing else changed, and hand over one atomic push command. Run only when the operator names cascade.
---

# hanoi cascade: one commit, and every branch above it

`cascade` places one commit on one branch of a stack, and replays each
branch above that branch onto it. It works in a clone, proves that
nothing else changed, and ends with one `git push` command that the
session of the operator runs. Run it only when the operator names it.

> Run once by hand in the first run. An operator has not corrected this
> procedure yet. Show the operator the plan before the first command.

It rewrites the head of each branch above the commit. Each such pull
request then has a new head, and its pinned head in a kit is stale. Fix
the set again after a cascade, by [set.md](set.md).

In the commands, `B` is the branch that takes the commit, `TOP` is the
top branch of the stack, and `TRUNK` is the trunk. `work` holds the path
of a new clone, and `old` the path of a new, empty directory for the old
heads.

## Choose the care

Read [references/care.md](../references/care.md), show the operator the
recommendation and its reason, and wait for `plain` or `proven`. The
commands below are the care `proven`. At `plain`, where the members are
a stack on the forge, place the commit on `B` in a checkout, run
`gh stack rebase --upstack` from `B`, check the top with one
`git range-diff`, and push with `gh stack push`.

## Before the first command

1. Run [snapshot.md](snapshot.md). A cascade ends in a forced push, and
   the bundle restores each old head.
2. Work in a clone, and never in a checkout of the operator. A rebase
   moves branches and rewrites a working tree, and the operator has work
   in that tree.

       git clone URL "$work"

3. Make a local branch for each member, from bottom to top, and record
   each old head:

       mkdir -p "$old"
       for b in BRANCH_1 BRANCH_2 BRANCH_3; do
         git -C "$work" branch "$b" "origin/$b"
         git -C "$work" rev-parse "refs/remotes/origin/$b" > "$old/$b"
       done

   Expect: each file of `$old` holds the pinned head of its branch. Take
   each sha from this output, and never expand a short sha by hand.

## Place the commit, and replay

Place the one commit on `B`. Then rebase the top branch onto it:

    git -C "$work" switch B
    # make the one change, and commit it once
    git -C "$work" switch TOP
    git -C "$work" rebase --update-refs --onto B "$(cat "$old/B")"

`--update-refs` moves each branch between `B` and `TOP` as its commits
are replayed. Expect: `Successfully rebased and updated refs/heads/TOP`,
and under `Updated the following refs with --update-refs:` each branch
between the two.

If the rebase stops on a conflict, run `git -C "$work" rebase --abort`
and report the branch and the file. Do not resolve a conflict here. A
resolution is a second change, and the proofs below pass for one change
only.

If `B` is `TOP`, there is no branch above it, and no rebase to run.

## Prove that nothing else changed

Both proofs must pass before a push command is written. A plain rebase
drops a merge commit and says nothing, so check first that the range
holds none: `git -C "$work" rev-list --merges --count "origin/TRUNK..TOP"`
prints `0`.

1. For each moved branch, the diff of its old head and its new head is
   the one intended change:

       for b in B BRANCH_ABOVE TOP; do
         git -C "$work" diff "$(cat "$old/$b")" "refs/heads/$b" \
           | git patch-id --stable | cut -d' ' -f1
       done

   Expect: the same id on each line. Then read
   `git -C "$work" diff "$(cat "$old/B")" B` once: it is the
   change that the operator asked for, and nothing more. If one id
   differs, read the diff of that branch. A branch above that edits the
   same lines gives another id for a correct replay.
2. Each commit is equal but the new one:

       git -C "$work" range-diff \
         "origin/TRUNK..$(cat "$old/TOP")" "origin/TRUNK..TOP"

   Expect: `=` on each line but one, and that one line shows the new
   commit as `-:  ------- > N:`. A line with `!` is a commit that
   changed. Stop and report it.

## Hand over one push command

A subagent never pushes. Write one command, with one lease for each
moved branch, each on the old head of that branch:

    git -C "$work" push --atomic \
      --force-with-lease=B:OLD_B \
      --force-with-lease=BRANCH_ABOVE:OLD_ABOVE \
      --force-with-lease=TOP:OLD_TOP \
      origin B BRANCH_ABOVE TOP

Give it to the session that the operator watches, with the two proofs.
That session shows the command to the operator and runs it. `--atomic`
moves each branch or none. A lease fails if a branch moved on the forge
since the old head was read. If a lease fails, stop. Do not write a new
lease from the new head: someone pushed, and that work is not in the
replay.

Expect: one line for each branch, and then, for each member:

    gh pr view N -R OWNER/REPO --json headRefOid -q .headRefOid

prints the new head of its branch.

## A branch that is checked out in a worktree

After the push, a checkout of the operator still holds each old head.
git refuses to move a branch from one checkout while another worktree
has that branch checked out:

```text
fatal: cannot force update the branch 'BRANCH' used by worktree at 'PATH'
```

Do not free it yourself. Tell the operator the two commands that free
the branch and move it, and the one that returns to it:

    git -C PATH switch --detach
    git -C CHECKOUT branch -f BRANCH origin/BRANCH
    git -C PATH switch BRANCH

`switch --detach` leaves the files of that worktree as they are, and
frees the branch. The worktree must be clean before the last command.

## Limits

There is no cascade for a change that conflicts above it. That change
is made on each branch by hand, and the operator decides how. For one
commit for each pull request, read
[seal of kabpr](../../kabpr/commands/seal.md), which rebases with
`rebase.updateRefs=false` and pushes one branch at a time.
