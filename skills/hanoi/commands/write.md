---
name: write
description: Write the bodies of the set. One exemplar for each shape of change first, corrected by the operator, then the rest from the exemplars, one subagent for each repository, and a lint of each body.
---

# hanoi write: the exemplars, then the rest

`write` writes one body file for each member, into `$kit/bodies/`. It is
step 5 of a run, and it writes nothing to the forge. For step 6, read
[apply.md](apply.md).

Read these first, in this order:

1. [../references/of-structure.md](../references/of-structure.md), then
   `style/<style>/pr.md` of each style that the operator chose.
2. [../references/corrections.md](../references/corrections.md).
3. [../references/kit.md](../references/kit.md), "The rules of a body
   file".
4. [../templates/brief.md](../templates/brief.md). Its sections "For
   each pull request" and "What you must not do" are the steps of one
   body, for the session and for a subagent alike.

For each body, the first source is the body that exists,
`$kit/bodies/REPO/N.before.md`. Read it before the diff. Its author
knew what the diff does not show. The diff then checks each of its
facts, and shows what it lacks. A body written from the diff alone
throws away its samples and its facts of how the code works inside, and
the operator writes them back by hand.

## Choose the exemplars

An exemplar is one body that the session writes and the operator
corrects before any other body is written. Choose one member for each
shape of change in the set. Two members have one shape when they have
one motivation, one kind of diff (code, or a design document), and the
same need for an `n.b.` line. Among the members of one shape, choose the
one whose diff is largest.

Tell the operator which members are exemplars, and the shape of each, in
one line each. A set of one pull request has one exemplar, and no rest.

The corrections of an operator to a few whole bodies carry more than a
rule does. They show the weight, the voice and the cut of a body at
once, and a writer can match them.

## Write each exemplar

Write `$kit/bodies/REPO/N.md` for each exemplar in the session. Follow
"For each pull request" of the brief yourself: the `.before.md` as the
first source, the diff of the member at its pinned head, its one
motivation, the choice of form, the form of the style, then each fact
checked against the diff. Then run [Lint each body](#lint-each-body) on
it.

## Show the exemplars, and take each correction

Show each exemplar whole, in a fence of four backticks, with the number
and the title of its member above it. Then wait. Do not write the rest
while the operator still corrects an exemplar.

In the first round of the first run the corrections fell on the lede.
In the later rounds they fell on the form: a fact or a sample of the
body that existed and that the rewrite lost, a sample below a wall of
text, bullets where a sample, an output or a record says it better, and
a length by habit. Before the operator sees an exemplar, check:

- its lede against "At home past the pin" of `corrections.md`: the
  identifier, the neighbour, the words of the trade, each term that it
  uses before it defines it, and the default of each new option;
- each fact and each sample of the `.before.md`: the exemplar holds it,
  or a rule or the diff says why it went;
- its form against "Ask which form shows the change best" of
  `corrections.md`.

### Take a correction

For each correction of the operator, in this order:

1. If the operator edited a body file by hand, copy that file before
   anything else:

       cp "$kit/bodies/REPO/N.md" \
         "$kit/history/operator-edits/REPO-N.as-edited.md"

   The copy is the record of what the operator wrote. If the session
   changes the file first, that record is lost.
2. Leave the words of the operator as they are. Rewrap the edited
   paragraph at the width of the body, and change nothing else in it. If
   a word looks wrong, ask the operator. An edit by the operator is the
   standard, and a second edit by the agent removes it.
3. Write the correction as a rule in general words, under "Corrections
   of this run" of `$kit/README.md`. Name no member and quote no body in
   it. The next body, and the next version of this skill, read the rule.
4. Apply the rule to each body of the set, and not only to the bodies
   that the operator named. Rewrite each body that the operator has not
   accepted, and show each body that changed. For a body that the
   operator has accepted, report each line that the rule hits, and
   leave the body as it is. Only the operator opens it again.

### A round of corrections

The operator can correct the set in rounds: read every body, correct
some, accept others. Keep the bodies of each round side by side. Before
a round writes a body again, copy the body that the round replaces:

    cp "$kit/bodies/REPO/N.md" "$kit/bodies/REPO/N.roundK.md"

`K` is the number of the round that wrote the copied body. The diff of
`.before.md`, each `.roundK.md` and the last body shows what each round
got wrong. Write the rules of each round under its own heading of
`$kit/README.md`, then run step 4 above for each of them.

Expect: the operator says that the exemplars are done. Write that, with
the time in UTC, under "The order of the work" of `$kit/README.md`.

## Write the rest from the exemplars

Fill the brief. Copy [../templates/brief.md](../templates/brief.md) to
`$kit/brief.md` and fill each blank of the form `{{...}}`:

| Blank | Fill it with |
|---|---|
| `{{kit}}`, `{{hanoi}}` | The two absolute paths |
| `{{style files}}` | The path of `style/<style>/pr.md` for each style, and the members that take it |
| `{{exemplars}}` | One line for each exemplar: its path and its shape |
| `{{members}}` | For each repository, the numbers still to write, from bottom to top |
| `{{checkouts}}` | For each repository, the checkout that holds each pinned head, or "the snapshot" |
| `{{form}}` | Ten lines at most: one for each part of the form that the exemplars use, and one for each correction of this run |
| `{{strike}}` | The phrases of the `.before.md` files of this set that tell the state of the work in flight |
| `{{terms}}` | The one word for each concept of these repositories, from their own instructions |
| `{{trailer}}` | The trailer line of the model that writes, as the style spells it |
| `{{private}}` | Each name that must not enter a body, or "none" |

`{{form}}` and `{{strike}}` are a summary for the writer. They hold no
rule of their own. Each line of them comes from the style, from
`corrections.md`, or from a correction of this run.

    grep -n '{{' "$kit/brief.md"

Expect: no output.

Then start one subagent for each repository that has a body left to
write. Give each this prompt, and nothing of the narrative beside it:

```text
Read this file and follow it. It is your whole assignment:
<kit>/brief.md
Your repository: <OWNER/REPO>
```

A subagent writes body files only. It must not write to the forge, push
or commit, because the operator has not read its bodies. If the harness
has no subagents, the session follows the brief for each repository in
turn.

## Read what came back

Each subagent reports one line for each body. For each line:

- **A claim that the writer was unable to check** is not in the body.
  Keep it for the operator, and show it with that body in step 6.
- **A second motivation** is a signal. Tell the operator. Do not ask
  for a split of the pull request.
- **A choice between two rules** goes into the notes of the session, so
  that the session can answer when the operator asks.

Then read each body against its diff and against the exemplar of its
shape. A body can come back in the right voice and still need a change:
a claim that the diff does not hold, or a part that no reader needs.

## Lint each body

Run each check on each body file. A check finds a line to read. It does
not judge the body: the test of the style file and `corrections.md` do.

    for f in "$kit"/bodies/*/*.md; do
      case "$f" in *.before.md|*.round*.md) continue ;; esac
      awk -v f="$f" '/^(```|~~~)/ { fence = !fence; next }
        !fence && length($0) > 72 && $0 !~ /^\[[^]]+\]: / && $0 !~ /^<summary>/ {
          print f ":" NR ": " length($0) }' "$f"
      grep -H -n -E '^(n\.b\.|note:)' "$f"
      head -n 1 "$f" | grep -q -E '^(#|```|~~~|$)' && echo "$f: first line"
      [ "$(git interpret-trailers --parse < "$f" | wc -l)" -ge 1 ] \
        || echo "$f: no trailer"
      tail -n 1 "$f" | grep -q -E '^[A-Za-z-]+: .+' || echo "$f: last line"
    done

Expect: no output. In order, the checks find a line of prose past 72
columns, a `note:` or an `n.b.` outside a blockquote, a first line that
is a heading, a fence or empty, a body whose trailers git does not read,
and a last line that is no trailer. Code inside a fence keeps the width
of its source. Replace 72 where the `wrap` setting of the repository
differs. Where the bodies of the repository put each paragraph on one
line, the rewrite does too, and the first check does not apply.

Then read each line that these three searches print:

    grep -n -i -E 'stacked on|step [0-9]+ of|still to come|follows in #|^(before|after):|review|[0-9]+ of [0-9]+|released|tests? pass|the suite|differs from|tested on|pin|^- \*\*' "$f"
    grep -n -E '(^|[.:] )(No|Nothing) | is no |holds no |nothing [a-z]+s\b|<details>' "$f"
    grep -n -E '#[0-9]+' "$f"

The first search finds the state of the set, the evidence for a
reviewer, and each bullet that opens in bold. A pin stays only where
the diff moves it. A bold lead-in stays where it is a short name, by
`corrections.md`. The second finds a change stated in the negative, and
each fold: a fold stays only around a sample that illustrates. The
third finds each number of a pull request. A number can stay as a mark
of another repository, in the label `implemented in:`, or in a trailer
that closes an issue. A number of another member of the same stack
goes.

Then, for each body:

- Hold the line of the member in the narrative beside the body. The
  body says that part and no other, and holds no sentence of the
  narrative.
- Check each line of a usage block against the file at the pinned head:

      git -C CHECKOUT show SHA:PATH | grep -n -F -- 'LINE'

  Expect: one line of output for each line of the block.
- Run each command of a block of output at the pinned head, or find its
  output in the README, the help text or the tests at that head. Each
  line of the block is a line that the command prints, less each `...`
  that marks a cut and each value that hides a key, a hash, a host or a
  path.
- Run "The test" of `style/<style>/pr.md` of its style.

## Check

    ls "$kit"/bodies/*/*.md | grep -v -c -E '\.(before|round[0-9]+)\.md$'

Expect: the count of members, no output from the lint, and each
exemplar marked as done in `$kit/README.md`.
