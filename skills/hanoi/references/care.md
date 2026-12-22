---
name: care
description: The care that an operation takes when it moves branches. Two levels, plain and proven. The operator elects one at each run; hanoi recommends one and says why.
---

# The care of an operation that moves branches

`cascade` and `restack` rewrite the head of each branch that they move.
How much they check before the push is a choice of the operator, made at
each run. hanoi never elects a level, and the level of an earlier run is
no choice for this one.

## The two levels

| | `plain` | `proven` |
|---|---|---|
| Snapshot first, by [snapshot.md](../commands/snapshot.md) | yes | yes |
| Replay | the tool of the forge, where the members are a stack on the forge; else the commands of the operation | the commands of the operation, in a clone |
| Stop on a merge commit in the range | no | yes |
| Stop on a conflict, and resolve none | yes | yes |
| Proof | one `git range-diff` of the top branch, after the replay | for each moved branch: the range-diff, the count of its commits, and the diff of its old and new head |
| Tests before the push | none: the checks of the forge run on each pushed head | at the bottom and at the top of what moved |
| Push | with a lease on each old head, by the tool or by one `--atomic` command | one `--atomic` command with a lease on each old head, handed to the session that the operator watches |

`plain` trusts the forge to know what is safe, and keeps the way back.
`proven` shows, branch by branch, that the replay changed nothing but
what was asked.

The snapshot stays at both levels. It costs seconds, and it is the only
way back when a tool moves twenty branches in a way that nobody
expected.

## What hanoi recommends, and why

Recommend `proven` when one of these holds, and name the one that does:

- The checks of the members are red before the operation. A red check
  after it then tells nothing, and only the proof says that the replay
  is not the cause.
- The operation tests an assumption: "this one commit turns the checks
  green". The proof separates the assumption from the replay.
- The tool of the forge has not run on a stack of this shape in this
  repository: a tree, a stack across forks, a stack whose bottom was
  squashed.
- The members are not a stack on the forge, so no tool knows their
  order.

Else recommend `plain`. A replay after a merge, on members that are a
stack on the forge, with green checks, is what the tool of the forge is
for.

## Ask

Show the operator, in one message: the operation, the branches that
move and how many, the level that hanoi recommends, and the reason in
one sentence. Then ask one question: "Which care does this operation
take, plain or proven?" Stop, and wait.

Record the answer in the kit, beside the operation, with the level that
was recommended. A run that elected `plain` where hanoi recommended
`proven`, or the reverse, is what a later reader most wants to see.

> Run once by hand in the first run, at the level `proven`, on members
> whose checks were red. The level `plain` has not run.
