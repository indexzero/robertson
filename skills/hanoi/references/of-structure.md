---
name: of-structure
description: Where the styles and the rules of prose come from, how to fetch them, and what to do when two rules govern one sentence. Read before the style is chosen and before a body is written.
---

# of-structure: the styles and the rules

hanoi holds no style and no rule of prose. Both live in the public
repository `indexzero/of-structure`. [../.vlurpfile](../.vlurpfile)
fetches them at one pinned commit into `references/of-structure/`. A
rule then changes in one place, and hanoi follows by a move of the pin.

## Fetch them

If `references/of-structure/rules/README.md` does not exist, run, from
the root of the repository that holds this skill:

    mkdir -p ./skills/hanoi/references/of-structure
    vlurp ./skills/hanoi/.vlurpfile
    vlurp verify ./skills/hanoi/references/of-structure

It writes only under `references/of-structure/`. Expect: `verify` reports
each file as `ok` and none as modified.

This skill holds no copy of a fetched rule. If `vlurp` is absent, or the
fetch fails, stop and tell the operator. Do not write a body from a
memory of the rules. Nobody can check a rule that is quoted from memory.

## What is there

| Path under `references/of-structure/` | What it holds |
|---|---|
| `rules/README.md` | The index: each rule, its type, and the targets that it governs |
| `rules/<rule>.md` | One rule: its triggers, its statement, an invented wrong and right, and its test |
| `style/README.md` | The eight styles, and the table of the style for each motivation |
| `style/<style>/pr.md` | The form of a pull request in one style, the rules that it applies, and its test |
| `style/terse/changelog.md` | The form of a changelog entry |

A style file links to each rule that it applies, by a relative path that
holds in the fetched copy. A link from a style file into `skills/` of
of-structure does not resolve there.

## How a writer uses them

1. Read `style/<style>/pr.md` of the style that the operator chose, from
   the first line to the last. Its form is the form of each body.
2. Read each rule that the style file links, the first time that rule
   decides a sentence.
3. Read [corrections.md](corrections.md). It holds each rule of the
   first run that of-structure does not hold yet.
4. Run the section "The test" of the style file on each body.

The targets of a pull request are `pr.title` and `pr.body`. Where the
repository squashes, `rules/squash-joins-the-targets.md` makes them the
commit subject and the commit body. The
[notes of kabpr on a squash](../../kabpr/references/github.md#what-github-does-to-a-squash-commit)
say what the forge then does to them.

## When two rules govern one sentence

The rules pull against each other, and that is intended. Two rules can
each be right about one sentence and ask for opposite things: one wants
the fact, and one wants it left to the diff.

Choose the rule that serves the reader of this pull request. Keep a note
of each such choice: the sentence, the two rules, and the one chosen.
When the operator asks, say which was chosen and why.

Do not settle a tension for good. Write no rule that ranks two rules,
in the kit or in this skill. The next pull request has another reader,
and the other rule can be the right one there.

## The pin

The `.vlurpfile` pins one commit. Rules that of-structure adds after
that commit are not in the fetched copy. The section "At home past the
pin" of [corrections.md](corrections.md) lists each one that hanoi
needs, with its statement, until the pin moves.
