---
name: style
description: Have the operator choose the style of the set, at every run. Name the motivation of each member, show the styles that fit with a recommendation and its reason, then wait.
---

# hanoi style: the operator chooses the style

`style` shows the operator the styles of of-structure that fit the set,
and waits for the choice. It is step 4 of a run. hanoi never chooses a
style, and the choice of an earlier run is no choice for this one. For
step 5, read [write.md](write.md).

Read [../references/of-structure.md](../references/of-structure.md)
first. It says where the styles and the rules are, and what to do when
they are absent.

## Name the motivation of each member

For each member, read its diff at its pinned head, and name its one
motivation, by `rules/one-motivation-per-change.md`. The motivations are
the rules of type motivation in `rules/README.md`: break, feature, fix,
follow-upstream, foundation, harden, measure, refactor, remove, revert,
shift and tooling. A member that only edits a design document writes a
decision down. of-structure has no motivation for that yet, so record it
as `document`.

Write each motivation into `$kit/set/set.json`, as `motivation` of the
member. If a diff holds two motivations, record the first, and tell the
operator the second as a signal. Do not ask the operator to split the
pull request.

Expect: no `null` from
`jq '.stacks[].members[].motivation' "$kit/set/set.json"`.

## Find the styles that fit

A style fits the set for one of three reasons. Collect each style that
has one.

1. **The motivation.** The table "The style for each motivation" of
   `style/README.md` names one style for each motivation. Take the row
   of each member.
2. **The reader.** `terse` is the style of of-structure for a human
   reader, and `agents` is its style for a body that only a model reads.
3. **The history.** The merged bodies of step 2 have a form: a path on
   the title or none, labels or sentences, a fold around usage or none.
   Read the form of each `style/<style>/pr.md`, and take each style
   whose form the merged bodies already have.

## Show the styles, and wait

Show the operator all of this, in one message:

- each style that fits, with the members that it fits and the reason
  from the list above;
- the recommendation of hanoi: one style for the set, or one style for
  each kind of member;
- the reason for the recommendation, in two or three sentences, from the
  motivations of the members and from the history of the repository;
- what the recommendation costs: each part of the house style of step 2
  that the recommended style writes in another way.

Then ask one question: "Which style does this set take?" Stop, and wait
for the answer. Write no body, no exemplar and no brief before the
operator names a style. The operator knows who reads these pull
requests, and the diff and the history do not say.

If the members differ in kind, say so, and ask: "One style for the whole
set, or one for each kind?" Name the kinds and the members of each. A
set can take more than one style, such as one for the code and one for
the design documents.

If the operator answers "you choose", name the style in one line and the
members that it covers, and only then go on. The choice is then on the
record before anything is written.

## Record the choice

Write the style of each member into `$kit/set/set.json`, as `style`.
Write the answer of the operator into `$kit/README.md`, under "The
style", with each style that was shown and the recommendation.

Expect: no `null` from
`jq '.stacks[].members[].style' "$kit/set/set.json"`, and each value is
the name of a directory of `style/`.
