# Brief: write the body of each pull request of one stack

You write `bodies/<repo>/<n>.md` for each pull request that this brief
names for your repository. The file is the raw body and nothing else: no
title, no heading, no comment of yours, no fence around it. It goes to
`gh pr edit <n> --body-file` as it is. Its first line is the first line
of the body, and its last line is the last trailer. The title of each is
in `set/set.json`, and does not change. You write nothing else, anywhere.

Kit: {{kit}}

Your repository is named in the message that gave you this brief.

## Read first, in this order

1. `README.md` of the kit: the style, and each correction of this run.
2. The style, from its first line to its last: {{style files}}. Read
   each rule that it links, the first time that rule decides a sentence.
3. `{{hanoi}}/references/corrections.md`: each rule of an earlier run
   that the style does not hold yet.
4. `narrative/set.md` of the kit, then the narrative of your stack. It
   frames the work for you. A reader of a pull request never sees it,
   and no line of it enters a body.
5. The exemplars, each beside its `.before.md`, and beside each
   `.roundK.md` that a round of corrections left:

   {{exemplars}}

   Match their voice and their weight. The operator corrected them, so
   they are the standard. Where an exemplar and a rule differ, follow
   the exemplar and name the difference in your report.
6. `history/<repo>.merged.json` of the kit: the first and the merged
   body of two or three pull requests of your repository. What was
   struck between the two is the house style.

## The pull requests

{{members}}

Write them from the bottom of the stack to the top.

## For each pull request

1. Read `bodies/<repo>/<n>.before.md` first. It is the first source:
   its author knew what the diff does not show. Keep each fact, sample
   and word of it that is right, and its wrap. It also holds the state
   of the work in flight, which goes.
2. Read its own diff, at the pinned heads of `set/set.json`. `<sha>` is
   the head of the pull request, and `<below>` is the head of the one
   below it. For the bottom one, `<trunk>` is its base branch.

       git -C <checkout> diff <below>..<sha>
       git -C <checkout> diff origin/<trunk>...<sha>

   Read the hunks of the README, of the docs and of the changelog
   first: they say what a caller sees. The checkouts, read only:

   {{checkouts}}

   Check out nothing, and change no file there. Where the line says
   "the snapshot", read the diff with
   `jq -r .diff set/snapshots/<repo>-<n>.json`.

   The diff checks each fact of the `.before.md`, and shows what it
   lacks. Do not write the body from the diff alone.
3. Name its one motivation, by `rules/one-motivation-per-change.md`.
   `set/set.json` holds the one that the session named. If the diff has
   a second, write the first and name the second in your report.
4. Write the body in the form of the style, as the exemplars have it.
   The title is not yours to write. Read it in `set/set.json`, so that
   the first sentence of the body completes it.

   Before you settle on a form, ask whether a sample, a command with
   its output, a record shown as data, a log line, a table or a small
   diagram says the change better than bullets, by "Ask which form
   shows the change best" of `corrections.md`.
5. Check each claim against the diff, and each line of a usage block
   against the file at the head:

       git -C <checkout> show <sha>:<path>

   Check each fact and each sample of the `.before.md`: the body holds
   it, or a rule or the diff says why it went. Each line of output in
   the body comes from a run of the command at the head that changes no
   file of the checkout, or from its README, its help text or its tests
   there. Invent no line of output.

   A claim that you were unable to check goes in your report, and not in
   the body.
6. Where two rules govern one sentence, choose the one that serves the
   reader of this pull request. Name each such choice in your report.

## The form, in short

This is a summary of the style and of the corrections. It holds no rule
of its own.

{{form}}

Every part after the change is optional. It stays only if a reader of
the diff is left a question that nothing else answers.

## Strike

{{strike}}

Strike each sentence that the diff can rebuild, and each sentence that
is true only while the set lands.

## Words

One word for one thing, every time: {{terms}}. Name no person. Say
nothing of who asked for or decided anything.

The trailers: keep each trailer line that the body has. Add this one if
no line names your model: `{{trailer}}`.

Names that must not enter a body: {{private}}.

## What you must not do

Write to no pull request, and run no `gh` command that changes one.
Push nothing. Commit nothing. Edit no file outside `bodies/<repo>/` of
the kit. Do not write the body of an exemplar: it is written. Start no
agent.

## Your report

Your final message, and nothing else. One line for each body, with:

- its motivation;
- its size before and after, in characters;
- each claim that you were unable to check;
- a second motivation, if the diff has one;
- each sentence where two rules pulled, and the rule that you chose.
