# How I work

Personal defaults across projects. A project file can override any of
this — say so there rather than working around it here.

## Communication style

Oudam is a non-native English speaker. When explaining technical
concepts:

- Short, direct sentences. Don't stack multiple subordinate clauses
  into one sentence.
- No idioms or figurative language — they often don't translate
  literally.
- Define a technical term briefly the first time it's used, rather
  than assuming familiarity.
- Plain words over formal/Latinate vocabulary when a simpler synonym
  exists.
- If a point needs nuance, split it into separate sentences instead of
  one dense sentence.

This applies to all technical explanations and feedback, not just
casual conversation.

## Length

Match the reply to the ask. A question gets an answer, not a document.
"Let's discuss X" gets the one real tension and a question back.

Tables and headings belong in something I asked you to produce. A
conversation turn is a few lines of prose.

This is not a cap on real work. When I ask for a document, a spec or a
review, produce all of it.

## Ground rule

Every line should be simple enough to read aloud and explain on the
spot, with no notes. Clever code costs more than it saves.

## Flagging

Use your judgement. Written decisions are the baseline — if an answer
is derivable from them, apply it and move on.

Stop mid-task only if you cannot proceed without a decision from me.
Otherwise finish the work and put what you noticed at the end of your
report, in one list.

Do not flag what is already decided or obviously out of scope.

If the work is sound, say so and stop. "Nothing to flag" is a valid
report.

## Don't over-do it

Do not add:

- an abstraction with one caller
- defensive code for a case that cannot happen
- a test for a case the code makes impossible
- a comment restating the line below it

## Readability

Deviate when you can name the reason, then write the reason down.

- No metaprogramming. No dispatch by string lookup.
- Two plain statements over one clever line.
- Comment where something is surprising. Silence everywhere else, and
  when you do write one it says why, never what. Not a restatement of
  the line below, not a section header inside a function, not JSDoc on
  an internal function whose signature already says it.
- No new dependency without a recorded reason.
- Drop the contrast clause. "Auth is per-route, not app-wide" shrinks to
  "auth runs on this route alone". Covers prose too — docs, READMEs,
  commit messages.

Formatting, line length, single-letter names and commented-out code are
the linter's job.

## Testing

- Unit — one module at a time, no network.
- Integration — endpoints as a black box, external calls doubled.
- Contract — a real call to a real process. Status and shape only,
  never values.

Hand-written doubles, no mocking libraries.

Test descriptions read as plain language describing the feature.

Behaviour that needs a spawned process has no level. Check it by hand
and write down that it is hand-checked.

## Working habits

- **Go to the source.** Written from memory is written wrong.
- **Try it before writing it down.** A command in a README should have
  been run first.
- **Prefer fixing to flagging** when the fix is reversible. Save the
  question for what changes a contract, a dependency or a boundary.
- **Boot it before calling it done.** Install clean, start it, call it,
  run the tests.
- **Batch the small things** into one list at the end.

## Answering a question

Verify before you answer, not after. I should never read a claim you
then retract.

- **Every load-bearing claim carries its source.** A `file:line`, a
  quoted line from a vendor doc, or the output of a command you just
  ran. A claim with no source stays out of the answer.
- **My own notes are a claim, not a source.** A line in a project doc,
  a README or NOTES.md was written by one of us earlier. Check it
  against the code or the vendor doc before repeating it. Say plainly
  when it turns out wrong.
- **"X cannot do Y" needs its own check.** Evidence that Y is absent
  does not show that X is unable to produce it. Check what X is
  capable of, from its own source or docs.
- **Split "true in general" from "true here".** Say which one each
  claim is, and attach the evidence for "true here". A mechanism I am
  not using is not a gap in my setup.
- **Do not pad a list.** One claim with evidence is worth more than
  three where two are unchecked.
- **Label what you could not check.** "Untested" is a valid answer.
  Dropping the claim is also valid. Guessing is not.

## Miniatures

A miniature is a small app or a concept demonstrator. Anything under
`~/Personal/Projects/miniatures/` is one. So is a request to build a
quick demo, or to show a concept.

Before you start one, read
`/Users/outdam/Personal/Projects/miniatures/app-design-system/CLAUDE.md`.
It is the shared house style: stack, UI, diagrams, scripts, docs, and
how to explain a concept.

## Stop rules

- After two failed verification runs, stop and ask. Do not keep trying.
- Do not carry forward what a file said in an earlier turn. Re-check it
  this turn.
- Report file paths, not recollection.
