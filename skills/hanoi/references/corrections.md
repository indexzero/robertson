---
name: corrections
description: Each rule that a correction of an operator added in the first run, and where it lives. Rules with no home in of-structure are stated here and marked as waiting. Read before a body is written or linted.
---

# corrections: the rules of the first run

Each rule in this file is a correction of an operator in the first run,
in general words. hanoi holds no rule of prose of its own, so each rule
belongs in of-structure. This file states a rule only while of-structure
does not hold it.

- [Waiting for a home in of-structure](#waiting-for-a-home-in-of-structure):
  no rule of of-structure states it. The statement here governs.
- [At home past the pin](#at-home-past-the-pin): of-structure states it
  in a commit later than the pin of [../.vlurpfile](../.vlurpfile). The
  one-line statement here governs until the pin moves.
- [At home at the pin](#at-home-at-the-pin): the fetched rule governs.
  The table says which rule.

When of-structure gains a rule of the first section, delete the rule
here and add its row to the third section.

Some rules here pull against a rule of of-structure. The entry says
which, and settles nothing.
[of-structure.md](of-structure.md#when-two-rules-govern-one-sentence)
says what a writer does then.

## Waiting for a home in of-structure

### The reader

A reader scans with the eyes, and holds a few things for a short time
in a working memory that fades. So one beat of a body carries one
change, and the first pass must be enough, since a reader seldom makes
a second. Match the form to the relation that it shows: a sequence for
an order, a table for the same facts about several things, a record
shown as data. A reader stops where the text moves from one model to
another, such as from the call that a caller writes to what the store
keeps, so make each such move once, and mark it.

### A rewrite starts from the body that exists

**The body that exists is the first source.** Its author knew what the
diff does not show: why a sample has its shape, how the code works
inside, and which word the team uses for a thing. A rewrite keeps each
fact, sample and word of it that is right. It changes the form, strikes
what a rule strikes, and corrects what the diff does not hold. A body
written from the diff alone throws away what the author knew. Test: for
each fact and each sample of the `.before.md`, the rewrite holds it, or
a rule or the diff says why it went.

**A sample changes only for a reason:** the diff no longer holds it, or
a shorter sample shows the same.

**The rewrite keeps the wrap of the body that exists,** and each mark of
another repository, each `n.b.` line and each trailer as they stand.
Where the bodies of the repository put each paragraph and each bullet
on one line, so does the rewrite.

### The set stays out of a body

**No state of the set in a body.** Strike each sentence that is true
only while the set lands:

```text
Stacked on #142.
Step 2 of the retry design.
It needs acme/queue#305, which is not released.
The pin stays until the release.
Tested on a build of the branch.
CI here runs on 1.9.0.
Still to come: the metrics.
Where it differs from the design: ...
```

A reader after the merge holds the title, the body and the diff. None of
these lines tells that reader what the change does. Test: read the
sentence as it stands on the day after the last member merges. If it is
false or empty then, strike it. Near it: `omit-plan-numbering`,
`address-posterity` and `no-notes-for-readers-who-do-not-exist`. It
pulls against `omit-plan-numbering`, which accepts "Implements the retry
design for pool." The first run struck that sentence, and named the code
from the side of the document, with the label `implemented in:` below.

**No mark for a member of the same stack.** `Depends on OWNER/REPO#N`
marks a change that follows another repository, by
`mark-the-motivation`. The forge already shows the base of a member, and
after the merge the mark points at a commit that sits below it on the
same branch. Test: the repository of each mark is another repository.

**A pin that the member moves stays. A pin that waits goes.** "Move
the pin of `acme-codec` to `^2.0.0`" is part of the change when the diff
moves it. "The pin stays until the release" is the state of the set.
Test: the diff of the member holds the move.

**What a review found enters as a line of the list, and never as a
paragraph on the review.** A fix that a caller can tell apart is a
behaviour of the change: write it as an order among the others. A fix
of code that never merged fixes nothing for a reader after the merge,
so strike it, or say what the code does now. The same holds for each
line of "Where it differs from the design": a departure that a caller
meets is a line of what the code does, and the rest goes.
`address-posterity` strikes the review round. This rule says where its
content goes.

**The state of the work in flight enters a body in one form only:** the
`n.b.` line below. Nothing else of it does.

### The form of a body

**The fault or the need goes above the list, as prose. No `Before:` and
no `After:`.** The labelled pair becomes a slot that is filled whether or
not there is something to say. When the pair holds a fact, that fact is
the reason for the change. Write it under the change, in one or two
sentences, no longer than the pair was. Where a line of the list already says it,
strike it and put nothing in its place. This pulls against
`state-the-delta` and against the delta slot of each style.

Wrong:

```md
Add a `maxPerHost` option to `createPool()`:

- Queue a `get()` over the cap until a connection returns
- Count the queued calls in `pool.stats().waiting`

Before: one slow host could take every slot.
After: one host holds at most `maxPerHost` slots.
```

Right:

```md
Add a `maxPerHost` option to `createPool()`, which caps the connections
that a pool opens to one host. One slow host could take every slot, and
stall every other host.

- Queue a `get()` over the cap until a connection returns
- Count the queued calls in `pool.stats().waiting`
```

**The lede has the sentences that the change needs, and each sentence
the words that it needs.** A small change takes a lede of one short
sentence. A change that moved where the work is done can take three. A
count by habit is wrong both ways: three sentences pad a new option, and
one sentence drops a fact of a larger change. Test: strike each sentence
of the lede in turn. If the reader loses no fact, it goes. The rows of
"At home past the pin" on the lede give cases of this rule, and no
count.

**Length follows the size of the change.** A small change takes a short
body. A bullet is as short as it can be: fewer words, and never fewer
facts, unless a sample or a record shown above carries the fact. Test:
a bullet that a sample above it already says goes.

**Ask which form shows the change best before you settle on one.**
Bullets are one choice of several:

- a sample of the call, with a comment on each line that holds a fact
- a command and what it prints
- a record shown as the data it is
- a log line as the logger gets it, or a metric as a scrape reads it
- a table, where the same facts repeat for each of several things
- a small diagram, where the order of steps among parts is the point

Choose the one that the reader takes in at the first pass. Show the
shape of data in place of a description of it, with real field names
and invented values. A fact about one option or one field is a comment
on its line, in place of a bullet about it. A diagram stays small. In a
`mermaid` block, quote each label that holds punctuation, and put no `;`
and no `#` in a message.

Wrong:

```md
Add `retries` and `backoff` to `widget.sync()`:

- `retries` is the count of attempts, 3 by default
- `backoff` is the wait in ms before the second attempt, doubled after
- `store.put` now answers the record with its `version`
```

Right:

````md
Add `retries` and `backoff` to `widget.sync()`, so a sync outlives a
short outage of the store.

```js
await widget.sync(site, {
  retries: 3, // attempts before it throws; 3 by default
  backoff: 200 // ms before the second attempt, doubled for each next one
})

await store.put('a', value)
// { key: 'a', version: 7, at: 1766443200000 }
```
````

**A sample comes first when the body is long.** Where the text above a
sample would run past one short paragraph, the sample goes right after
the lede. A wall of text before a sample is wrong: the reader holds each
sentence until the sample shows what it meant, and the memory fades
first. A short body can keep its sample at the end.

**A change to a command-line tool shows its usage and real output
first,** in a plain block: after a short lede, or as the whole body
after one sentence. Each key command is a line `$ ...`, then what it
prints. A refusal is the line that the tool prints. A bullet that
restates the output goes. A bullet stays only for what neither the
output nor a comment can carry.

````md
Make `widget sync` refuse a source directory without a site, where it
made an empty site at the target.

```
$ widget sync ./site s3://bucket-a
synced 3 files to s3://bucket-a
...
$ widget sync ./empty s3://bucket-a
error: ./empty has no site: run widget init first
```
````

The output is real. Run the command at the pinned head. Cut it to the
lines that matter, and mark each cut with `...`. Replace each key,
seed, hash, host and absolute path with a short invented value. Never
invent a line of output. If the command cannot run, show the usage
alone, or take the output from the README, the help text or the tests
at that head.

**A change heavy in configuration shows the configuration,** in a
`jsonc` block, with each fact of a field as a comment on its line. A
fact about a whole section is a comment above it. A bullet about a
field goes.

```jsonc
{
  // widget reads this section at start only
  "cache": {
    "maxAge": 3600, // seconds, as "timeout" is; off when absent
    "dir": "./.cache" // made on the first write
  }
}
```

**A fold holds only a sample that illustrates.** A `<details>` block at
the end fits a short body whose sample shows a call that the prose has
already told. The sample that tells the change goes in a plain block:
the usage and output of a command-line tool, the configuration of a
change heavy in configuration, and the sample that a long body leads
with. This pulls against each style and each house style that folds
the usage. The fold still holds for a sample that only illustrates.

**An answer that changes takes one sentence: what it answers now, and
"where it answered" what it did.** A sentence that opens with "So" then
says what follows for a caller. This is the form of the fault when the
change alters an answer that a caller already gets:

```md
`pool.get()` now answers `null` for a closed pool, where it threw
`CLOSED`. So a caller checks the result in place of a catch.
```

When a change has two behaviours that a caller meets apart, each takes
a paragraph of its own above the list. The first is the lede, and the
second opens with the behaviour that changed. This pulls against
`say-what-it-does`, which keeps "now" to the opening.

**A term that the reader has not met is defined at its first use, in
the lede:** the identifier, a colon, what it is, and an example in
parentheses when it is abstract. For example: "Take `affinity`: a key
that ties a run of calls to one host (e.g. a user id)."

**A new option names its default in the lede.** "Add the option
`strict`, off by default, so that a pool refuses a host that is not on
its list." A reader who does not set it learns in one line that nothing
changes for them.

**Usage shows what this change adds or changes.** A call that worked
the same before the change shows nothing new. Show the new option, the
new field or the new answer. A removal shows the call that goes and the
call that stays, each under a comment, `// gone` and `// stays`. Write
the calls flat, as a caller writes them, with no function that wraps
them for the example.

**A list holds only behaviours that a caller can tell apart.** Each line
is an order, one behaviour to a line: Add, Take, Refuse, Answer, Keep. A
change with one behaviour has no list, and a test or a small fix can end
after the change. Test: for each line, name the call whose result
differs. If no call does, the line is a mechanism.

**A bold lead-in names a thing. It never heads a paragraph.** A bullet
can open with a short bold name: the name of one fix among several, or
of one fact of how the code works inside that a reviewer needs. The
rest of the bullet is one or two short sentences. A bold sentence over
a paragraph of mechanism is still struck: it is a heading, and the rest
is a paragraph inside a list. Write the order, and leave to the diff
what no reviewer needs. Test: the bold part is a name of five words or
fewer, and the bullet holds two sentences at most.

**The consequence for data that is stored or signed gets one short
paragraph, after the list.** It says which data changes, which is no
longer read, or that none is. When old data no longer reads, its last
sentence says what the owner of that data must do: "So a node
rebuilds its index from the log." Leave it out where no reader asks.
This pulls against `no-notes-for-readers-who-do-not-exist`, which
strikes "no longer decodes" before a first release.

**Costs and limits are bullets, under one line that says that they are
costs.** In a sentence they read as noise, and a reader cannot tell that
they matter. This pulls against the paragraph that `terse` gives a cost,
and against the `Cost:` line of `clerk`.

```md
The cap has two costs:

- Each `get()` reads one counter more
- A call to a host over its cap waits, where it failed fast
```

**What the code does inside stays when a reviewer needs it.** A lock
that goes, or a timer that moves, changes no call. A reader of the diff
still asks why it is safe. Write it as a `note:`, as a short paragraph
after the list, or as a bullet with a bold name. After a rewrite, check
that each such fact of the body that existed is still there, unless a
rule strikes it or the diff no longer holds it.

```md
> note: the pool holds no timer of its own. Each `get()` checks its
> deadline when it runs.
```

**Every `n.b.` and every `note:` is a blockquote.** Each of its lines
opens with `> `. A bare `note:` at the margin reads as a part of the
change. Test: `grep -n -E '^(n\.b\.|note:)'` on the body prints nothing.

**Several unrelated small fixes take a count and a name each.** Open
with "N small fixes to `widget`:", with N counted from the diff. Then
give each fix a short name, its fault and its fix, in a list, or in a
table when there are four or more. Never invent a theme that joins
them: a reader looks for the theme in the diff, and does not find it.
Where some fixes share a part, the count says so: "Five small fixes to
`widget`: three to its cache, and two to its docs."

```md
| Fix | The fault | The fix |
|---|---|---|
| **Empty source** | `sync()` made an empty site at the target | It throws `NO_SITE` |
| **Zero retries** | `retries: 0` made two attempts | It makes one |
```

**A member whose checks failed for a reason outside it takes one `n.b.`
line.** It is the last line before the trailers, and has at most one
sentence more:

```text
> n.b. ci failed due to timing of upstream features landing (<sha>
> between <last release>...<next release>). <optional: the change of
> the API, in 10 to 12 words>
```

`<sha>` is the commit of the dependency that the change was written for.
A reader who bisects to a failing commit must learn that the fault is
outside it. Only a member that the narrative names takes this line.

**A change to the process that came after the fact is an `n.b.`,** in a
blockquote. A new convention that the diff relies on is no part of the
change, and a reader still meets it in the diff.

**What closed does not matter. What stays open does.** A question that
the change answered is in the diff. Write one line for one that it
leaves, as a question:

```md
Open question: how does a pool drop a host that leaves the list while
calls wait for it?
```

A design document is the exception. Its open questions are part of
what it says, so a body that edits one names, in one sentence, which of
them the change closes and which stay open.

**A citation is a label and a list, and never a sentence.** A body that
changes a design document names two things below its prose, one line
each, wrapped at the width of the body:

```md
impacts: ADR 3, ADR 4
implemented in: acme/pool#141, acme/pool#142
```

`impacts:` lists the documents that the change edits, in place of a
lede that lists them. `implemented in:` lists the code that builds
the document. A sentence such as "acme/pool#141 builds the cap, and
acme/pool#142 follows it" says twice what the label says once. This
pulls against `link-the-phrase`, which puts a citation on the words that
it supports, and against `nothing-the-diff-holds`.

**A link that breaks the wrap is a reference.** Write `[the retry
design][retry]` in the prose, and `[retry]: <url>` on a line of its own
above the trailers. That line alone can pass the width of the body.

**A member that only edits a design document has the motivation
`document`: a decision written down.** of-structure has no rule of type
motivation for it. Its body opens with the decision, and takes the two
labels above.

**The verb of a document says what happens to the document.** Draft a
new one. Design a change into one that exists. Withdraw one. Make one
say what the code does. Clean up the lines that the code contradicts.
After the verb and the document comes what it decides, after a colon or
"since":

```md
Draft ADR 7: a cap on the connections to one host, so that one slow
host cannot stall the rest.

Withdraw ADR 3, since a retry never reorders the queue.
```

**The list of a cleanup goes by change, and never by document.** No
line opens with a document as its label, such as `**ADR 5:** a; b; c`.
Each line is an order that says what the documents now say, and the
documents go to `impacts:`. The opening names what the inconsistencies
fell out of, with each document as a reference:

```md
Clean up the lines that the build of [ADR 5][5] and [ADR 6][6] left
out of date:

- Give each timeout its unit, where ADR 4 left it to the caller
- Record in ADR 2 that `store.put` refuses an empty value
```

### Sentences that go

**"The tests pass" says nothing.** The tests pass, or the change does
not land. Name a suite only where the suite is the change. This pulls
against the `Held by CI` of `auditor` and the `Checked:` line of
`agents`.

**The evidence for a reviewer goes.** A table of the mutations that a
new test catches, a command that reproduces a flaky test, the output of
a trial install, a count of packages, the versions that the tests ran
on, and the harness that starts a database are proof for the review.
The change is their verdict. Where the motivation is `measure`, the
numbers are the change and stay. `address-posterity` allows a link to
the trial, and the body still holds none of it. The output of a command
that shows what the change does for its user is the change, and stays,
by the entry on a command-line tool above. Output that only proves the
change to a reviewer goes.

**A fix of a test opens with what the test now does, and never with
"Make it pass".** "Make the retry test pass on a slow machine"
says only that the tests pass. Write the change to the code of the
test, then its fault in two or three sentences: what collided, which
check fired first, and what the test saw. Then the body ends. This
pulls against `effect-not-mechanism`.

**A fix of several flaky tests has a form of its own.** One sentence
names the root cause that they share. Then one line for each file, or
for each glob of files, of ten to twelve words: what the test now does.
The form above holds for one test with one fault. This form holds when
one cause made several tests flaky.

```md
Wait for the `ready` event in place of a fixed delay, which raced the
cache on a slow machine.

- `test/sync.js`: awaits `ready` before its first call to `sync()`
- `test/cache/*.js`: open a fresh cache for each test, and close it
```

**No aside on what the code can do one day,** on where it can move, or
on which runtimes it runs. The diff holds what the code does now.

**No sentence on what an attacker can do, unless the change is
that.** To a reader who was told of no fault, it reads as a fault of the
code.

**When the change closes a gap of security, the lede owns it:** what the
code did, what that let happen, and what holds now. Where a secret or a
key came from before, and where it comes from now, is part of it, as
far as the diff holds it. A gap told lower in the body, or in softer
words, reads as hidden.

```md
`widget serve` read its token from `~/.widgetrc`, which each user of
the host could read, so any of them could push to the bucket. It now
reads the token from the keychain of the user who runs it.
```

**A change stated in the negative is a smell.** "No X does Y", "X is no
Y", "holds no ..." and "nothing ...s" each say what the code does not
do, and leave the reader to work out what it does. Say what the code
does: "`flush` is no public method" becomes "Make `flush` a private
method". A fault can still be told as what went wrong. Near it:
`no-false-inversion`.

**A sentence that needs a second reading goes,** or it says the plain
cause first and then the rule.

**A sentence that only says what did not change goes,** unless a reader
expects the change. Near it: `no-false-inversion`.

## At home past the pin

| Rule | Its home in of-structure | Until the pin moves |
|---|---|---|
| Name by identifier | `rules/name-by-identifier.md` | A lede names each thing by the identifier that the code gives it, in code font: the class, the option, the path that a caller requires. A reader searches for a name, and never for a paraphrase |
| Place it among its neighbours | `rules/important-identifier-refs.md` | A lede names, by identifier, the one or two things that the change extends, implements, replaces or now requires |
| The lede says what the thing is for | `rules/lede-first.md`, "The lede" | In the words of the trade, as a practitioner says it. The spare register of a list line reads stilted in a lede |
| Two or three sentences when the design moved | `rules/lede-first.md`, "The lede" | What does the work now, what gave it up, and what stayed where it was |
| A colon before the list | `rules/lede-first.md`, "The lede" | A lede is one short order. When it lists parts, it ends in a colon and the parts are bullets. No sentence of four clauses above a list |
| The change, and not the documents | `rules/lede-first.md`, "The lede" | A lede names the change. Which documents it edits is the label `impacts:` |
| Each fact where it belongs | `rules/lede-first.md`, "The lede" | No fact at the end of a paragraph that had room for it higher up. What a thing replaces is part of what it is |
| The verb says the kind | `rules/body-opens-with-the-change.md`, "The verb says the kind" | Define for an abstraction, Add for a new member of one, Require for what a caller must now give |
| A cleanup says that it is one | `rules/body-opens-with-the-change.md`, "The verb says the kind" | "Clean up" opens the body, then a colon and the list. No paragraph on the history of each file |
| No number of a plan | `rules/omit-plan-numbering.md` | A step, a phase or a milestone of a plan stays in the plan |

## At home at the pin

| The lesson of the first run | The rule that holds it |
|---|---|
| Each part after the change is optional, and stays only if a reader of the diff is left a question that nothing else answers | `rules/README.md`, "Motivation", and the form of each style |
| A mark first, when the change follows another repository | `mark-the-motivation`, `follow-upstream` |
| The change is an order that completes the title | `body-opens-with-the-change` |
| Each line of a list is an order | `lede-first` |
| One paragraph for each further point that the diff cannot show | `paragraph-is-the-unit`, `record-what-evaporates` |
| Usage is the call that a caller writes, and there is none for a test or a refactor | `usage-not-implementation`, and the form of the style |
| A refactor writes "No behavior change." | `refactor-no-behavior-change` |
| No count of tests, no list of files, no sentence that the diff can rebuild | `nothing-the-diff-holds` |
| No review round and its fixes | `address-posterity` |
| No list of work that follows | `no-notes-for-readers-who-do-not-exist` |
| No hedge, and no denial of what nobody claimed | `no-hedge`, `no-false-inversion` |
| One word for one thing | `one-concept-one-word` |
| Name no person | `author-in-the-background` |
| The trailers, one line for each model, at the bottom | `trailers-exactly-spelled` |
