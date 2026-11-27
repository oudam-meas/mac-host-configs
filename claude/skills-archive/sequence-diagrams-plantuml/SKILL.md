---
name: sequence-diagrams
description: Draw PlantUML sequence diagrams whose participants come from the C4 model, so the runtime view stays consistent with the architecture view. Use when someone asks to show a flow, a scenario, a request path, an interaction over time, an API call chain, an error or failure path, or asks "what happens when...".
---

# Sequence diagrams in PlantUML

A sequence diagram shows **one scenario over time**. It answers "what happens when X
happens", in order, across the parts of the system.

This skill is the runtime companion to the `c4-diagrams` skill. The static diagrams say what
exists. The sequence diagram says what happens. The two must agree.

---

## Step 1: Choose the right diagram first

| The question | The right diagram |
|---|---|
| What exists and what talks to what? | C4 container or component diagram (`c4-diagrams` skill) |
| What happens, in what order, for one scenario? | Sequence diagram (this skill) |
| What happens, in order, but the boxes must stay in their C4 layout? | C4 dynamic diagram, `!include <C4/C4_Dynamic>` |
| What does the user see and click, step by step? | User flow or wireframe, not a sequence diagram |
| What are the states of one thing over its life? | State diagram |

Use a sequence diagram when order and timing matter. Use a C4 dynamic diagram when the
reader already knows the container diagram and you want the same layout with numbered steps.

Do not draw a sequence diagram for a flow with only two participants and two messages. A
sentence is clearer.

---

## Step 2: Reuse the model, do not invent participants

This is the rule that keeps the runtime view and the architecture view consistent.

1. Every participant must already exist in `docs/architecture/model.md`, the element table
   built by the `c4-diagrams` skill. Same alias, same name, same technology.
2. If a participant is not in the table, stop. Either it belongs in the table and you add it
   there first, or it does not exist and you must not draw it.
3. **Pick one level and stay there.** Either all participants are containers, or all
   participants are components of one single container. Do not mix a component of one
   container with a component of another container.
4. People and external systems are allowed at any level. They sit at the edges.
5. Databases and queues are participants when the scenario turns on them. Otherwise leave
   them out.

Level guide:

| The reader wants to understand | Participants |
|---|---|
| How the parts of the system cooperate | Containers, plus the person and the external systems |
| How one container handles a request internally | Components of that one container, plus the calling container and the external systems |

---

## Step 3: One scenario per diagram

Name the diagram after the scenario, not after the system.

Good names: "quote generated successfully", "vendor timeout", "api-key rejected",
"duplicate submission".

Bad names: "quote flow", "the API", "sequence diagram".

Draw the happy path first. Then draw each failure path that has a different outcome for the
user. Small branches belong inside one diagram in an `alt` block. A branch that changes who
is involved belongs in its own diagram.

---

## Step 4: The rules

**Participants**

1. Order the participants left to right in the order they are first involved. The person is
   leftmost. External systems are rightmost.
2. Six or fewer participants. Eight is the absolute maximum. More than that means the
   scenario is too big, or you are drawing at the wrong level.
3. Declare every participant explicitly at the top with a C4 macro. Never let PlantUML
   create a participant implicitly from a message, because it will not be styled and it may
   not exist in the model.

**Messages**

4. Every message is labelled with what is actually sent. `POST /api/quotes` is good.
   `getData()` is not, unless the diagram is at code level.
5. Use a solid arrow `->` for a request or a call. Use a dashed arrow `-->` for the response
   or return.
6. Label the response with what comes back, including the status. `200 quoteId,
   commissionRate, totalCommission`. Never leave a return arrow unlabelled.
7. Show a self-call `x -> x` only when the internal step changes the outcome, for example
   validation or a retry decision. Do not show ordinary internal function calls.
8. Show the protocol or the transport when it is not obvious, for example
   `POST /commission-quotes (JSON/HTTPS)`.
9. Show authentication and secrets as part of the message label when they matter, for
   example `with the api-key header`. Never write an actual secret value.

**Density budget**

These are numbers, not advice. A correct diagram can still be unreadable.

- Message label: **8 words maximum**. A path and a status count as one word each.
- Participant technology: **2 words maximum**, and only when it tells the reader something.
- Keep `SHOW_ELEMENT_DESCRIPTIONS(false)`. Participant descriptions make every header box
  tall and repeat what the C4 diagram already said. Turn them on only for a reader who has
  never seen the system.
- No more than two `alt` or `loop` blocks in one diagram. A third means it is two scenarios.

**Structure**

10. Use `activate` and `deactivate` to show which participant is currently working. This
    makes a long call chain readable.
11. Use `alt` / `else` for a real branch, `opt` for a step that sometimes happens, `loop`
    for repetition, `par` for concurrent work. Label the condition in plain words.
12. Use `note over` or `note right of` for a rule the arrows cannot express, for example a
    timeout value or an idempotency key. Keep notes to one line.
13. Every diagram has a `title` naming the system and the scenario.

**Consistency with the C4 model**

14. A message between two participants must correspond to a relationship that exists in the
    matching C4 diagram. If it does not, one of the two diagrams is wrong. Fix the model
    first.
15. Direction and vocabulary match the C4 relationship label. If the container diagram says
    "Requests a quote", the sequence diagram does not say "fetches data".

---

## Step 5: Write the PlantUML

Use the C4 sequence include so the participants carry the same colours and the same type
labels as the architecture diagrams. Then include `_style.puml`, the same one-file house
style the `c4-diagrams` skill sets up, so the sequence diagram sits on the same light grey
page as every other diagram in the repository. The include order is fixed: the C4 include
first, then `_style.puml`.

Be accurate about what this is. PlantUML has a native sequence diagram, but it has no
built-in C4 layer. `Person(...)` and `Container(...)` are preprocessor macros from
C4-PlantUML, which is vendored into PlantUML's standard library and ships inside
`plantuml.jar`. They expand into ordinary PlantUML participants and skinparams. So it works
offline with no extra install, but it is not native syntax.

```plantuml
@startuml commission-quote-seq-quote-generated
!include <C4/C4_Sequence>
!include _style.puml
SHOW_ELEMENT_DESCRIPTIONS(false)
title Sequence diagram — Commission Quote App: quote generated successfully

' --- participants, in first-involved order ---
Person(staff, "Lending Staff")
Container(web, "Quote Web App", "React")
Component(controller, "Quote Controller", "Express")
Component(validator, "Quote Validator", "zod")
Component(vendorClient, "Vendor Client", "fetch")
System_Ext(vendorApi, "Vendor Commission API")

' --- the scenario ---
staff -> web : Submits loanAmount, loanTermInMonths, riskBand
activate web
web -> controller : POST /api/quotes
activate controller
controller -> validator : Validate the loan details
activate validator
validator --> controller : Details are valid
deactivate validator
controller -> vendorClient : Request a commission quote
activate vendorClient
vendorClient -> vendorApi : POST /commission-quotes with the api-key header
activate vendorApi
vendorApi --> vendorClient : 200 quoteId, commissionRate, totalCommission
deactivate vendorApi
vendorClient --> controller : Quote
deactivate vendorClient
controller --> web : 200 quoteId, commissionRate, totalCommission
deactivate controller
web --> staff : Shows the quote and clears the loading state
deactivate web
@enduml
```

Macros available inside `C4_Sequence`:

```
Person(alias, "Name")            Person_Ext(alias, "Name")
System(alias, "Name")            System_Ext(alias, "Name")
Container(alias, "Name", "Technology")
ContainerDb(alias, "Name", "Technology")
ContainerQueue(alias, "Name", "Technology")
Component(alias, "Name", "Technology")
Boundary(alias, "Name") ... Boundary_End()
SHOW_ELEMENT_DESCRIPTIONS(true|false)
SHOW_FOOT_BOXES(true|false)
SHOW_LEGEND()
```

Notes:

- In a sequence diagram a boundary is opened with `Boundary(...)` and closed with
  `Boundary_End()`. It does not use curly braces.
- `SHOW_ELEMENT_DESCRIPTIONS(false)` keeps the header boxes small. Turn it on only when the
  reader does not know the system.
- The name after `@startuml` becomes the output file name.

Plain PlantUML sequence syntax also works, and every PlantUML feature is available:
`alt`, `else`, `opt`, `loop`, `par`, `group`, `note`, `==` dividers, `...` delays and `ref over`.

---

## Step 6: Failure paths

An interface is defined as much by its failures as by its happy path. Draw them.

For each scenario, ask: what can fail, and does the user see something different?

```plantuml
@startuml commission-quote-seq-vendor-failure
!include <C4/C4_Sequence>
!include _style.puml
SHOW_ELEMENT_DESCRIPTIONS(false)
title Sequence diagram — Commission Quote App: vendor failure and timeout

Person(staff, "Lending Staff")
Container(web, "Quote Web App", "React")
Component(controller, "Quote Controller", "Express")
Component(vendorClient, "Vendor Client", "fetch")
Component(errorMapper, "Error Mapper", "TypeScript")
System_Ext(vendorApi, "Vendor Commission API")

staff -> web : Submits valid loan details
activate web
web -> controller : POST /api/quotes
activate controller
controller -> vendorClient : Request a commission quote
activate vendorClient

alt Vendor returns 500
  vendorClient -> vendorApi : POST /commission-quotes with the api-key header
  vendorApi --> vendorClient : 500 simulated vendor failure
  vendorClient -> vendorApi : Retry once
  vendorApi --> vendorClient : 500 simulated vendor failure
  vendorClient --> controller : VendorUnavailableError
else No response within 3 seconds
  vendorClient -> vendorApi : POST /commission-quotes with the api-key header
  vendorClient --> controller : VendorTimeoutError
end

deactivate vendorClient
controller -> errorMapper : Map the failure to a response
activate errorMapper
errorMapper --> controller : 502 QUOTE_UNAVAILABLE, retryable
deactivate errorMapper
controller --> web : 502 QUOTE_UNAVAILABLE
deactivate controller
web --> staff : Shows "unavailable, please try again"
deactivate web
@enduml
```

Failure paths worth drawing, in rough priority order:

1. The downstream dependency returns an error.
2. The downstream dependency does not answer in time.
3. Authentication or authorisation is rejected.
4. The input is invalid and is rejected before any call is made.
5. The same request arrives twice.

---

## Step 7: Render and check

**SVG is the default output.** It stays sharp at any zoom, the text stays real text, and a
change produces a readable diff in git. A sequence diagram is tall, so zooming matters.

```bash
java -jar plantuml.jar -tsvg -nometadata -o rendered docs/architecture/*.puml
```

Render PNG as well only when the destination cannot display SVG. If your own review tool
cannot open an SVG, render a PNG for review only and still deliver the SVG.

Sequence diagrams do not need Graphviz, so they render even when `dot` is missing. If a
static C4 diagram in the same run fails with `Dot executable does not exist`, add
`!pragma layout smetana` to that file, not to this one.

Then read the rendered image. Check that the order is correct, that no return arrow is
unlabelled, and that the diagram fits without extreme width.

---

## Step 8: When to ask for clarification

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

If you cannot ask, choose the most likely reading, add the assumptions as comments at the
top of the file, and repeat them in your reply.

---

## Step 9: Correct the vocabulary, gently and once

Say the correct term once, give the short reason, then carry on. Do not repeat the
correction later in the same conversation.

| What the person says | What is actually meant | What to say once |
|---|---|---|
| "Draw a sequence diagram of the architecture" | C4 container diagram | "A sequence diagram shows one scenario. For the structure I will draw a container diagram, then a sequence diagram for the main scenario." |
| "Sequence diagram" but they describe screens and clicks | User flow | "That is a user flow. A sequence diagram shows the calls between systems. I can do either." |
| "Show the whole system in one sequence diagram" | Several diagrams | "One diagram covers one scenario. I will draw the happy path first, then the failure paths." |
| "Add the database table" | Container or component | "The participant is the database, not the table. The table name can go in the message label." |
| "Put the class methods on it" | Wrong level | "Method calls are the code level. At this level the messages are requests between the parts we named in the model." |
| "The arrow means data flows this way" | Direction is the call | "The arrow points from the caller to the callee. The response comes back as a dashed arrow." |
| "Activity diagram" / "flowchart" | Different diagram | "A flowchart shows decisions in one process. A sequence diagram shows messages between participants over time." |
| "Lifeline" used for the box | Participant | The vertical dashed line is the lifeline. The box at the top is the participant. |
| "It calls itself, so draw a loop" | Self-message or `loop` | "A repeated call is a `loop` block. A single internal step is a self-message." |

---

## Step 10: Self-check before delivering

- [ ] The `.puml` file renders to SVG with no error.
- [ ] `!include _style.puml` is present, directly after the C4 include.
- [ ] The title names the system and the one scenario.
- [ ] Every participant exists in the model table, with the same alias and name.
- [ ] All participants are at one level, apart from people and external systems.
- [ ] Eight participants or fewer.
- [ ] Every message says what is actually sent, in 8 words or fewer.
- [ ] Every return arrow is dashed and labelled, including the status.
- [ ] `SHOW_ELEMENT_DESCRIPTIONS(false)` is set, or there is a reason it is not.
- [ ] Two `alt` or `loop` blocks at most.
- [ ] Every message matches a relationship in the C4 diagram.
- [ ] At least one failure path is drawn, or its absence is deliberate and stated.
- [ ] Assumptions are written as comments in the file.
