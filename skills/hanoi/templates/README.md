# {{the set, in one line: how many pull requests, in how many stacks}}

The kit of one run of hanoi: the set, the narrative, each body before
and after, each file as the operator edited it, and each write. A later
run and a later version of the skill read it as one run of data.

## What is here

| Path | What it holds |
|---|---|
| `set/set.json` | The set: each stack in the order of its bases, with each pinned head |
| `set/snapshots/` | Each member as the forge had it, with its diff |
| `set/applied.json` | The record of each write |
| `narrative/` | The narrative of the set, and of each stack |
| `history/` | The revisions of the merged bodies that the house style was read from |
| `history/operator-edits/` | Each body file as the operator edited it by hand |
| `brief.md` | The brief that each subagent received |
| `bodies/<repo>/<n>.before.md` | The body as the forge had it |
| `bodies/<repo>/<n>.md` | The body that was applied |

## The style

- Styles shown: {{each style that fits, and why}}
- Recommended: {{the style, and the reason in one sentence}}
- Chosen by the operator: {{the style of each kind of member}}

## The order of the work

| Step | Done at (UTC) | Note |
|---|---|---|
| The set is fixed | {{time}} | {{how many members, and each check that failed}} |
| The history is read | {{time}} | {{how many pull requests of each repository}} |
| The narrative is accepted | {{time}} | {{stated by the operator, or a draft that the operator corrected}} |
| The style is chosen | {{time}} | |
| The exemplars are done | {{time}} | {{each exemplar, and its shape}} |
| The rest is written | {{time}} | {{how many bodies, and how many changed after they came back}} |
| The bodies are applied | {{time}} | {{how many applied, how many skipped}} |

## Corrections of this run

Each is a correction that the operator made to a body of this set,
written as a rule for the next body. General words: no member, and no
sentence of a body.

- **{{The rule, in one sentence}}.** {{Its reason. The rule of
  of-structure that holds it, or "no home yet".}}

## What the operator edited by hand

{{Each file of `history/operator-edits/`, and in one line what the edit
changed: the lede, a list line, a note. "None" if there is none.}}
