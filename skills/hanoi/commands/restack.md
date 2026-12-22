---
name: restack
description: Replay the open members of a stack onto the trunk after the members below them merged. The tool of the forge does it for a stack on the forge; else git rebase --update-refs --onto, in a clone. Run only when the operator names restack.
---

# hanoi restack: the members that are left, onto the trunk

`restack` replays each open member of a stack onto the trunk, after the
members below them merged. Run it only when the operator names it.

> The commands of "By hand" ran once in the first run. "With the tool of
> the forge" has not run. An operator has not corrected this procedure
> yet. Show the operator the plan before the first command.

## Why a merge leaves this to do

A squash puts one new commit on the trunk for each merged member. The
members above still sit on the old commits that those squashes
replaced, and git does not know that the two are the same work. The
forge moves the base of the next member to the trunk, and moves nothing
else. So that member shows every commit below it as its own, and a
merge of it conflicts.

    gh pr view N -R OWNER/REPO --json commits,changedFiles \
      -q '"\(.commits|length) commits, \(.changedFiles) files"'
    git diff --shortstat origin/TRUNK origin/BRANCH

Expect, before a restack: the first line counts far more than the
second. After it, they agree.

No commit changes in a restack. Each open branch keeps its own commits
and its messages, and only the shas move. So each head that a kit
pinned is stale: fix the set again, by [set.md](set.md).

## Choose the care

Read [references/care.md](../references/care.md), show the operator the
recommendation and its reason, and wait for `plain` or `proven`.

## With the tool of the forge

For members that are a stack on the forge (see [link.md](link.md)), and
the care `plain`:

    gh stack sync

It fetches, moves the trunk forward, replays each branch onto its
parent, and pushes them all at once with a lease on each. If a replay
conflicts, it restores each branch and says so: go on by hand.

Then check one branch, the top:

    git range-diff OLD_BASE..OLD_TOP origin/TRUNK..TOP

Expect: `=` on each line. `OLD_BASE` and `OLD_TOP` are in the snapshot.

## By hand

For members that are no stack on the forge, for the care `proven`, or
after a conflict of the tool. Work in a clone, as
[cascade.md](cascade.md) does, with a local branch for each open member
and its old head recorded.

1. Find the old base: the head of the merged branch that the bottom
   open member sat on. Its tree is the tree of the squash commit of that
   merged member:

       git -C "$work" diff --stat OLD_BASE SQUASH_COMMIT

   Expect: no output. If there is output, the trunk holds something that
   the old base did not: stop, and show it to the operator.

2. `proven` only. A plain rebase drops a merge commit and says nothing:

       git -C "$work" rev-list --merges --count OLD_BASE..TOP

   Expect: `0`. Else stop.

3. Replay a chain from its top:

       git -C "$work" switch TOP
       git -C "$work" rebase --update-refs --onto origin/TRUNK OLD_BASE

   A stack that forks is a tree. Replay the longest chain first, and
   then each fork onto the new head of the branch that it forks from:

       git -C "$work" switch FORK_TOP
       git -C "$work" rebase --update-refs --onto PARENT "$(cat "$old/PARENT")"

4. If a replay stops on a conflict, run `git -C "$work" rebase --abort`
   and report the branch, the commit and the file. Resolve none.

5. Prove it, at the care that the operator elected. `plain`: the one
   range-diff above. `proven`: for each moved branch, the range-diff
   against its own old base, the same count of commits, and

       git -C "$work" diff OLD_HEAD BRANCH

   equal to `git -C "$work" diff OLD_BASE origin/TRUNK`: the branch
   gained what the trunk gained, and nothing else.

6. Push as [cascade.md](cascade.md) says, with one `--atomic` command
   and a lease on each old head.

## After it

Link the members that are left as a stack on the forge, by
[link.md](link.md), so that the next restack is the one command of the
tool.
