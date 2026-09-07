---
name: plain-check
description: Find writing and naming that reads as generated rather than written. Use before committing a README, ADR, spec, or any prose file, and when reviewing names in code — files, functions, variables, types. Also use when a document feels padded, over-explained, or when a name sounds clever.
---

# Plain check

Three problems, one habit. Generated prose reads smooth and says less
than it appears to. Generated names sound considered and describe less
than a dull name would. Generated comments explain more than the code
needs, or explain it more than once.

Report findings. Do not fix them. The human decides which are worth
changing.

## The real test

The named tells further down are common shapes a problem takes, not
the whole method. For any comment or stretch of prose, ask directly:

- Is it too long for what it explains?
- Is it trivia — true, but it changes nothing about how the code is
  read or safely edited?
- Do we need it at all, or does the code, the name, another comment, or
  a test already say it?
- Can it be shorter and lose nothing a reader needs?

Run these questions even when nothing on the named list matches. A
comment can fail this test while matching no named tell — for example,
a real rationale that is also sitting, in full, in another file it
doesn't mention. Matching zero named tells is not the same as passing.

## How to report

One table. Nothing else.

| Where | Found | Why it reads as generated | Suggested |
|---|---|---|---|

Sort by how visible it is to a reader. A name in the main entry file
matters more than one in a test helper.

Do not report a finding you cannot name a concrete reason for. "Could
be simpler" is not a reason.

## Prose tells

**Padding phrases.** Delete and the sentence loses nothing.

- "It's worth noting that", "It's important to understand"
- "In order to" where "to" works
- "leverage" for "use", "utilise" for "use"
- "robust", "seamless", "comprehensive", "powerful"
- "simply", "just", "essentially" as softeners

**Not X, but Y.** A construction that sounds insightful and mostly
restates. "This isn't a limitation, it's a design choice."

**The colon reveal.** A short clause, a colon, then the point. Reads as
staged.

**Rule of three.** Three parallel items where two would do, or where
the third is padding. "Clean, readable, and maintainable."

**Em-dash asides** carrying the real content. If the point lives
between the dashes, it should be its own sentence.

**Scare quotes around an invented label.** Naming a concept the writer
just made up, in quotes, as though it were established.

**Restating the heading.** A section called "Error handling" that opens
"This section covers how errors are handled."

**Hedging that decides nothing.** "This could arguably be considered
one approach." Either state it or cut it.

**Explaining the obvious.** A comment saying what the line does. A
paragraph explaining what a table already showed.

## Comment tells

**Explaining a known idiom.** A comment justifying something any reader
of the language already knows — `event.preventDefault()` stops a
form's default reload. Non-obvious behaviour needs a why; a common
idiom doesn't.

**Longer than what it guards.** Three sentences of rationale over a
one-line constant or a single guard clause. If trimming loses nothing
a reader needs, trim it.

**The same rationale, twice.** The reasoning behind one decision,
written out in full a second time in another file, instead of stated
once and pointed to. A later change to that reasoning now has two
places to catch up.

**A comment on every line.** Density, not one bloated comment. Most
statements in a function carry their own line above them, and most of
those restate the statement beside them. A reader ends up reading the
function twice.

**Trivia instead of rationale.** A comment stating a fact that is true
but coincidental — it doesn't change how the code should be read or
safely edited. "The heading matches index.html's title." Keep a
comment only if removing it would let a real misunderstanding or bug
back in.

**Defending a decision a test already enforces.** A comment arguing
for a choice that a test would fail if someone changed it. The test is
what stops the change; the comment just asks to be trusted instead of
checked. If breaking the rule the comment describes would fail a test,
the comment isn't the thing catching that — cut it, or write the test
if one doesn't exist yet.

**Naming the record instead of the reason.** A comment citing an ADR,
an RFC, a ticket, or any other decision document, inside production
code — "per ADR-002", even alone with nothing else in the comment. The
record already lives at its own address; a citation beside the code
that implements it is a second address for the same fact, one that
goes stale the moment the record is renamed or superseded. Either say
the reason itself in the code, or leave the citation to the test that
proves the decision — not both, and not the citation alone.

## Naming tells

**Metaphors.** `orchestrator`, `conductor`, `pipeline` where it is a
function that calls three functions. `guardian`, `sentinel`, `warden`
for a check.

**Abstract nouns for concrete things.** `handler`, `manager`,
`processor`, `service`, `helper`, `util` — each one describes nothing.
Ask what it actually does and name that.

**Layer words with one caller.** `adapter`, `facade`, `provider`,
`factory` on a thing that wraps one call.

**Ceremony suffixes.** `QuoteServiceImpl`, `AbstractBaseHandler`.

**Names longer than the thing.** A three-line function called
`calculateAndValidateCommissionRateForRiskBand`.

**Inconsistent vocabulary for one concept.** `vendor` in one file,
`provider` in another, `upstream` in a third. Pick one word and use it
everywhere.

**A name that needs a comment to explain it.** The comment is evidence
the name failed.

## What is fine

Do not report these.

- A long name that is genuinely the clearest option
- Domain terms that sound formal because the domain is formal
- Repetition where a synonym would confuse
- Prose that is plain and slightly dull

Dull is the target. Do not flag writing for being boring.

## Judgement

Not every finding is worth fixing. Renaming has a cost — it touches
call sites, tests, and documents that reference the old name.

Weight by:

- **How visible.** A README opening paragraph beats a comment in a test.
- **How often read.** A name in the main path beats one in a fixture.
- **Cost to change.** A local variable is free. An exported type is not.

Say so in the table when a finding is real but not worth the change.
