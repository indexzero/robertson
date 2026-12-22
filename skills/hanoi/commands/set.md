---
name: set
description: Fix the set before anything is written. Name the kit, list each stack from bottom to top, ask the forge that each base is the head below it, and pin each head and each body.
---

# hanoi set: fix the set

`set` names the kit, lists each stack of the set from bottom to top, and
pins the head and the body of each member. It is step 1 of a run, and it
writes nothing to the forge. For step 2, read [history.md](history.md).

In each command of hanoi, `kit` holds the absolute path of the kit, and
`hanoi` and `kabpr` hold the absolute paths of this skill and of the
skill kabpr beside it. `OWNER/REPO` is the repository of a stack, `REPO`
its name alone, and `N` the number of a member.

## Name the kit

Ask the operator: "Which directory takes the kit of this run?" Wait for
the path. There is no default directory. The kit holds each name and
each body of the set, so the operator must choose where they are kept.

If the directory is inside a git repository, ask the forge for the
visibility of that repository:

    cd "$kit" && gh repo view --json visibility -q .visibility

If it prints `PUBLIC`, and a repository of the set is not public, stop
and tell the operator. A kit in a public repository publishes every name
in it, by `rules/only-public-is-public.md` of of-structure.

Make the kit:

    mkdir -p "$kit/set/snapshots" "$kit/narrative" "$kit/bodies" \
      "$kit/history/operator-edits"
    cp "$hanoi/templates/README.md" "$kit/README.md"

Expect: `ls "$kit"` prints `README.md bodies history narrative set`.
[../references/kit.md](../references/kit.md) says what each holds.

## List each stack

Ask the operator for the members of each stack, or for the top member of
each stack. Do not search the repository for a set. The operator decides
which pull requests are in it.

If the operator gave only the top member, walk down. Read the base of a
member, then find the open pull request whose head is that base:

    gh pr view N -R OWNER/REPO --json baseRefName -q .baseRefName
    gh pr list -R OWNER/REPO --state open --head BASE --json number,headRefName

Stop at the trunk, which is the default branch unless the operator names
another:

    gh repo view OWNER/REPO --json defaultBranchRef -q .defaultBranchRef.name

Show the operator each stack as one line, bottom to top, and wait for a
correction before the next section.

## Ask the forge that each base is the head below it

For each member, from the bottom of its stack to the top:

    gh pr view N -R OWNER/REPO \
      --json number,title,state,isDraft,baseRefName,headRefName,headRefOid

Each of these must hold. A narrative written for an order that the forge
does not have describes a set that cannot land.

1. `state` is `OPEN` for each member. A closed or merged member leaves
   the set, and the operator is told.
2. `baseRefName` of the bottom member is the trunk.
3. `baseRefName` of each other member is `headRefName` of the member
   below it.
4. The head below is an ancestor of the head above. With `BELOW` and
   `ABOVE` as the two `headRefOid` values:

       gh api repos/OWNER/REPO/compare/BELOW...ABOVE -q '{status, behind_by}'

   Expect: `{"behind_by":0,"status":"ahead"}`.
5. No open pull request outside the set is based on a branch of the set:

       gh pr list -R OWNER/REPO --state open --base HEAD_BRANCH \
         --json number,headRefName

   Expect: only the member above. Report any other to the operator, and
   do not add it to the set.

If a check fails, stop and report the member and the check. Do not
restack, rebase or change a base here. [cascade.md](cascade.md) moves
branches, and only when the operator names it.

## Pin each member

For each member, save a snapshot with the helper of kabpr. `inspect`
reads the forge and writes one file. It changes nothing on the forge.

    python3 "$kabpr/scripts/prepare.py" inspect 'OWNER/REPO#N' \
      --out "$kit/set/snapshots/REPO-N.json"

Expect: JSON on stdout whose `target` is the URL of the member. Ignore
its `preparation` field, which is the state of kabpr.
[../references/kabpr.md](../references/kabpr.md) says why only `inspect`
is used.

Save the body as the forge has it. This file is the record of what was
read, and step 6 compares the forge with it before each write.

    mkdir -p "$kit/bodies/REPO"
    jq -r .body "$kit/set/snapshots/REPO-N.json" > "$kit/bodies/REPO/N.before.md"

Write `$kit/set/set.json` in the shape of
[../templates/set.json](../templates/set.json). Each member is this
object, in the order of the stack from bottom to top:

    jq '{number, title, head: .head_ref, base: .base_ref, sha: .head,
         additions: ([.files[].additions] | add),
         deletions: ([.files[].deletions] | add),
         files: (.files | length), commits: (.commits | length),
         bodyChars: (.body | length), motivation: null, style: null}' \
      "$kit/set/snapshots/REPO-N.json"

If two repositories of the set have the same name, use `OWNER-REPO` for
`REPO` in each path of the kit.

## Make each pinned head readable

A writer reads each diff at the pinned heads. If the operator names a
checkout of the repository, fetch in it. A fetch moves only the
remote-tracking refs of that checkout, and no file and no branch.

    git -C CHECKOUT fetch origin
    git -C CHECKOUT cat-file -e SHA^{commit}

Expect: exit 0 from `cat-file` for each pinned head. Check out nothing
in that checkout, and change no file there. If there is no checkout, the
diff of each member is in its snapshot: `jq -r .diff` on the file.

## Check

    jq -r '.stacks[].members[] | "\(.number) \(.sha)"' "$kit/set/set.json"
    ls "$kit"/bodies/*/*.before.md | wc -l

Expect: one line for each member with a sha of 40 characters, and a
count of files equal to the count of members.
