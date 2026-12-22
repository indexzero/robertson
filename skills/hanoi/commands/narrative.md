---
name: narrative
description: Have the operator define the narrative of the set, and of each stack, before anything is written. Three parts: the story, what no single member holds, and the part of each member in one line.
---

# hanoi narrative: define the narrative

`narrative` records the narrative of the set, as the operator defines
it. It is step 3 of a run, and nothing is written before it is done. For
step 4, read [style.md](style.md).

## The three parts

| Part | What it holds |
|---|---|
| The story | What the set is for, in a few sentences: where the code was, and where the set leaves it |
| What no single member holds | Each fact that is true of the set and of no one member: the order of the merges, where a pin moves, which commits pass on which release |
| The part of each member | One line for each member: what it does in the story |

A set of one pull request has the same three parts. Its second part
holds what stays out of the body: the state of the work in flight.

## Ask the operator

Ask: "What is this set for, what does no single pull request of it
hold, and what is the part of each?" Wait for the answer.

The operator can state the narrative, or can ask for a draft. If the
operator asks for a draft, write it from the pinned snapshots of step 1:
each `title`, each `diff`, and each `.before.md`. Mark it as a draft and
show it whole. A draft is the narrative only after the operator has
accepted or corrected each of its three parts. A narrative that the
agent wrote and nobody read is a guess, and each body is then written
against that guess.

Do not write a body, an exemplar or a brief while a part is open.

## Write it into the kit

Copy [../templates/narrative.md](../templates/narrative.md) once for the
set, as `$kit/narrative/set.md`, and once for each stack, as
`$kit/narrative/STACK.md`. Write the set first, then each stack. A set
of one stack takes `set.md` alone, with the table of its members.

`STACK` is the name of the repository when the repository has one stack
in the set. If it has two, the operator names each.

## What the narrative is for

The narrative frames the work for the agent that writes the bodies. A
reader of one pull request never sees it. That reader has the title, the
body and the diff, and nothing of the set.

- **No line of the narrative enters a title or a body.** A body that
  quotes the story tells its reader about pull requests that the reader
  does not hold.
- **The line of a member is a slot to write against, and never a
  title.** By default each title stays as the forge has it. If the
  operator asks for titles too, write each by the title form of the
  chosen style, and show it with its body.
- **What only the set holds stays in the set.** Which commits passed on
  which release, where a pin moved and how the stacks order all matter
  while the set lands, and to no reader after.
- **A member says what it stands on in the code, and not in the stack.**
  "Based on `AbstractCacheStore`" places a change for its reader.
  "Stacked on #212" places it for nobody once the stack has merged.
- **One fact of the set can reach a body only by a form that the
  narrative names.** If a member fails its checks for a reason outside
  it, the second part names that member, and its body takes the `n.b.`
  line of [../references/corrections.md](../references/corrections.md).
  Nothing else of the second part goes into a body.

## Check

With `STACK` as the name of a stack, and `set` for a set of one stack:

    for n in $(jq -r '.stacks[] | select(.name == "STACK")
        | .members[].number' "$kit/set/set.json"); do
      grep -c "^| $n |" "$kit/narrative/STACK.md"
    done
    grep -n '{{' "$kit"/narrative/*.md

Expect: `1` for each member from the loop, and no output from the last
command, which finds a blank that is not filled. Then write in `$kit/README.md`, under "The
order of the work", that the operator accepted the narrative, with the
time in UTC from `date -u +%Y-%m-%dT%H:%MZ`.
