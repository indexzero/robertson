---
name: cut
description: Cut a train from a stack. A train is the members that land with one release. Test each on released dependencies, mark a member that passes on no release, and fix none. Run only when the operator names cut.
---

# hanoi cut: a train that ends in a release

A train is a cut of a stack that ends in a release: the members from the
bottom of the stack up to the one that carries the release commit. `cut`
tests each member of a train on released dependencies, and marks each
member that passes on none. Run it only when the operator names it. It
changes no branch and no pull request.

> Run once by hand in the first run. An operator has not corrected this
> procedure yet. Show the operator the plan before the first command.

## Name the train

Ask the operator which member is the top of the train. The train is that
member and each member below it. The members above it stay in the stack,
and wait for a later release.

The release commit sits on the top member of the train, as a commit of
its own. Write the train into the narrative of the stack: its members,
the release that it ends in, and that the stack goes on above it.

## Test each member on released dependencies

A train must pass on released dependencies. A user installs a release,
and never a branch, a local build or a pin to a commit.

Work in a clone, and never in a checkout of the operator: a test run
writes files, and a detached head moves the checkout. With `work` as the
path of a new clone, for each member, from bottom to top, and `SHA` as
its pinned head:

    git -C "$work" switch --detach SHA
    git -C "$work" show SHA:MANIFEST

`MANIFEST` is the file that lists the dependencies. Each dependency must
resolve to a released version from the package index. A pin to a commit,
to a branch, to a path or to a local build is no release.

Then install and test with the commands that the instructions of the
repository give, such as its README or its `CLAUDE.md`. hanoi names no
package manager.

Expect: the test command exits 0 for the top member of the train. Record
for each member the released version of each dependency that it passed
on, or `none`.

## A member that passes on no release

A member can be written for a state of a dependency that was never
released: a call that the dependency had on a branch, and gave another
name before its release. That member fails on the last release, which
lacks the call, and on the next release, which renamed it.

Mark it. Do not fix it.

- In the narrative, under "What no single pull request holds", name the
  member, the commit of the dependency that it was written for, and the
  member from which the train passes again.
- In its body, write the `n.b.` line of
  [../references/corrections.md](../references/corrections.md), last
  before the trailers.
- Tell the operator that a bisect over the train must skip that member.

A fix rewrites the member, and each member above it, for a state that
the trunk only passes through. A later member of the train moves the
code to the release. The mark tells a reader who bisects to the failing commit
that the fault is outside it.

The top member of the train must pass. If it fails on released
dependencies, the train is not cut. Stop and tell the operator.

## Check

Expect: one line for each member of the train in the narrative, with the
release that it passes on or `none`, and an `n.b.` line in the body of
each member marked `none`:

    grep -c '^> n\.b\. ' "$kit/bodies/REPO/N.md"

prints `1` for each such member.

## Limits

There is no check that hanoi runs for "released". Read the manifest and
ask the package index. A version that the index does not list is not
released.
