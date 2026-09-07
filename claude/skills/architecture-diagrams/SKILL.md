---
name: architecture-diagrams
description: Entry point for drawing, reviewing or updating any software architecture diagram. Decides which diagram type and level to draw, sets up the shared model and file layout, then hands over to the c4-diagrams or sequence-diagrams skill. Use when someone asks to diagram, visualize, map or document a system, a service, a codebase, a feature or a flow, or asks how something is structured or what happens when something runs.
---

# Architecture diagrams: pick the right one, then draw it

This skill decides **what to draw**. Two other skills decide **how to draw it**:

- `c4-diagrams` — static structure. What exists, what it is made of, what it depends on.
- `sequence-diagrams` — runtime behaviour. What happens, in what order, for one scenario.

All three share one model and one folder. Read this file first, then invoke the skill that
matches.

---

## 1. Decide which diagram

Ask yourself what question the reader has. Do not ask which diagram the person wants.

| The reader's question | Diagram | Skill |
|---|---|---|
| What is this system and who uses it? | System context (C4 level 1) | `c4-diagrams` |
| What runs, in what technology, and how do the parts talk? | Container (C4 level 2) | `c4-diagrams` |
| What is inside this one application? | Component (C4 level 3) | `c4-diagrams` |
| What runs where, in which environment? | Deployment | `c4-diagrams` |
| How do all our systems fit together across the company? | System landscape | `c4-diagrams` |
| What happens when a user does X? | Sequence | `sequence-diagrams` |
| What happens when X fails? | Sequence, failure path | `sequence-diagrams` |
| Same boxes as the container diagram, but with numbered steps | C4 dynamic | `c4-diagrams` |
| What are the states of one thing over its life? | State diagram, plain PlantUML | neither |
| What does the user see and click? | User flow or wireframe | neither |

Default when the request is vague, for example "diagram this repo" or "document the
architecture":

1. System context diagram.
2. Container diagram.
3. One sequence diagram for the most important scenario.

That set answers most questions. Add a component diagram only for a container that is
genuinely complex. Stop there unless asked for more.

---

## 2. Build the model once, before any diagram

Every diagram is a view over one shared model. This is what makes the diagrams consistent
with each other.

Create or update `docs/architecture/model.md` with a single element table: alias, type,
name, technology, one-sentence description, and whether it is inside the boundary. The
`c4-diagrams` skill describes the table in detail.

Three rules follow from this, and they apply to every diagram:

1. **One alias per real thing.** The same element keeps the same alias, name and description
   in every diagram, static or sequence.
2. **One scope per diagram.** A diagram covers exactly one system, or one container, or one
   scenario. Never two.
3. **One level per diagram.** Do not put a component next to a software system as if they
   were the same kind of thing.

If the model table already exists, read it before drawing anything and extend it rather
than replacing it.

### The density budget

A correct diagram can still be unreadable. The most common failure is not a wrong box, it is
too many words in every box. These are numbers, not advice:

- Element description: 10 words maximum.
- Relationship label on a C4 diagram: 5 words maximum.
- Message label on a sequence diagram: 8 words maximum.
- Technology: 3 words maximum.

A development-only concern, a future plan or a migration path is a second scope. It gets its
own diagram, never an extra box on the main one.

### About the tooling, stated accurately

PlantUML has no built-in C4 diagram type. `Person(...)` and `Container(...)` are
preprocessor macros from C4-PlantUML, vendored into PlantUML's standard library and shipped
inside `plantuml.jar`. They expand into ordinary PlantUML shapes. The practical effect is
that C4 works offline with no extra install. Do not describe it as native syntax.

---

## 3. Where the files go

```
docs/architecture/
  model.md                                  the shared element table
  _style.puml                               the shared house style, included by every diagram
  adr/0001-use-a-bff-for-the-vendor-call.md decisions and their reasons
  c4-<system>-context.puml
  c4-<system>-container.puml
  c4-<system>-component-<container>.puml
  seq-<system>-<scenario>.puml
  rendered/                                 generated SVG, not hand-edited
```

The name after `@startuml` matches the file name without the extension. Keep both
kebab-case.

### The house style, in one file

Every diagram includes `_style.puml`, directly after its C4 include. One file means every
diagram in the repository looks the same, and a change to the look is one edit instead of
twenty. Never put a `skinparam` line in an individual diagram.

```plantuml
' _style.puml — include it AFTER the C4 include, because it calls C4 macros.
' The page is light grey and the boundary card is white. On a white page a white
' boundary is invisible, which is the most common readability complaint.

skinparam backgroundColor #EEF1F5
skinparam shadowing false

UpdateBoundaryStyle($bgColor="#FFFFFF", $borderColor="#7A869A", $fontColor="#42526E")
```

The include path is relative to the diagram file, so keep every diagram beside
`_style.puml`.

---

## 4. Render every diagram before delivering

A diagram that has not been rendered has not been checked. **SVG is the default output.**

```bash
java -jar plantuml.jar -tsvg -nometadata -o rendered docs/architecture/*.puml
```

SVG stays sharp at any zoom, keeps the text as real text, and produces a readable diff in
git. `-nometadata` strips the embedded source, which keeps that diff clean. Render PNG as
well only when the destination cannot display SVG. If your own review tool cannot open an
SVG, render a PNG for review only and still deliver the SVG.

If PlantUML reports `Dot executable does not exist`, Graphviz is missing. Add
`!pragma layout smetana` as the first line after `@startuml` in each static C4 file.
Sequence diagrams do not need Graphviz.

After rendering, look at the image. Fix cut-off labels, lines crossing through boxes, and
any flow that does not read left to right.

---

## 5. Asking and clarifying

Ask a question only when the answer changes the shape of the diagram. Batch the questions
into one message and ask at most three. Never ask about colours, tools or file names.

Before asking, look for the answer yourself. `docker-compose.yml`, Kubernetes manifests,
`package.json` workspaces, CI pipelines, route files and existing README files answer most
structural questions directly.

If you cannot ask, or nobody answers, choose the most likely reading. Write the assumptions
as `' ASSUMPTION:` comments at the top of the `.puml` file, and repeat them in your reply.

---

## 6. Vocabulary

People mix up architecture terms constantly, and unclear vocabulary produces an unclear
diagram. When a term is used incorrectly:

1. Say the correct term once, in one short sentence, with the test question that settles it.
2. Carry on drawing.
3. Do not correct the same term twice in one conversation. Use the correct term in your own
   output and let the diagram carry the meaning.

The most common one, and the test that settles it: **a container is separately deployable, a
component is not.** A microservice is a container. A shared library is a component.

The `c4-diagrams` and `sequence-diagrams` skills each carry a full table of the common
misunderstandings and the exact sentence to say.

---

## 7. Reviewing an existing diagram

When asked to check or improve a diagram rather than draw one, review in this order:

1. **Scope.** Is there exactly one scope and one level? This is where most diagrams fail.
2. **Boundary.** Is anything external drawn with internals? Is anything of ours drawn as
   external?
3. **Consistency.** Does every element match the model table, and the other diagrams?
4. **Density.** Is any description over 10 words, any relationship label over 5? Has a
   development-only or future-plan box crept onto a diagram about the system as it is?
5. **Labels.** Does every line have a specific verb phrase, and a protocol when it crosses a
   process? Is every element typed and described? Does every container and component state
   its technology?
6. **Readability.** Title, legend, element count, left-to-right flow. Is `_style.puml`
   included, and is the output SVG?

Report the findings in that order, most important first, and offer the corrected `.puml`.
