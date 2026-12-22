---
name: kabpr
description: What hanoi uses of the skill kabpr, by link, and which parts of the kabpr helper do not fit a body of hanoi. Read before a member is pinned or a body is applied.
---

# kabpr: what hanoi uses of it

kabpr prepares the title and the body of one pull request as its squash
commit. It is the leaf of hanoi: a set of one, with no narrative and one
fixed form. hanoi links to kabpr and copies nothing of it. hanoi needs
kabpr at `../kabpr/` beside this skill, and changes no file of it.

## What fits

| Of kabpr | hanoi uses it for |
|---|---|
| `scripts/prepare.py inspect` | The pinned snapshot of each member, in step 1: title, body, head, base, files, commits, diff, settings and merge status |
| [references/github.md](../../kabpr/references/github.md), "Settings" and "What GitHub does to a squash commit" | The report of step 6 on what a squash does to each body |
| [references/github.md](../../kabpr/references/github.md), "Edit history and merges" | The query of step 2, and the limit that an account does not name its writer |
| [references/github.md](../../kabpr/references/github.md), "Stacks", and [commands/stack.md](../../kabpr/commands/stack.md) | [../commands/link.md](../commands/link.md) |
| [commands/seal.md](../../kabpr/commands/seal.md) | The backup refs and the exact leases that [../commands/cascade.md](../commands/cascade.md) follows |

Run `inspect` with the absolute path of the helper:

    python3 "$kabpr/scripts/prepare.py" inspect 'OWNER/REPO#N' --out FILE

It reads the forge and writes `FILE`. It needs Python 3.10 or later and
an authenticated `gh`. It refuses a closed or a merged pull request.

## What does not fit

Do not run `lint`, `propose`, `approve` or `apply` of the helper on a
body of hanoi. `propose` runs the lint of kabpr first, and that lint
holds the one form of kabpr: a title that opens with the path of a
changed file, one fenced block of 3 to 10 lines, a sentence with
`enables`, `allows` or `unblocks`, and a trailer spelled `Assisted-by:`.
A body in a style of of-structure fails it. `approve` and `apply` take
only a proposal, so neither can be reached.

hanoi therefore states its own checks, its write and its readback as
`gh` commands, in [../commands/apply.md](../commands/apply.md). It binds
an approval to the text that was shown by the sha256 of each body file,
as the helper binds one to a proposal.

`inspect` reports `merge_status` against the settings that kabpr
expects. Report a blocker of it to the operator as a fact about the
repository. It does not stop a body from being written.

## State

kabpr keeps its proposals and its ledger under `KABPR_STATE_DIR`. hanoi
writes nothing there. The record of a run of hanoi is its kit, by
[kit.md](kit.md).
