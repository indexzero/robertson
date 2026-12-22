---
status: "written from the kit of one run by hand; no run of the skill yet"
branch: "skill/hanoi"
---

# Remaining work

- Run the skill once from step 1 to step 6, on a set of one pull
  request and on a set of one stack. The commands that only read, the
  lint, `snapshot` and `cascade` were rehearsed on public and on scratch
  repositories. The write of step 6, `cut` and `link` were not run, and
  no session has followed the six steps as written.
- Have an operator correct `snapshot`, `cascade`, `cut` and `link`. Each
  ran once by hand. `changelog` is a plan, and never ran.
- Fetch the pinned files once, and commit the lineage that `vlurp`
  writes, as kabpr does. Check that the fetch gives
  `references/of-structure/rules/` and `references/of-structure/style/`.
- Move the pin of [.vlurpfile](.vlurpfile) when of-structure lands
  `name-by-identifier`, `important-identifier-refs`,
  `omit-plan-numbering`, "The lede" and "The verb says the kind". Then
  delete the section "At home past the pin" of
  [references/corrections.md](references/corrections.md).
- Give each rule under "Waiting for a home in of-structure" its home in
  of-structure, then delete it here.

## What a data set needs

There is no training data. One run exists, and its kit is the form of
every later kit. A data set is a number of kits, and each must hold:

- the diff of each member at its pinned head, which
  `set/snapshots/` keeps, so that a body can be judged against what it
  describes;
- each body before and after, and each file as the operator edited it
  by hand, which is the one signal of what was wrong;
- the style that the operator chose, with each style that was shown, so
  that a recommendation can be compared with a choice;
- each correction as a rule in general words, so that two kits can be
  joined on one rule;
- the result of each write.

Still open: how many kits make a set that a change to this skill can be
tested on, how to compare two bodies of one member with no score, and
how a kit becomes an example that a public skill can hold when a
repository of its set is not public. Until then, write no eval, no
fixture and no score.

## The tool of the forge

- Run `gh stack merge` and then `gh stack sync` on a stack whose bottom
  is squashed, with a snapshot before and one `git range-diff` after.
  If the tool replays the open members right, make it the first line of
  `commands/restack.md` and of the care `plain`, and cut the commands
  "By hand" down to the fallback.
- Say what a merge queue on the trunk changes for a stack: the stack
  enters the queue as one unit, and the queue restacks nothing above it.

## What hanoi takes over from kabpr later

- The helper: snapshots, proposals bound to a hash, approval, the write
  and the readback, with a lint for each style in place of the one form.
- The notes on what GitHub does to a squash, on stacks and on the edit
  history.
- `seal` and `squash`, as operations on each member of a set.
- The ledger, joined with `set/applied.json` of a kit.
