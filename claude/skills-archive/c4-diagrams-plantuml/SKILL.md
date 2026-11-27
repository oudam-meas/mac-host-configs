---
name: c4-diagrams
description: Draw C4 model architecture diagrams as left-to-right PlantUML, or as draw.io XML when someone asks for draw.io or wants to edit the diagram themselves — system context, container, component and deployment. Use when someone asks for a C4 diagram, an architecture diagram, a system overview, a services or dependency map, or asks to show boundaries, what talks to what, or what is inside a system.
---

# C4 diagrams in PlantUML

The C4 model describes a software system at four levels of zoom. Each level answers one
question for one audience. This skill covers the static structure. For a flow over time,
use the `sequence-diagrams` skill instead.

Two things matter more than anything else in this skill:

1. **Consistency.** All diagrams for one system come from one model. The same thing has
   the same alias, the same name and the same description in every diagram.
2. **Domain boundary.** Every diagram has exactly one scope. What is inside the boundary
   is drawn in detail. What is outside is drawn as a plain box with no internals.

---

## Step 0: Which format

PlantUML is the default. Switch to draw.io when any one of these is true:

- Someone asks for draw.io, asks for a `.drawio` file, or says they want to edit the
  diagram themselves.
- A `.drawio` file already covers that diagram.
- The project's `CLAUDE.md` names draw.io as the format for that folder.

The switch is about who edits the diagram next, not about how it looks. PlantUML places the
boxes for you and produces a small, readable diff, so it stays the default. draw.io wins
when a person needs to open the diagram and move a box without learning PlantUML syntax.

Steps 1 to 4 are the same either way: the model, the four abstractions, the level, and the
rules. When the switch is on, read `drawio.md` in this skill folder and follow it instead of
Steps 5, 6 and 7.

There is a third format. When the diagram is made to be read rather than edited — a design
write-up, study notes, an artifact page — or when the project's `CLAUDE.md` names SVG, hand
it to the `c4-svg-diagrams` skill after Step 4. It keeps the model and the rules from this
skill and replaces only the drawing.

Do not ask which format to use. Draw in PlantUML unless one of the lines above applies.

---

## Step 1: Build the model before you draw

Never start with PlantUML syntax. Start with a list of elements.

Write or update `docs/architecture/model.md` with one table. Every diagram then uses
aliases from this table and nothing else.

| alias | type | name | technology | description | inside our boundary? |
|---|---|---|---|---|---|
| `staff` | person | Lending Staff | — | Generates commission quotes | n/a |
| `quoteApp` | software system | Commission Quote App | — | Captures loan details, shows the quote | yes |
| `web` | container | Quote Web App | React | Loan form and quote display | yes |
| `api` | container | Quote BFF API | Node.js | Validates input, holds the api-key | yes |
| `vendorApi` | software system | Vendor Commission API | — | Calculates the commission | no |

Rules for the table:

- One row per real thing. If you cannot name the technology of a container, you do not yet
  understand it well enough to draw it.
- The alias is `lowerCamelCase`, short, and never changes once used.
- The description is one sentence about responsibility, not about implementation, and it is
  **10 words or fewer**. See the density budget in Step 4.
- The last column is the domain boundary. It decides which macro you use later
  (`Container` vs `System_Ext`).

If the model table already exists, read it first and extend it. Do not invent a second name
for something that is already in the table.

---

## Step 2: Know the four abstractions

Each abstraction has one test question. Ask the question, do not guess.

| Abstraction | Test question | Yes means | Examples |
|---|---|---|---|
| **Person** | Is it a human role that uses the system? | Person | Lending staff, customer, support engineer |
| **Software system** | Is it a whole product with its own owner and its own reason to exist? | Software system | Commission Quote App, Salesforce, the vendor API |
| **Container** | Is it separately runnable or separately deployable? | Container | SPA, API process, database, mobile app, serverless function, message topic |
| **Component** | Does it run inside one container's process, and is it a named grouping of code with a clear responsibility? | Component | Controller, validator, vendor client, repository |
| **Code** | Is it a class, interface or function? | Code | `QuoteValidator.ts` |

A container is a deployable unit. A component is not deployable on its own. That single
sentence resolves most arguments.

The code level is optional and usually not worth drawing by hand. Generate it from the IDE
if it is really needed.

---

## Step 3: Pick the level

| Level | Diagram | Scope (exactly one) | Primary elements | Supporting elements | Audience |
|---|---|---|---|---|---|
| 1 | System Context | One software system | The system, as one box | People and external systems it touches | Everyone, technical and non-technical |
| 2 | Container | One software system | The containers inside it | People and external systems touching those containers | Architects, developers, operations |
| 3 | Component | One container | The components inside it | Other containers in the same system, plus people and external systems touching those components | Architects and developers |
| 4 | Code | One component | Classes and interfaces | — | Rarely useful, generate it |

Two extra diagram types exist:

- **System landscape** — many software systems across an organisation. Use it when the
  question is about the estate, not about one system.
- **Deployment** — which container runs on which infrastructure node, in which environment.
  Use `!include <C4/C4_Deployment>` and `Deployment_Node`.

Default answer for most requests: draw the context diagram and the container diagram. Draw
a component diagram only for a container that is genuinely complex.

---

## Step 4: The rules

**Scope**

1. One diagram, one scope. A container diagram covers one software system. A component
   diagram covers one container.
2. Never draw the internals of an external system. It is one box, always.
3. Never mix levels in one diagram. Do not put a component next to a software system as if
   they were peers, unless the component is inside the boundary and the system is a
   supporting element outside it.
4. Boundaries do not nest inside boundaries of the same type.

**Elements**

5. Every element states its type. The C4-PlantUML macros do this for you.
6. Every element has a description. One sentence, about responsibility, within the density
   budget below.
7. Every container and every component states its technology.
8. Names are the real names people use in the team, not generic words like "Service" or
   "Backend".

**Relationships**

9. Every line is one direction, from the caller to the callee. Draw the direction of the
   dependency, not the direction of the data.
10. Every line is labelled with a specific verb phrase. "Requests a quote" is good. "Uses"
    is not.
11. Every line that crosses a process boundary states the protocol, for example
    `JSON/HTTPS` or `gRPC` or `SQL/TCP`.
12. If two things really call each other both ways, use `BiRel` and label both directions.
    Usually one of the two is a callback or an event, and it is clearer as two `Rel` lines.

**Diagram**

13. Every diagram has a `title` that names the diagram type and the scope.
14. Every diagram shows a legend with `SHOW_LEGEND()`.
15. Expand every acronym in the description, or explain it in the legend.
16. Architectural decisions do not go on the diagram. The diagram shows the result. Put the
    reasoning in an ADR (Architecture Decision Record — a short markdown file recording one
    decision and why it was made).

**Density budget**

A correct diagram can still be unreadable. "Keep it short" is too vague to follow, so these
are numbers, not advice. Count the words before you render.

17. Element description: **10 words maximum**, one sentence, no full stop.
18. Relationship label: **5 words maximum**. It is a verb phrase, not a description.
19. Technology field: **3 words maximum**. `React` and `Node.js` are enough. `React + Vite +
    TypeScript` is not.
20. Every box on a diagram serves that diagram's one scope. A development-only concern, a
    future plan or a migration path is a second scope. Give it its own diagram.

If a description will not fit in 10 words, the element is doing too much, or you are
describing the implementation instead of the responsibility. Both are worth noticing.

Worked comparison:

| Too long | Within budget |
|---|---|
| "Captures loanAmount, loanTermInMonths and riskBand. Shows the quote, the loading state and the error state" | "Loan form and quote display" |
| "Validates the loan details, holds the vendor api-key, calls the vendor and maps failures to safe error responses" | "Validates input, holds the api-key" |
| "Requests a commission quote for the submitted loan" | "Requests a quote" |

---

## Step 5: Write the PlantUML

Draw.io switch on? Stop here and follow `drawio.md` instead.

Use the standard library include. It ships inside `plantuml.jar` and needs no network.

Be accurate about what this is. PlantUML has **no built-in C4 diagram type**. `Person(...)`
and `Container(...)` are preprocessor macros from C4-PlantUML, which is vendored into
PlantUML's standard library. They expand into ordinary PlantUML rectangles and skinparams.
Confirm the bundled version with `java -jar plantuml.jar -stdlib`. The practical effect is
that C4 works offline with no extra install, but do not describe it as native syntax.

### The house style

Create `docs/architecture/_style.puml` once, and include it in every diagram. One file means
every diagram in the repository looks the same, and a change to the look is one edit rather
than twenty.

```plantuml
' _style.puml — include it AFTER the C4 include, because it calls C4 macros.
' The page is light grey and the boundary card is white. On a white page a white
' boundary is invisible, which is the most common readability complaint.

skinparam backgroundColor #EEF1F5
skinparam shadowing false

UpdateBoundaryStyle($bgColor="#FFFFFF", $borderColor="#7A869A", $fontColor="#42526E")
```

Two rules about it:

- The include order is fixed: `!include <C4/...>` first, then `!include _style.puml`. The
  style file calls `UpdateBoundaryStyle`, which does not exist until the C4 include has run.
- The path is relative to the `.puml` file that includes it, so keep every diagram in the
  same folder as `_style.puml`.

Do not put `skinparam` lines in individual diagrams. They belong in the one style file.

### The template

```plantuml
@startuml commission-quote-container
' Level 2 - Container. Scope: the Commission Quote App.
!pragma layout smetana
!include <C4/C4_Container>
!include _style.puml
LAYOUT_LEFT_RIGHT()
title Container diagram — Commission Quote App

' --- people (left edge) ---
Person(staff, "Lending Staff", "Generates commission quotes")

' --- the system in scope ---
System_Boundary(quoteApp, "Commission Quote App") {
  Container(web, "Quote Web App", "React", "Loan form and quote display")
  Container(api, "Quote BFF API", "Node.js", "Validates input, holds the api-key")
}

' --- external systems (right edge) ---
System_Ext(vendorApi, "Vendor Commission API", "Calculates the commission")

' --- relationships, in flow order ---
Rel(staff, web, "Submits loan details", "HTTPS")
Rel(web, api, "POST /api/quotes", "JSON/HTTPS")
Rel(api, vendorApi, "Requests a quote", "JSON/HTTPS, api-key")

SHOW_LEGEND()
@enduml
```

Include file per level:

| Level | Include |
|---|---|
| Context, landscape | `!include <C4/C4_Context>` |
| Container | `!include <C4/C4_Container>` |
| Component | `!include <C4/C4_Component>` |
| Deployment | `!include <C4/C4_Deployment>` |
| Dynamic (numbered steps on a static layout) | `!include <C4/C4_Dynamic>` |

Each include already contains the ones above it. `C4_Component` gives you `Container` and
`System` too.

Macros you will actually use:

```
Person(alias, "Name", "Description")
Person_Ext(alias, "Name", "Description")
System(alias, "Name", "Description")
System_Ext(alias, "Name", "Description")
SystemDb(alias, "Name", "Description")
SystemQueue(alias, "Name", "Description")
Container(alias, "Name", "Technology", "Description")
ContainerDb(alias, "Name", "Technology", "Description")
ContainerQueue(alias, "Name", "Technology", "Description")
Container_Ext(alias, "Name", "Technology", "Description")
Component(alias, "Name", "Technology", "Description")
System_Boundary(alias, "Name") { ... }
Container_Boundary(alias, "Name") { ... }
Deployment_Node(alias, "Name", "Technology", "Description") { ... }
Rel(from, to, "Label", "Technology")
Rel_U / Rel_D / Rel_L / Rel_R      ' same, with a direction hint
BiRel(from, to, "Label", "Technology")
Lay_U / Lay_D / Lay_L / Lay_R      ' layout hint only, draws no line
AddElementTag("name", $bgColor="#f2f2f2", $borderStyle="dashed", $legendText="...")
```

Notes on syntax:

- The name after `@startuml` becomes the output file name. Use a kebab-case name that
  matches the file, for example `commission-quote-container`.
- To skip an optional argument, use the keyword form: `$tags="test double"`. There is no
  space around the `=`.
- Do not put a comma inside a tag name. Combine tags with `+`.

---

## Step 6: Make the left-to-right layout work

`LAYOUT_LEFT_RIGHT()` sets the direction. Declaration order does the rest.

Declare elements in this order, and the diagram reads left to right:

1. People
2. Containers that face the user (web app, mobile app)
3. Containers in the middle (APIs, workers)
4. Data stores and queues
5. External systems

Then declare relationships in the order the flow actually happens.

If the layout is still wrong:

- Use `Rel_R` and `Rel_D` to push a specific line.
- Use `Lay_D(a, b)` to place `b` below `a` without drawing a line.
- Use `Lay_Distance(a, b, 2)` to add space.
- Do not fight the layout engine with more than three hints. If you need more than three,
  the diagram has too many elements. Split it.

Element count guide: 3 to 10 boxes is comfortable. More than about 15 means the scope is
wrong, or you are drawing two diagrams at once.

---

## Step 7: Render and check

A diagram that does not render is not delivered. Always run the renderer.

**SVG is the default output.** Use `-tsvg`:

```bash
# needs java and plantuml.jar; graphviz `dot` is used if present
java -jar plantuml.jar -tsvg -nometadata -o rendered docs/architecture/*.puml
```

Why SVG rather than PNG:

- It stays sharp at any zoom. A container diagram is wide, and readers zoom in.
- The text is real text, so it can be selected, searched and read by a screen reader.
- The files are smaller, and a change produces a readable diff in git.
- `-nometadata` strips the embedded source, which keeps that diff clean.

Render PNG as well only when the destination cannot display SVG — some chat clients, some
older wikis, and PowerPoint. Then add a second pass with `-tpng`.

One practical note. If your own review tool cannot open an SVG, render a PNG **for review
only**, look at that, and still deliver the SVG.

If `dot` is missing, PlantUML prints `Dot executable does not exist`. Add
`!pragma layout smetana` as the first line after `@startuml`. Smetana is PlantUML's built-in
layout engine written in Java, so it needs no external program. Sequence diagrams never
need `dot`.

Then look at the rendered image before you hand it over. Check that no label is cut off,
no line crosses through a box, and the flow reads left to right.

---

## Step 8: When to ask for clarification

Ask only when the answer changes the shape of the diagram. Batch the questions into one
message. Ask at most three. Never ask about colours, file names or tooling — choose the
defaults in this skill.

Ask when:

| Situation | Question to ask |
|---|---|
| The system boundary is unclear | "Which of these do we build and own, and which belong to someone else?" |
| The level is unclear | "Who is the reader? A context diagram is for everyone, a container diagram is for the team." |
| Something might be a container or a component | "Is X deployed and started on its own, or does it run inside another process?" |
| A "service" is named but not described | "Is X one process, or several?" |
| The request says "everything" | "Which one system should this diagram cover?" |

Do not ask when:

- The codebase is available. Read it. Deployment files, `docker-compose.yml`, `package.json`
  workspaces, CI configuration and route files answer the container question directly.
- The answer only affects layout or naming detail.
- You were told to proceed, or nobody is available to answer.

If you cannot ask, choose the most likely reading, write the assumptions as comments at the
top of the `.puml` file, and repeat them in your reply:

```plantuml
' ASSUMPTION: the mock vendor API is a development stand-in, not part of our system.
' ASSUMPTION: the SPA and the API are deployed separately.
```

---

## Step 9: Correct the vocabulary, gently and once

People mix up C4 terms constantly. When it happens, do three things in one short sentence:
name the correct term, give the test question, and then carry on drawing. Do not lecture,
and do not repeat the correction later in the same conversation.

| What the person says | What is actually meant | What to say once |
|---|---|---|
| "This microservice is a component" | Container | "A microservice is deployed on its own, so in C4 it is a container. Components are the parts inside it." |
| "Add the database as a component" | Container (`ContainerDb`) | "The database runs as its own process, so it is a container. I will use `ContainerDb`." |
| "The frontend and backend are one container" | Two containers | "They are deployed separately, so C4 counts them as two containers." |
| "Model our shared library as a container" | Component | "A library is not deployed on its own. It appears as a component inside each container that uses it." |
| "Add a sub-component level" | No such level | "C4 has four levels and stops at code. If a container needs more depth, it is usually two containers." |
| "Show Kubernetes and the load balancer here" | Deployment diagram | "Infrastructure belongs on a deployment diagram. The container diagram stays the same in every environment." |
| "Draw what is inside their API" | Out of scope | "External systems stay as one box. We only draw the boundary and what we send them." |
| "Show all our systems" | System landscape | "That is a system landscape diagram. A context diagram covers one system." |
| "Put the tech decision on the diagram" | ADR | "The diagram shows the result. The reason belongs in an ADR next to it." |
| "C4 replaces UML" | It does not | "C4 organises the boxes and arrows. UML sequence and state diagrams still work alongside it." |
| "The message broker is one box" | Often one box per topic | "If routing per topic matters to the reader, model each topic as its own container." |
| "Level 4 please" | Usually not needed | "The code level is generated from the IDE. A component diagram is usually the useful stopping point." |

If the person keeps using a wrong term after one correction, do not correct it again. Use
the correct term in your own output and let the diagram carry the meaning.

---

## Step 10: Self-check before delivering

For a draw.io diagram, use the list at the end of `drawio.md` instead of this one.

- [ ] The `.puml` file renders to SVG with no error.
- [ ] `!include _style.puml` is present, directly after the C4 include.
- [ ] No `skinparam` line sits in the diagram itself.
- [ ] The title names the diagram type and the scope.
- [ ] `SHOW_LEGEND()` is present.
- [ ] Every element in the diagram exists in the model table, with the same alias and name.
- [ ] Every container and component has a technology, in 3 words or fewer.
- [ ] Every element has a description, in 10 words or fewer.
- [ ] Every line has a specific label in 5 words or fewer, and every cross-process line has
      a protocol.
- [ ] No external system has internals.
- [ ] Exactly one scope, one level. No development-only or future-plan box has crept in.
- [ ] Fewer than about 15 boxes.
- [ ] Assumptions are written as comments in the file.

---

## Worked example: Commission Quote App

The system: staff enter loan details, the app calls an external vendor API, the vendor
returns `quoteId`, `commissionRate` and `totalCommission`. The vendor API is not built yet,
so the team runs a mock version of it.

The interesting modelling decision is the mock. The mock is code the team writes, but it
plays the role of the external vendor. Two rules apply to it. It does not belong inside the
system boundary, because the team does not own that role. And it does not belong on the main
container diagram at all, because "how we develop" is a different scope from "what the
system is". It gets its own small diagram.

**Context (level 1)** — three boxes: `staff`, `quoteApp`, `vendorApi`.

**Container (level 2)** — inside the boundary: `web` and `api`. Outside: `vendorApi` only.
The mock is not here. Its scope is development, not the system.

```plantuml
@startuml commission-quote-container
!pragma layout smetana
!include <C4/C4_Container>
!include _style.puml
LAYOUT_LEFT_RIGHT()
title Container diagram — Commission Quote App

Person(staff, "Lending Staff", "Generates commission quotes")

System_Boundary(quoteApp, "Commission Quote App") {
  Container(web, "Quote Web App", "React", "Loan form and quote display")
  Container(api, "Quote BFF API", "Node.js", "Validates input, holds the api-key")
}

System_Ext(vendorApi, "Vendor Commission API", "Calculates the commission")

Rel(staff, web, "Submits loan details", "HTTPS")
Rel(web, api, "POST /api/quotes", "JSON/HTTPS")
Rel(api, vendorApi, "Requests a quote", "JSON/HTTPS, api-key")

SHOW_LEGEND()
@enduml
```

**The development view** — a second, separate diagram. It exists only to say that in
development the vendor is replaced by a mock. Two boxes and one line, nothing else.

```plantuml
@startuml commission-quote-container-dev
!pragma layout smetana
!include <C4/C4_Container>
!include _style.puml
LAYOUT_LEFT_RIGHT()
title Container diagram — Commission Quote App, development environment

AddElementTag("test double", $bgColor="#f2f2f2", $fontColor="#3d3d3d", $borderColor="#8a8a8a", $borderStyle="dashed", $legendText="test double (development only)")

System_Boundary(quoteApp, "Commission Quote App") {
  Container(api, "Quote BFF API", "Node.js", "Validates input, holds the api-key")
}

System_Ext(mockApi, "Mock Vendor API", "Replaces the vendor, fails randomly", $tags="test double")

Rel(api, mockApi, "Requests a quote", "JSON/HTTPS, api-key")

SHOW_LEGEND()
@enduml
```

**Component (level 3), scope = `api` only** — `controller`, `validator`, `vendorClient`,
`errorMapper`. The `web` container and `vendorApi` appear as supporting elements, without
internals.

```plantuml
@startuml commission-quote-component-api
!pragma layout smetana
!include <C4/C4_Component>
!include _style.puml
LAYOUT_LEFT_RIGHT()
title Component diagram — Quote BFF API

Container(web, "Quote Web App", "React", "Loan form and quote display")

Container_Boundary(api, "Quote BFF API") {
  Component(controller, "Quote Controller", "Express", "Handles POST /api/quotes")
  Component(validator, "Quote Validator", "zod", "Rejects invalid loan details")
  Component(vendorClient, "Vendor Client", "fetch", "Calls the vendor, times out, retries once")
  Component(errorMapper, "Error Mapper", "TypeScript", "Turns failures into safe responses")
}

System_Ext(vendorApi, "Vendor Commission API", "Calculates the commission")

Rel(web, controller, "POST /api/quotes", "JSON/HTTPS")
Rel(controller, validator, "Checks loan details")
Rel(controller, vendorClient, "Asks for a quote")
Rel(controller, errorMapper, "Converts caught failures")
Rel(vendorClient, vendorApi, "Requests a quote", "JSON/HTTPS, api-key")

SHOW_LEGEND()
@enduml
```

Notice two things. `web`, `api` and `vendorApi` keep the same aliases, names and
descriptions in every diagram — that is the consistency rule in practice. And every
description here fits in ten words or fewer — that is the density budget in practice.

For the runtime flow of a quote request, and for the vendor failure path, use the
`sequence-diagrams` skill.
