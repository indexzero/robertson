---
name: history
description: Read the house style of each repository from the edit history of the forge. Compare the first and the merged body of its last merged pull requests.
---

# hanoi history: read the history

`history` reads, for each repository of the set, the first and the
merged body of its last merged pull requests. What was struck between
the two is the house style of that repository. It is step 2 of a run.
For step 3, read [narrative.md](narrative.md).

The edit history of the forge is the record. hanoi keeps no list of
struck sentences. A run must read the history again, and must not take
the house style from the kit of an earlier run. A list goes stale with
the next merge, and the forge holds each revision as it was written.

## Fetch the revisions

For each repository of the set:

    gh api graphql -f owner=OWNER -f name=REPO -F n=20 -f query='
      query($owner: String!, $name: String!, $n: Int!) {
        repository(owner: $owner, name: $name) {
          pullRequests(last: $n, states: MERGED,
                       orderBy: {field: UPDATED_AT, direction: ASC}) {
            nodes { number title mergedAt body
              userContentEdits(first: 50) {
                totalCount nodes { editedAt diff } } } } } }' \
      > "$kit/history/REPO.merged.json"

It reads the forge and writes one file. `userContentEdits.nodes` holds
the revisions of one body, newest first, and `diff` is the whole body at
that revision. A body that was never edited has no node.

Parse the file with `jq`. A shell `echo` of this JSON can break it, as
[github.md of kabpr](../../kabpr/references/github.md#edit-history-and-merges)
says.

## List what was edited

    jq -r '.data.repository.pullRequests.nodes[]
      | select(.userContentEdits.totalCount > 1)
      | [.number, .userContentEdits.totalCount,
         (.userContentEdits.nodes[-1].diff | length),
         (.body | length), .title] | @tsv' "$kit/history/REPO.merged.json"

Expect: one line for each pull request whose body was edited, with its
number, its count of revisions, the size of the first body, the size of
the merged body, and its title. Write these lines as a table in
`$kit/history/README.md`.

If no line prints, the repository has no edit history to read. Say so to
the operator. The house style of this run then comes from the exemplars
of step 5 alone.

## Read the first body beside the merged one

Read at least three pull requests of each repository, and choose those
whose size changed most. With `N` as the number of one:

    t=$(mktemp -d)
    jq -r --argjson n N '.data.repository.pullRequests.nodes[]
      | select(.number == $n) | .userContentEdits.nodes[-1].diff' \
      "$kit/history/REPO.merged.json" > "$t/first.md"
    jq -r --argjson n N '.data.repository.pullRequests.nodes[]
      | select(.number == $n) | . as $p
      | [.userContentEdits.nodes[] | select(.editedAt <= $p.mergedAt)][0].diff
        // $p.body' "$kit/history/REPO.merged.json" > "$t/merged.md"
    git diff --no-index --word-diff "$t/first.md" "$t/merged.md"

The second command takes the newest revision that is not later than the
merge. An edit after the merge is in no commit.

Read each pair for three things:

- each kind of sentence that the first body holds and the merged body
  does not;
- each part that the merged body holds and the first does not;
- the form that the merged bodies share: the marks, the list, a fold
  around usage, the trailers.

These are the house style. Step 4 draws its recommendation from them,
and the brief of step 5 sends each writer to the same pairs.

## Limits

The forge records the account of an edit, and an agent often writes with
the account of the operator. The history cannot tell the two apart. An
edit that the operator approved is house style too. If a choice rests on
who made one edit, ask the operator.

## Check

    ls "$kit"/history/*.merged.json | wc -l

Expect: one file for each repository of the set, and a table in
`$kit/history/README.md`.
