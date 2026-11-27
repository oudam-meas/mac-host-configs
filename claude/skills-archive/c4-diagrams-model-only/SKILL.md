---
name: c4-diagrams
description: The C4 model rules and design principles behind every architecture diagram — the element table, the four abstractions, choosing the level, the density budget — then hands the drawing to c4-svg-diagrams. Use when someone asks for a C4 diagram, an architecture diagram, a system overview, a services or dependency map, or asks to show boundaries, what talks to what, or what is inside a system.
---

# C4 diagrams in draw.io

The C4 model describes a software system at four levels of zoom. Each level answers one
question for one audience. This skill covers the static structure. For a flow over time,
use the `sequence-diagrams` skill instead.

Two things matter more than anything else in this skill:

1. **Consistency.** All diagrams for one system come from one model. The same thing has
   the same alias, the same name and the same description in every diagram.
2. **Domain boundary.** Every diagram has exactly one scope. What is inside the boundary
   is drawn in detail. What is outside is drawn as a plain box with no internals.

Steps 1 to 5 decide what the diagram says. The `c4-svg-diagrams` skill decides how it is
written: one YAML spec, rendered to an SVG for markdown and to a native, editable draw.io
file. Read this file first, every time.

**When the request is vague** — "diagram this repo", "document the architecture" — draw
this set and stop:

1. A system context diagram.
2. A container diagram.
3. One sequence diagram for the most important scenario, using the `sequence-diagrams`
   skill.

Add a component diagram only for a container that is genuinely complex. Both skills draw
draw.io files and share the one model table, so the two views stay consistent.

---

## Step 1: Build the model before you draw

Never start with markup. Start with a list of elements.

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
- The alias is `lowerCamelCase`, short, and never changes once used. It becomes the element
  id in the file, so a diff stays readable.
- The description is one sentence about responsibility, not about implementation, and it is
  **10 words or fewer**. See the density budget in Step 4.
- The last column is the domain boundary. It decides whether the element is drawn in our
  colour or in the outside colour.

If the model table already exists, read it first and extend it. Do not invent a second name
for something that is already in the table.

Record anything the brief did not say under an **Assumptions** heading in the same file.
Each assumption is one line, and each one should be cheap to change.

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
  Draw the nodes as nested boxes and put the containers inside them.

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

5. Every element states its type, on its own line, in the exact wording from Step 5.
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
12. If two things really call each other both ways, draw two lines and label both. Usually
    one of the two is a callback or an event, and two lines say that more clearly.

**Diagram**

13. Every diagram has a title that names the diagram type and the scope.
14. Every diagram has a legend. See Step 5.
15. Expand every acronym in the description, or explain it in the legend.
16. Architectural decisions do not go on the diagram. The diagram shows the result. Put the
    reasoning in an ADR (Architecture Decision Record — a short markdown file recording one
    decision and why it was made).

**Density budget**

A correct diagram can still be unreadable. "Keep it short" is too vague to follow, so these
are numbers, not advice. Count the words before you export.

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

## Step 5: Design principles

The rules above make a diagram correct. These make it readable. They came from a house
style built for diagrams people actually look at, and they hold whatever tool draws them.

### Count the boxes, then slice

**At most 4 boxes in a row, and about 10 on a diagram.** Past that, the reader stops seeing
a system and starts reading a map.

When there are more, do not shrink the boxes. Draw one **slice** — one path through the
system, end to end — and name what you left out, in the legend:

```
Not shown: push and email (same queue and worker shape), admin web app for staff.
```

A named omission is honest and keeps the diagram readable. An unnamed one looks like the
system does not have those parts.

### Two questions per capability, at level 1

For each thing the system does, ask:

1. **Does it need someone outside?** If yes, that party is a box now. **Does it call us
   back?** If yes, that is a second arrow, pointing at us.
2. **Does it need stored data?** The store lives inside our system, so it appears at level
   2, never at level 1.

### The type line, exact wording

Every box carries its type on its own line. Keep the wording identical everywhere.

| Element | Type line |
|---|---|
| Person | `[Person]` |
| Our software system | `[Software system]` |
| Another team's system in our company | `[Software system]` |
| A third party's system | `[External system]` |
| Container | `[Container: Technology]` |
| Component | `[Component: Technology]` |

The difference between the third and fourth rows matters. Another team's system is
something we can go and ask about. A third party's system is not.

### One colour, one meaning

| Meaning | Drawn as |
|---|---|
| In scope: our system at L1, our containers at L2, our components at L3 | The in-scope fill |
| Everything outside the scope | The outside fill |
| People | The person shape |
| The system or container boundary | A dashed rectangle, label at the bottom left |
| One arrow worth pointing at | A single highlight colour, explained in the legend |

**Never add another colour.** A colour that means nothing teaches the reader that colour
means nothing. At most one highlight on a diagram, and it is always explained.

`drawio.md` gives the exact fills. Do not pick your own.

### Arrows say who starts the call

Rule 9 says caller to callee. In practice two cases get drawn backwards:

- A worker that **polls** a queue points **at the queue**. The worker starts the call.
- A provider that sends a **webhook** points **at us**. The provider starts the call.

The label is a verb phrase plus the technology in brackets: `Sends requests [HTTPS/JSON]`,
`Reads templates [SQL]`, `Polls for jobs [SQS]`.

### Labels never sit on a line

A label touching a line, a box, or another label is the most common reason a correct
diagram is hard to read. The layout engine places the boxes. It does not place the labels,
so that check is yours, and it can only be done by looking at the exported picture.

### The legend

One or two lines at the bottom left. It explains every colour on the diagram, the dashed
rectangle, and any highlight. On a sliced diagram it also carries the `Not shown:` line.

---

## Step 6: Draw it

Hand over to the `c4-svg-diagrams` skill. You write one YAML spec and its renderer produces
both outputs, so the SVG in the markdown and the `.drawio` in the app never drift apart.

Its validator enforces several rules from Step 4 and Step 5 mechanically: description over
10 words, arrow label over 5 words, an arrow with no technology, overlapping boxes, an
arrow crossing a box, a label with a line through it. Run `--check` and fix every error
before you look at the picture.

---

## Step 7: Correct the vocabulary, gently and once

People mix up C4 terms constantly. When it happens, do three things in one short sentence:
name the correct term, give the test question, and then carry on drawing. Do not lecture,
and do not repeat the correction later in the same conversation.

| What the person says | What is actually meant | What to say once |
|---|---|---|
| "This microservice is a component" | Container | "A microservice is deployed on its own, so in C4 it is a container. Components are the parts inside it." |
| "Add the database as a component" | Container | "The database runs as its own process, so it is a container." |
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

## Step 8: Self-check before delivering

Everything here, plus the list in section 7 of `c4-svg-diagrams`.

- [ ] Every element in the diagram exists in the model table, with the same alias, name and
      description.
- [ ] Exactly one scope and one level. No development-only or future-plan box has crept in.
- [ ] At most 4 boxes in a row, about 10 on the diagram. Anything left out is named in the
      legend.
- [ ] Every element has a type line in the Step 5 wording, a description in 10 words or
      fewer, and a technology if it is a container or a component.
- [ ] Every line has a specific verb phrase in 5 words or fewer, points from the caller, and
      states the protocol when it crosses a process.
- [ ] No external system has internals.
- [ ] Colours carry their Step 5 meanings and nothing else. The legend explains them.
- [ ] You exported the picture and looked at it. No label touches a line, a box or another
      label. No arrow crosses a box.
- [ ] Assumptions are written down in `model.md` and repeated in your reply.
