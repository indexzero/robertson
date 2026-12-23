---
name: kit
description: The layout of the kit that each run writes, what each file holds, and the rules of a body file. Read before a file of the kit is written.
---

# kit: what a run leaves behind

A kit is the directory that one run of hanoi writes. The operator names
it in step 1. hanoi writes a kit at every run. One run exists, so there
is no training data, and each kit is one more run to learn from.

## Layout

| Path in the kit | What it holds | Written in |
|---|---|---|
| `README.md` | The set in one line, the style and who chose it, the order of the work, and each correction of this run in general words | Each step, from [../templates/README.md](../templates/README.md) |
| `set/set.json` | Each stack from bottom to top: each member with its title, head branch, base branch, pinned head, size, motivation and style | Step 1, then step 4 |
| `set/snapshots/REPO-N.json` | The member as the forge had it: title, body, head, base, files, commits and diff | Step 1 |
| `set/applied.json` | One record for each write to the forge | Step 6 |
| `history/REPO.merged.json` | Each revision of the bodies of the last merged pull requests | Step 2 |
| `history/README.md` | The table of what was read | Step 2 |
| `history/operator-edits/REPO-N.as-edited.md` | A body file as the operator edited it by hand, before the session touched it again | Steps 5 and 6 |
| `narrative/set.md` | The narrative of the set | Step 3 |
| `narrative/STACK.md` | The narrative of one stack | Step 3 |
| `brief.md` | The brief, as each subagent received it | Step 5 |
| `bodies/REPO/N.before.md` | The body as the forge had it. The raw body, and nothing else | Step 1 |
| `bodies/REPO/N.md` | The body proposed, then applied. The raw body, and nothing else | Step 5 |
| `bodies/REPO/N.roundK.md` | The body that round `K` of corrections wrote, copied before the next round wrote it again | Step 5 |

[../templates/](../templates/) holds `README.md`, `narrative.md`,
`brief.md`, `set.json` and `applied.json`. Copy one, then fill each
blank.

## The rules of a body file

- **A body file is the raw body, and nothing else.** It has no title, no
  heading, no comment of the writer and no fence around it. Its first
  line is the first line of the body, and its last line is the last
  trailer. `gh pr edit N --body-file` takes the file as it is, so each
  extra line lands on the forge.
- **The title is in `set/set.json`.** It stays as the forge has it,
  unless the operator asks for titles too.
- **A `.before.md` file never changes.** Step 6 compares the forge with
  it before a write. Nor does a `.roundK.md` file: the diff of the
  rounds side by side shows what each round got wrong.
- **Keep the edit of an operator before you touch the file.** Copy the
  file to `history/operator-edits/` first.
  [../commands/write.md](../commands/write.md#take-a-correction) gives
  the steps. The pair of that copy and the applied body is the most
  exact data that a run leaves.

## Where a kit can live

A kit holds the names, the numbers and the bodies of the set. If a
repository of the set is private, the kit is private. Do not put it in a
public repository, and do not copy a line of it into one, by
`rules/only-public-is-public.md` of of-structure. Only the operator
decides otherwise.

## What a kit does not hold

There is no list of struck sentences. The house style is read from the
forge at each run, by [../commands/history.md](../commands/history.md).
There is no score and no verdict on a body. The record of what the
operator changed is the verdict.
