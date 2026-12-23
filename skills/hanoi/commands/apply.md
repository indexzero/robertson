---
name: apply
description: Show each body to the operator, take each correction, then write each approved body to the forge after three checks, read it back, and close the kit.
---

# hanoi apply: show, correct, apply, read back

`apply` writes each approved body to its pull request with
`gh pr edit --body-file`. It is step 6 of a run, and the only step that
writes to the forge. It changes the body of a pull request, and nothing
else of it. Only the session that the operator watches runs it.

Nothing goes to the forge before the operator has read it.

## Show each body

For each stack, from bottom to top, show each body whole, in a fence of
four backticks. Above it, give the number and the title of the member,
and its size before and after:

    wc -c "$kit/bodies/REPO/N.before.md" "$kit/bodies/REPO/N.md"

With each body, show each claim that its writer was unable to check, as
[write.md](write.md#read-what-came-back) kept it. The operator decides
whether the claim goes in.

Then print the sha256 of each body file that was shown:

    shasum -a 256 "$kit"/bodies/REPO/*.md | grep -v -E '\.(before|round[0-9]+)\.md$'

Keep this list. An approval covers the text that was shown, and the
sha256 ties the file that is written to that text.

## Correct

Take each correction by the four steps of
[write.md](write.md#take-a-correction). Run
[the lint](write.md#lint-each-body) on each body that changed, show it
again, and print its sha256 again.

## Ask

Ask one question for each stack: "Apply these N bodies to OWNER/REPO?"
Wait for a yes. An approval of one stack does not cover another stack. A
body that changed after it was shown needs a new approval.

If the operator asked for titles too, show each title with its body, and
include the titles in the question.

## Before each write

For each approved member, from bottom to top, run three checks. Each
must pass, or that member is skipped and reported.

1. The file is the file that was shown:

       shasum -a 256 "$kit/bodies/REPO/N.md"

   Expect: the sha256 of the list above.
2. The pull request is open, and its head is the pinned head:

       gh pr view N -R OWNER/REPO --json state,headRefOid \
         -q '"\(.state) \(.headRefOid)"'

   Expect: `OPEN`, then `sha` of the member in `$kit/set/set.json`. A
   head that moved holds a diff that the body was not written from.
3. The body on the forge is still the body that was read:

       [ "$(gh pr view N -R OWNER/REPO --json body -q .body)" = \
         "$(cat "$kit/bodies/REPO/N.before.md")" ] && echo equal || echo differs

   Expect: `equal`. If it prints `differs`, someone edited the body
   after step 1. Do not overwrite that edit. Show it to the operator.

The forge has no write that is conditional on a head or on an old body.
These checks find a change before the write. They are not a lock, as
[github.md of kabpr](../../kabpr/references/github.md#api-boundaries)
says.

## Write, and read back

    gh pr edit N -R OWNER/REPO --body-file "$kit/bodies/REPO/N.md"
    [ "$(gh pr view N -R OWNER/REPO --json body -q .body)" = \
      "$(cat "$kit/bodies/REPO/N.md")" ] && echo equal || echo differs

Expect: the URL of the pull request from the first command, and `equal`
from the second. If the second prints `differs`, stop. Do not write
again, and do not restore the old body. Show both texts to the operator.

For a title that the operator approved:

    gh pr edit N -R OWNER/REPO --title 'TITLE'

After each member, add one record to `$kit/set/applied.json`, in the
shape of [../templates/applied.json](../templates/applied.json): the
repository, the number, the title, the result, the sha256 of the body
file, and the time in UTC from `date -u +%Y-%m-%dT%H:%MZ`. A member that
was skipped gets a record too, with the check that failed as its result.

## Report what a squash does

Where the repository squashes, the body becomes the commit body. For
each repository, read its settings:

    gh api repos/OWNER/REPO \
      -q '{squash_merge_commit_title, squash_merge_commit_message}'

Expect: `PR_TITLE` and `PR_BODY`. Report any other value to the
operator, and change no setting.
[github.md of kabpr](../../kabpr/references/github.md#what-github-does-to-a-squash-commit)
lists what the forge then does to a body: a suffix on the subject, a
line past 72 columns that it can rewrap, and a paragraph of co-author
trailers that it appends below the trailers of the body. Report each
that applies to a member. `apply` corrects none of them.

## Close the kit

Fill what is left of `$kit/README.md`: each step of "The order of the
work" with its time, and each correction of this run in general words.

    jq -r '.[] | "\(.repo)#\(.number) \(.result)"' "$kit/set/applied.json"
    grep -n '{{' "$kit/README.md"

Expect: one line for each member from the first command, and no output
from the second, which finds a blank that is not filled.

Tell the operator: each member that was applied, each member that was
skipped and why, each blocker that the snapshots report, and the path of
the kit. A body that is applied is not a pull request that is ready to
merge.
