---
name: hanoi
description: >-
  Write the bodies of a set of stacked pull requests: one pull request, one
  stack, or several stacks across repositories. The operator defines the
  narrative of the set and chooses the style before anything is written.
  Each body is written against its line of the narrative, shown, corrected,
  applied and read back. Also use for an explicit snapshot, cascade, restack, cut,
  link or changelog request on a stack. Opening pull requests, reviewing
  code and merging are separate tasks.
metadata:
  version: "0.1.0"
---

# hanoi: write a set of stacked pull requests

`/hanoi [set]` writes the body of each pull request of a set on GitHub,
against a narrative that the operator defines first. For one pull request
in the fixed message form of kabpr, with no narrative, read
[../kabpr/SKILL.md](../kabpr/SKILL.md).

hanoi is named for the towers of Hanoi. Each member of a stack is based on
the head below it, so a commit placed on one branch moves every branch
above it.

## Terms

| Term | What it names |
|---|---|
| set | The pull requests of one run: one, one stack, or several stacks |
| stack | Pull requests of one repository, each based on the head below it |
| member | One pull request of the set |
| narrative | What the set is for, what no single member holds, and the part of each member in one line |
| kit | The directory that a run writes: the set, the narrative, each body before and after, and each write |
| pinned head | The head commit of a member, as `set/set.json` of the kit records it |
| operator | The person who runs the session, and the only one who approves |

## The narrative comes first

The operator must define the narrative before any body, exemplar or
brief is written. This holds for a set of one pull request too. The
narrative frames the work for the agent that writes. A writer with no
narrative does not know which facts belong to the set, and puts them
into each body.

A line of the narrative must never enter a title or a body. A pull
request stands alone, and its reader holds nothing of the set.

## The order of a run

Run each step in this order. Do not start a step before the check at the
end of the step before it has passed.

| Step | Read | Done when |
|---|---|---|
| 1. Fix the set | [commands/set.md](commands/set.md) | `set/set.json` pins each head, and the forge confirms each base |
| 2. Read the history | [commands/history.md](commands/history.md) | The first and the merged body of the last merged pull requests are read |
| 3. Define the narrative | [commands/narrative.md](commands/narrative.md) | The operator has accepted each of its three parts |
| 4. Choose the style | [commands/style.md](commands/style.md) | The operator has named a style for each member |
| 5. Write | [commands/write.md](commands/write.md) | The operator has corrected the exemplars, and each body passes the lint |
| 6. Apply | [commands/apply.md](commands/apply.md) | Each body is on the forge, read back and equal, and the kit is closed |

## Other operations of a set

Run one only when the operator names it. Each was run once by hand, and
an operator has not corrected it yet. Show the plan before any step that
moves a ref.

| Command | Read | Result |
|---|---|---|
| `snapshot` | [commands/snapshot.md](commands/snapshot.md) | Each head, each remote ref and a verified bundle, saved before anything moves |
| `cascade` | [commands/cascade.md](commands/cascade.md) | One commit placed on one branch, every branch above replayed, and one push command handed over |
| `restack` | [commands/restack.md](commands/restack.md) | The open members replayed onto the trunk after the members below them merged, by the tool of the forge or by hand |
| `cut` | [commands/cut.md](commands/cut.md) | A train: the members that land with one release, each tested on released dependencies |
| `link` | [commands/link.md](commands/link.md) | The members linked as a stack on the forge |
| `changelog` | [commands/changelog.md](commands/changelog.md) | A plan for the changelog entry of a set that ends in a release. It has not run |

`cascade` and `restack` move branches. Before either, the operator
elects its care, `plain` or `proven`, and hanoi recommends one and says
why: read [references/care.md](references/care.md).

## What hanoi reads from elsewhere

- **kabpr.** hanoi needs the skill kabpr beside it, at `../kabpr/`. It
  uses the helper of kabpr to pin a member, and the notes of kabpr on
  GitHub. [references/kabpr.md](references/kabpr.md) says which parts
  fit and which do not.
- **of-structure.** hanoi holds no style and no rule of prose. Both come
  from `indexzero/of-structure`, fetched by [.vlurpfile](.vlurpfile).
  Read [references/of-structure.md](references/of-structure.md) before
  step 4.
- **Corrections.** [references/corrections.md](references/corrections.md)
  holds each rule that a correction of an operator added in the first
  run and that has no home in of-structure yet.
- **The kit.** [references/kit.md](references/kit.md) gives its layout.
  [templates/](templates/) holds the files that a run copies into it.

## Limits

- There is no training data. One run exists. hanoi has no eval suite,
  no fixture and no score. It learns from the edit history of the forge,
  read again at each run, and from the kit that each run leaves.
  [TODO.md](TODO.md) says what a data set needs.
- There is no default style. The operator chooses one at each run.
- There is no merge and no squash here. Read
  [../kabpr/commands/squash.md](../kabpr/commands/squash.md) for one.
- A subagent can write a body file. It must never write to the forge and
  must never push. Only the session that the operator watches does.
