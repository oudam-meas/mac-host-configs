---
name: sequence-diagrams
description: Draw sequence diagrams from one YAML spec, rendered to a native editable draw.io file and exported to SVG for markdown, in one fixed house style. Participants come from the C4 model, so the runtime view stays consistent with the architecture view. Use when someone asks to show a flow, a scenario, a request path, an interaction over time, an API call chain, an error or failure path, or asks "what happens when...".
---

# Sequence diagrams from one YAML spec → draw.io and SVG

A sequence diagram answers one question: **what happens, in what order, for one scenario.**
For what exists and what depends on what, use the `c4-diagrams` skill instead.

Every diagram in this style starts as a **YAML spec**. A renderer turns the one spec into a
native `.drawio` file, and the draw.io CLI exports the SVG that markdown embeds:

```
scenario.yaml  →  scenario.drawio  →  scenario.svg
   the source      native, editable     for markdown
```

The spec is the single source of truth, the same rule as `c4-diagrams`. Never hand-edit an
output; change the spec and render again. Lifelines, activation bars and frames are real
draw.io shapes, so the file opens and edits like any diagram drawn in the app.

**Where the other pieces are:**
- `c4-diagrams/modelling.md`: the model table these participants come from.
- `examples/` in this folder: one happy path, one failure path with a frame and a note.
- `scripts/seqrender.py`: the renderer and the validator.

---

## 0. On this machine

Claude Code, macOS. Three facts that change the commands below.

**PyYAML is not installed on any python here, and `uv` is.** Run the renderer through `uv`,
which fetches PyYAML into a throwaway environment and installs nothing:

```bash
seqrender() { uv run --quiet --with pyyaml python3 ~/.claude/skills/sequence-diagrams/scripts/seqrender.py "$@"; }

seqrender scenario.yaml --check
seqrender scenario.yaml --drawio <name>.drawio
```

**The SVG comes from draw.io, not from the renderer.** `--embed-svg-fonts false` matters:
without it draw.io rasterises every label into an embedded PNG, and the file goes from
26 KB to 223 KB with text that cannot be selected or scaled.

```bash
drawio=/Applications/draw.io.app/Contents/MacOS/draw.io

$drawio -x -f svg --crop --embed-svg-fonts false -o <name>.svg <name>.drawio
$drawio -x -f png --crop -s 1 -o /tmp/check.png <name>.drawio     # a picture to look at
```

**Check the picture with draw.io's own PNG export, not `rsvg-convert`.** rsvg cannot read
the `foreignObject` labels and prints "Text is not SVG - cannot display" at the foot of the
image. That line is an rsvg artefact. Browsers and GitHub render the SVG correctly.

---

## 1. Workflow

1. **Choose the right diagram** (section 2) and **choose the one scenario** (section 3).
2. **Take the participants from the model table**, never invent them (section 4).
3. **Write the spec** (section 5) to `<scenario-id>.yaml`.
4. **Validate:** `seqrender scenario.yaml --check`. Fix every ERROR. Read every WARN and fix
   it unless it is a false alarm.
5. **Render** the `.drawio`, then **export** the `.svg`.
6. **Look at it** before handing it over: export the PNG and read it. Check that no label
   touches a line and that the order reads down the page.
7. **Keep the spec.** Deliver the `.yaml` with the `.drawio` and the `.svg`.

Once someone edits the `.drawio` in the app, that file wins. Re-rendering would discard
their work.

---

## 2. Choose the right diagram first

| The reader's question | Diagram |
|---|---|
| What happens when a user does X? | Sequence |
| What happens when X fails? | Sequence, failure path |
| What exists and what talks to what? | C4 container diagram |
| What is inside this application? | C4 component diagram |
| What are the states of one thing over its life? | State diagram, not this skill |

A request that says "show me the flow" often wants the structure. If the answer names boxes
rather than steps, draw a C4 diagram first.

---

## 3. One scenario per diagram

Name the diagram after the scenario, not after the system.

Good names: "quote generated successfully", "vendor timeout", "api-key rejected",
"duplicate submission".

Bad names: "quote flow", "the API", "sequence diagram".

Draw the happy path first. Then draw each failure path that has a different outcome for the
user. A small branch belongs inside one diagram in an `alt` frame. A branch that changes who
is involved belongs in its own diagram.

An interface is defined as much by its failures as by its happy path. For each scenario ask:
what can fail, and does the user see something different? The failure the user sees is the
point of the diagram. End on it.

---

## 4. Reuse the model, do not invent participants

This is the rule that keeps the runtime view and the architecture view consistent. The
validator enforces it when the spec names a `model` file.

1. Every participant must already exist in `docs/architecture/model.md`, the element table
   described in `c4-diagrams/modelling.md`. Same alias, same name.
2. If a participant is not in the table, stop. Either it belongs in the table and you add it
   there first, or it does not exist and you must not draw it.
3. **Pick one level and stay there.** Either all participants are containers, or all
   participants are components of one single container. Do not mix a component of one
   container with a component of another.
4. People and external systems are allowed at any level. They sit at the edges.
5. Databases and queues are participants when the scenario turns on them. Otherwise leave
   them out.

| The reader wants to understand | Participants |
|---|---|
| How the parts of the system cooperate | Containers, plus the person and the external systems |
| How one container handles a request internally | Components of that one container, plus the calling container and the external systems |

A call between two participants must match a relationship in the C4 diagram. If it does not,
one of the two diagrams is wrong. Fix the model first. Point the spec's `c4` key at the
C4 spec and the validator checks every call for you.

---

## 5. Spec format

```yaml
scenario:
  id: quote-vendor-timeout          # kebab-case, also the file name
  title: The vendor times out       # names the scenario, not the system
  desc: One or two sentences for screen readers.
  model: docs/architecture/model.md            # checks every alias and name
  c4: docs/architecture/app-container.yaml     # checks every call is a real relationship

participants:                       # kind decides the colour, left to right in first use
  # person → teal; system | container | component → purple; external → grey
  - {id: user, kind: person, name: User}
  - {id: webServer, kind: container, name: Web server, tech: "Hono, Node.js"}
  - {id: vendorApi, kind: external, name: Commission Quote API}

steps:
  - {from: user, to: webServer, label: Submits loan details}
  - {from: webServer, to: webServer, label: Checks the loan details}   # self-message
  - note: 3s timeout, one retry     # over one or two participants
    over: [webServer, vendorApi]
  - frame: alt                      # alt | opt | loop | par
    branches:
      - when: The retry answers
        steps:
          - {from: webServer, to: vendorApi, label: "POST /quote with the api-key"}
          - {from: vendorApi, to: webServer, label: "200 rate and cents", return: true}
      - when: Both attempts time out
        steps:
          - {from: webServer, to: user, label: "503 quote unavailable", return: true}
```

Quote any YAML value that contains `?`, `:`, `,` or `#`.

**`return: true` draws the dashed reply arrow.** Everything else is a call.

**Activation bars are worked out, not written.** A participant is busy from the call it
receives until the reply it sends. The branches of a frame are alternatives, so each one
starts from the state the frame was entered in.

---

## 6. The rules

**Messages**

1. Every message is labelled with what is actually sent. `POST /api/quotes` is good.
   `getData()` is not, unless the diagram is at code level.
2. Label the reply with what comes back, including the status:
   `200 quoteId, rate, total`. Never leave a return arrow unlabelled.
3. Show a self-message only when the internal step changes the outcome, for example
   validation or a retry decision. Do not show ordinary internal function calls.
4. Show the protocol or transport when it is not obvious.
5. Show authentication as part of the message label when it matters, for example `with the
   api-key header`. Never write an actual secret value.
6. Direction and vocabulary match the C4 relationship label. If the container diagram says
   "Requests a quote", the sequence diagram does not say "fetches data".

**Density budget**

These are numbers, not advice. A correct diagram can still be unreadable.

- Message label: **8 words maximum**. A path and a status count as one word each.
- Participant technology: **2 words maximum**, and only when it tells the reader something.
- Participants: **6 is comfortable, 8 is the maximum.** More than that means the scenario is
  too big, or you are drawing at the wrong level.
- **Two frames at most** in one diagram. A third means it is two scenarios.

**Structure**

7. `alt` for a real branch, `opt` for a step that sometimes happens, `loop` for repetition,
   `par` for concurrent work. Label the condition in plain words.
8. Frames do not nest. A nested frame means the scenario is two scenarios.
9. `note` for a rule the arrows cannot express, such as a timeout or an idempotency key.
   One line, over one or two participants.

---

## 7. What the validator enforces

Errors (render stops):
- Unknown or duplicate participant id, missing id, kind or name, unknown kind.
- A message to a participant that was never declared.
- A message with no label, a label over 8 words, a technology over 2 words.
- More than 8 participants. More than two frames. A nested frame.
- An unknown frame kind, or a branch with no condition.
- A note over anything other than one or two participants.
- A participant missing from the `model` table, or named differently there.

Warnings: more than 6 participants, a declared participant that is never involved,
participants out of first-use order, a person that is not leftmost, an external system that
is not rightmost, no return arrow anywhere, a call that is not a relationship in the `c4`
spec, and a spec with no `model` key at all.

---

## 8. House style (what the renderer produces)

- Colour means one thing, the same as `c4-diagrams`: purple = our containers, grey = outside
  our boundary, teal = people.
- Header box: name (14 px, bold) and `[technology]` (11 px). Width from the longest line,
  capped at 150, so a long name wraps to two lines.
- A person gets a stick figure, everything else a box.
- Calls are solid with a filled head. Replies are dashed. Both 1.5 px.
- Labels sit above the line, never on it.
- Activation bars are 10 px, grey, and are children of their lifeline, so they move with it.
- Every message carries a numbered circle at the arrow start, so a reader can point at one.
- Lifelines are not mirrored at the foot of the page.

---

## 9. When to ask for clarification

Ask only when the answer changes the diagram. Batch the questions. Ask at most three.

| Situation | Question to ask |
|---|---|
| No scenario was named | "Which single scenario should this show? For example, the successful quote, or the vendor timeout." |
| The level is unclear | "Should the boxes be the deployed applications, or the parts inside one application?" |
| The failure behaviour is undefined | "When the vendor call fails, does the user see an error, or do we retry silently?" |
| Async is possible | "Does the caller wait for the answer, or does it return immediately and get a callback?" |
| Ordering is genuinely unknown | "Does validation happen before or after the vendor call?" |

Do not ask when the code is available. Read the route handlers, the client wrappers and the
tests. They contain the real order.

If you cannot ask, choose the most likely reading, write the assumptions under the
**Assumptions** heading in `model.md`, and repeat them in your reply.

---

## 10. Correct the vocabulary, gently and once

Say the correct term once, give the short reason, then carry on. Do not repeat the
correction later in the same conversation.

| What the person says | What is actually meant | What to say once |
|---|---|---|
| "Draw a sequence diagram of the architecture" | C4 container diagram | "A sequence diagram shows one scenario. For the structure I will draw a container diagram, then a sequence diagram for the main scenario." |
| "Sequence diagram" but they describe screens and clicks | User flow | "That is a user flow. A sequence diagram shows the calls between systems. I can do either." |
| "Show the whole system in one sequence diagram" | Several diagrams | "One diagram covers one scenario. I will draw the happy path first, then the failure paths." |
| "Add the database table" | Container or component | "The participant is the database, not the table. The table name can go in the message label." |
| "Put the class methods on it" | Wrong level | "Method calls are the code level. At this level the messages are requests between the parts we named in the model." |
| "The arrow means data flows this way" | Direction is the call | "The arrow points from the caller to the callee. The reply comes back as a dashed arrow." |
| "Activity diagram" / "flowchart" | Different diagram | "A flowchart shows decisions in one process. A sequence diagram shows messages between participants over time." |
| "Lifeline" used for the box | Participant | The vertical line is the lifeline. The box at the top is the participant. |
| "It calls itself, so draw a loop" | Self-message or `loop` | "A repeated call is a `loop` frame. A single internal step is a self-message." |

---

## 11. Self-check before delivering

- [ ] `--check` passes with no ERROR, and every WARN has been read.
- [ ] The file name and the title say the one scenario.
- [ ] The spec names a `model`, and a `c4` spec when one exists.
- [ ] All participants are at one level, apart from people and external systems.
- [ ] Every message says what is actually sent, and every reply gives the status.
- [ ] At least one failure path is drawn, or its absence is deliberate and stated.
- [ ] The SVG was exported with `--embed-svg-fonts false`.
- [ ] The PNG was looked at.
- [ ] Assumptions are in `model.md` and repeated in your reply.
