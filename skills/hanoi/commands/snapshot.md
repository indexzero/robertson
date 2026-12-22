---
name: snapshot
description: Before anything moves, save each head of the set, each remote ref, and a verified git bundle of each repository. Run only when the operator names snapshot, or before a cascade.
---

# hanoi snapshot: save the set before anything moves

`snapshot` saves each head of the set, each ref of each remote, and one
verified `git bundle` of each repository. Run it before a
[cascade](cascade.md), or when the operator names it. It reads the forge
and writes only under the directory of the snapshot.

> Run once by hand in the first run. An operator has not corrected this
> procedure yet. Show the operator each command before it runs.

In the commands, `snap` holds the absolute path of a new, empty
directory that the operator names, `URL` is the remote of one
repository, and `REPO` is its name.

## Save each head of the set

    jq -r '.stacks[] | .repo as $r | .members[]
      | "\($r) \(.number) \(.head) \(.sha)"' "$kit/set/set.json" \
      > "$snap/heads.txt"

Expect: one line for each member, with its repository, its number, its
branch and its pinned head. If there is no kit yet, run
[set.md](set.md) first. A snapshot of heads that the forge did not
confirm records a guess.

## Save each remote ref

For each repository of the set:

    git ls-remote URL > "$snap/REPO.remote-refs.txt"

It reads the remote and changes nothing. Expect: one line for each ref,
and each pinned head of that repository in the first column:

    for s in $(grep '^OWNER/REPO ' "$snap/heads.txt" | cut -d' ' -f4); do
      grep -q "^$s" "$snap/REPO.remote-refs.txt" || echo "missing $s"
    done

Expect: no output. A head that is missing moved after the set was
fixed. Stop, and fix the set again.

## Bundle each repository, and verify the bundle

    git clone --mirror URL "$snap/REPO.git"
    git -C "$snap/REPO.git" bundle create "$snap/REPO.bundle" --all
    git -C "$snap/REPO.git" bundle verify "$snap/REPO.bundle"

The mirror holds each ref of the remote, and the bundle holds each
object that those refs reach. `bundle verify` must run inside a
repository. Expect: `REPO.bundle is okay`, and `The bundle records a
complete history.`

Check that the bundle holds each pinned head:

    for s in $(grep '^OWNER/REPO ' "$snap/heads.txt" | cut -d' ' -f4); do
      git bundle list-heads "$snap/REPO.bundle" | grep -q "^$s " \
        || echo "missing $s"
    done

Expect: no output.

## What a snapshot is for

A bundle restores a branch that a push replaced. To read one head again:

    git clone "$snap/REPO.bundle" RESTORE
    git -C RESTORE rev-parse origin/BRANCH

Expect: the pinned head of that branch. hanoi does not push from a
snapshot. A restore of a branch on the forge is a push with a lease, and
the operator runs it.

## Limits

A mirror clone holds what the forge has. It does not hold a branch or a
commit that exists only in a checkout of the operator. If such work
matters, tell the operator before a cascade.
