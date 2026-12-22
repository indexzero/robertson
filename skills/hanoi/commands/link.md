---
name: link
description: Link the members of a stack on the forge with gh stack, by pull request number, so that nothing is pushed. Run only when the operator names link.
---

# hanoi link: link a stack on the forge

`link` links the members of one stack as a stack on the forge, with the
`gh stack` extension. Run it only when the operator names it. Read the
section "Stacks" of
[github.md of kabpr](../../kabpr/references/github.md#stacks) and
[stack.md of kabpr](../../kabpr/commands/stack.md) first. They hold the
rules of a link: the edges, the hidden children, and the limit of one
repository.

> Run once by hand in the first run. An operator has not corrected this
> procedure yet. Show the operator each command before it runs.

## Check the set first

Run the five checks of
[set.md](set.md#ask-the-forge-that-each-base-is-the-head-below-it) on
the stack again. A link of members whose bases do not form a chain fails
or links the wrong order.

## Link by number

Give `gh stack link` the number of each member, from bottom to top:

    gh stack link 141 142 143

Run it in a checkout of that repository. It links the pull requests on
the forge, and pushes nothing.

Do not give it a branch name. `gh stack link` pushes each branch
argument to the remote before it links, and a local branch that is
behind the forge then moves the head of a pull request. A number is
looked up as a pull request first, so a number is safe.

Expect: the number of the stack on stdout. Then:

    gh pr view 141 -R OWNER/REPO --json headRefOid -q .headRefOid

prints the pinned head of that member, for each member. A head that
moved means that a branch was pushed.

## Adopt local branches, only if the operator asks

    gh stack init BRANCH_1 BRANCH_2 BRANCH_3

`gh stack init` adopts existing local branches into a local stack, from
bottom to top, and checks out the top branch. It changes the branch that
the checkout is on. Run it only in a checkout that the operator names,
and say first that the checkout will move to the top branch. A link on
the forge does not need it.

## Limits

There is no link across repositories. A set of three stacks is three
links. If `gh stack` is absent, say so. Do not install the extension,
and do not edit a base by hand in its place.
