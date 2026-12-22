---
name: changelog
description: A plan for the changelog entry of a set that ends in a release, drawn from the narrative. The plan has not run. Use only when the operator names changelog.
---

# hanoi changelog: from the narrative to an entry

`changelog` drafts the changelog entry of a set that ends in a release,
from the narrative of that set. Use it only when the operator names it.

> This is a plan. Nothing of it ran in the first run, and an operator
> has not corrected it. Tell the operator so before the first step.

The narrative of a set that ends in a release is most of its changelog
entry. The story says what the release is for, and the parts say what
changed. The narrative still enters no title and no body: an entry is
another artifact, for another reader.

## The reader changes

A body is for a reader who holds the diff. An entry is for a user who is
about to upgrade, and who holds the last release and her own code. Read
`rules/changelog-for-the-operator.md` and `style/terse/changelog.md` of
of-structure before the first line.
[../references/of-structure.md](../references/of-structure.md) says
where they are. `terse` is the one style with a changelog form. Ask the
operator whether the entry takes it.

## The plan

1. **Take the story as the lead of the entry.** Rewrite it for the user:
   what the release lets her do, and no word on how the set landed.
2. **Sort each line of "What no single pull request holds".** A line
   that the user meets on upgrading, such as stored data that the new
   release does not read, becomes an entry with the act that it asks of
   her. A line that is true only while the set lands stays in the
   narrative: the order of the merges, where a pin moved, a member that
   passes on no release.
3. **Fold the parts into entries by the net change.** Compare the
   release with the last one, and not each member with the member below
   it. Members that ask one act of the user are one entry. A state that
   a later member of the set replaced reached no user, and gets no
   entry.
4. **Drop the members that no user sees.** The motivation in
   `$kit/set/set.json` decides: a refactor, a test and tooling owe no
   entry, by "Which changes owe an entry" of
   `rules/changelog-for-the-operator.md`.
5. **Put each break first,** with what the user must do.
6. **Show the entry to the operator,** beside the narrative. Write it
   into the changelog only after a yes. The entry lands in the pull
   request that carries the release commit, or where the instructions of
   the repository say.

## Check

- Each entry names a change that a user of the last release can see: an
  export, an option, a default, a format, an error.
- No entry names a pull request, a member or a stack.
- Each break says what the user must do.
- "The test" of `style/terse/changelog.md` passes.

## Limits

There is no data for this command. If the plan is wrong for a set, say
what was done in its place under "Corrections of this run" of the kit.
