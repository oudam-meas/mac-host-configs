---
name: "c4-svg-diagrams"
description: "Draw C4 diagrams as clean, hand-placed SVG, inline in chat or as standalone .svg files, in one fixed house style. Use instead of c4-diagrams when OM wants this look rather than PlantUML."
---

# C4 diagrams as hand-placed SVG

This skill draws C4 diagrams (context, container, component, deployment) as plain SVG. There is no library and no layout engine. Every box and arrow is placed by hand. That is why the result is clean, and why the rules below are strict.

**Modelling rules come from `c4-diagrams`.** The model table, the four abstractions, one scope per diagram, and the density budget all apply unchanged. This skill only decides how the diagram looks and how it is written.

**When to use which:**

- This skill: diagrams shown in chat, interview practice, study notes, artifact pages, and downloadable .svg files.
- `c4-diagrams` (PlantUML): docs-as-code in a repository, where automatic layout and text diffs matter more than the look.

---

## 1. Before drawing

1. Read the model table (`docs/architecture/model.md`) if it exists. Use the same names and descriptions.
2. Decide the one scope and the one level.
3. For a context diagram, ask two questions per capability:
   - Does it need an external party? If yes, that party is a box now. Does it call us back? If yes, add that arrow too.
   - Does it need stored data? The store lives inside our system, so it appears only at Level 2.
4. Count the boxes. At most 4 boxes per row and about 10 per diagram. If there are more, split the diagram into slices and say what is not shown in the legend.

---

## 2. Output

The element markup is the same everywhere. Only the styling differs.

**Mode A: inline in chat (claude.ai visual tool).**

- Call `read_me` with `modules: ["diagram"]` once per conversation, silently, before the first `show_widget`.
- Use the built-in theme classes (`box`, `th`, `ts`, `arr`, `c-purple`, `c-teal`). They handle light and dark mode.
- Do not add a `<style>` block.
- One SVG per `show_widget` call. Put all explanation in the reply text, never inside the SVG.

**Mode B: standalone .svg file** (download, artifact page, opening on OM's computer).

- Use the same markup, and add the style block from section 8 right after `<defs>`.
- Save it as `<system>-<level>.svg`, for example `notification-context.svg`.
- For import into draw.io or Figma, some importers ignore CSS classes. In that case, also write the light-mode colours as `fill` and `stroke` attributes on each shape.

### In Claude Code, always Mode B

A terminal cannot display an SVG, and `read_me` and `show_widget` are claude.ai tools that
do not exist here. So in Claude Code there is one mode: write the `.svg` file, with the
style block. A file with no style block has no colours outside the chat theme.

- Write it beside the other diagrams for that system, named to match them, for example
  `c4-notification-context.svg`.
- Explanation goes in your reply, never inside the SVG.
- To put it in front of OM: `open -a "Google Chrome" <file>.svg`, or inline the same markup
  in an artifact page.

---

## 3. Canvas

```svg
<svg width="100%" viewBox="0 0 680 H" role="img" xmlns="http://www.w3.org/2000/svg">
<title>C4 [level] diagram for [system]</title>
<desc>One or two sentences: who uses what, and what it depends on.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
...
</svg>
```

- The width is always 680. Never change it, so that text renders at its true size.
- Keep content between x=40 and x=640. No negative coordinates.
- H = the bottom of the lowest element + 20 to 40.
- `role="img"`, `<title>` and `<desc>` are always the first children.

---

## 4. Elements

Every element is a box with three lines: name, type, description.

```svg
<g class="c-purple">
  <rect x="X" y="Y" width="W" height="76" rx="4" stroke-width="0.5"/>
  <text class="th" x="X+W/2" y="Y+20" text-anchor="middle" dominant-baseline="central">Notification API</text>
  <text class="ts" x="X+W/2" y="Y+38" text-anchor="middle" dominant-baseline="central">[Container: Node.js, ECS]</text>
  <text class="ts" x="X+W/2" y="Y+56" text-anchor="middle" dominant-baseline="central">Validates, dedupes, queues</text>
</g>
```

- Height 76 (rows at +20, +38, +56). Use 70 (rows at +18, +35, +52) only to save space, and use it for the whole diagram.
- **Width from the longest line:** `max(name chars × 8, type or description chars × 7) + 24`. Common widths: 140, 170, 176, 180, 200.
- Descriptions: about 27 characters at most in a 200-wide box. If a description is longer, it is doing too much.

**Type line, exact wording:**

| Element | Type line |
|---|---|
| Person | `[Person]` |
| Our software system | `[Software system]` |
| Another team's system | `[Software system]` |
| Third-party system | `[External system]` |
| Container | `[Container: Technology]` |
| Component | `[Component: Technology]` |

**Colour means one thing each:**

| Style | Meaning | Markup |
|---|---|---|
| Purple | In scope: our system (L1), our containers (L2), our components (L3) | `<g class="c-purple">` |
| Grey | Everything outside the scope | `<g>` with `<rect class="box">` |
| Teal | People | `<g class="c-teal">` |
| Dashed rectangle | System boundary (L2, L3), or a grouping only | `<rect ... fill="none" stroke="var(--text-secondary)" stroke-width="0.5" stroke-dasharray="4 4"/>` |
| Coral arrow | One highlighted arrow, explained in the legend | `stroke="#D85A30" stroke-width="1.5"` |

Never add another colour. Never put a `c-*` class on a nested `<g>`: it must sit on the group that directly holds the `rect` and `text`.

**Boundary label:** inside the dashed rectangle, `class="ts"`, at the bottom-left (`x = left + 16`, `y = bottom - 12`), for example `Notification system [Software system]`. For a grouping, put the label at the top-left instead.

---

## 5. Arrows

- **Direction:** from the side that starts the call. A worker that polls a queue points at the queue. A provider that sends a webhook points at us.
- **Label:** `Verb phrase [Technology]`, 5 words at most plus the technology, `class="ts"`. Examples: `Sends requests [HTTPS/JSON]`, `Reads templates [SQL]`, `Polls for jobs [SQS]`.
- **Shape:** a straight `<line>` when the boxes line up. Otherwise an L-shaped `<path d="M x1 y1 L x1 ymid L x2 ymid L x2 y2"/>`. Every path needs `fill="none"`.
- **Class and head:** `class="arr" marker-end="url(#arrow)"`.
- **Gap:** stop the line 4 px before the target box edge, so the head touches without overlapping.
- **Label placement:** in clear space, never on the line.
  - Vertical segment: 8–10 px to the right with `text-anchor="start"`, or to the left with `text-anchor="end"`.
  - Horizontal segment: 12–14 px above the line, centred or anchored at one end.
  - A label to the left with `text-anchor="end"` extends leftwards. Check it does not pass x=40 or hit another label.
- **No arrow crosses a box.** Trace every line against every box before writing it. Reroute with an L-bend if needed.
- Two arrows between the same pair (a call and a callback): draw them as two parallel vertical lines about 70 px apart, one label on each outer side.

---

## 6. Layouts

Use a top-down tier layout. It fits the 680-wide canvas better than left-to-right.

**Context (L1):**

| Tier | y | Contents |
|---|---|---|
| 1 | 40 | Callers and people who start things (left: systems, right: people) |
| 2 | 190 | Our system in the centre (x=230, w=170). Dependencies it reads from on the right (x=500, w=140) |
| 3 | 320 | External providers in a dashed group (x=40, w=600), up to 3 boxes of w=176 at x=60, 252, 444 |
| 4 | 482 | People who receive the result |
| Legend | last | 1–2 lines |

**Container (L2):**

| Tier | y | Contents |
|---|---|---|
| 1 | 30 | Callers (left) and systems we read from (right), outside the boundary |
| Boundary | 135 to 520 | Dashed rectangle x=20, w=640 |
| 2 | 170 | Entry container (API or web app), centred (x=240, w=200) |
| 3 | 300 | Stores and queues: left x=40, centre x=250, right x=460, all w=180 |
| 4 | 420 | Workers or processors, under the queue they read |
| 5 | 560 | External systems called by the workers, outside the boundary |
| Legend | last | Colours, plus `Not shown: ...` for the slices you left out |

---

## 7. Legend

- The last 1–2 lines, `class="ts"`, x=40, `text-anchor="start"`.
- Explain every colour, the dashed rectangle, and any coral arrow. Example: `Purple: our system. Grey: other systems. Teal: people. Dashed: grouping only.`
- On a sliced diagram, add: `Not shown: push and email (same queue + worker shape).`

---

## 8. Standalone style block (Mode B only)

Paste this right after `</defs>`. The colours match the chat theme, so both modes look the same.

```svg
<style>
.t,.ts,.th{font-family:Inter,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.t{font-size:14px;fill:#2C2C2A}.th{font-size:14px;font-weight:500;fill:#2C2C2A}.ts{font-size:12px;fill:#5F5E5A}
.box{fill:#F1EFE8;stroke:#888780}.arr{stroke:#5F5E5A;stroke-width:1.5;fill:none}
.c-purple>rect{fill:#EEEDFE;stroke:#534AB7}.c-purple>.th{fill:#3C3489}.c-purple>.ts{fill:#534AB7}
.c-teal>rect{fill:#E1F5EE;stroke:#0F6E56}.c-teal>.th{fill:#085041}.c-teal>.ts{fill:#0F6E56}
[stroke="var(--text-secondary)"]{stroke:#5F5E5A}
@media (prefers-color-scheme:dark){
.t,.th{fill:#F1EFE8}.ts{fill:#B4B2A9}.box{fill:#2C2C2A;stroke:#888780}.arr{stroke:#B4B2A9}
.c-purple>rect{fill:#3C3489;stroke:#AFA9EC}.c-purple>.th{fill:#CECBF6}.c-purple>.ts{fill:#AFA9EC}
.c-teal>rect{fill:#085041;stroke:#5DCAA5}.c-teal>.th{fill:#9FE1CB}.c-teal>.ts{fill:#5DCAA5}
[stroke="var(--text-secondary)"]{stroke:#B4B2A9}}
</style>
```

In a standalone file, replace `stroke="var(--text-secondary)"` on dashed rectangles with `stroke="#5F5E5A"` if the viewer does not support CSS variables.

---

## 9. Render it and look at it

Three of the checks below cannot be done by reading the markup. Arrows crossing boxes and
labels touching each other are visible only in the picture. So in Claude Code, render every
diagram before delivering it and look at the result.

```bash
rsvg-convert -f png -z 1.5 -b white -o /tmp/check.png <file>.svg
```

`rsvg-convert` comes from the `librsvg` Homebrew package. It reads the classes and the
`<style>` block, so what it draws is what a browser draws. Fix what you see, then render
again.

---

## 10. Self-check before showing or saving

- [ ] viewBox width is 680, and the height fits the lowest element plus 20–40.
- [ ] Every `<text>` has a class (`th` or `ts`). Every text inside a box has `dominant-baseline="central"`.
- [ ] Every box has a name, a type line, and a description within the width.
- [ ] Every arrow has a label with a technology, and points from the caller.
- [ ] No arrow crosses a box. No label touches a line, a box or another label. Checked by
      looking at the rendered picture, not by reading the markup.
- [ ] Boxes in the same row are at least 16 px apart.
- [ ] Colours follow the table in section 4. The legend explains all of them.
- [ ] One scope, one level, about 10 boxes at most. The slices you left out are named in the legend.
- [ ] Names and descriptions match the model table and the other diagrams for the same system.

---

## 11. Reference diagrams

These two diagrams define the house style. Copy their coordinates when the shape of a new diagram is similar.

### Context (L1): notification system

```svg
<svg width="100%" viewBox="0 0 680 610" role="img" xmlns="http://www.w3.org/2000/svg"><title>C4 system context diagram for a notification system</title><desc>Product services and support staff use the notification system. It reads contact details from the customer profile system and sends messages through push, SMS and email providers, which deliver to the customer and send delivery receipts back by webhook.</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<g><rect class="box" x="40" y="40" width="200" height="76" rx="4" stroke-width="0.5"/><text class="th" x="140" y="60" text-anchor="middle" dominant-baseline="central">Product services</text><text class="ts" x="140" y="78" text-anchor="middle" dominant-baseline="central">[Software system]</text><text class="ts" x="140" y="96" text-anchor="middle" dominant-baseline="central">Orders, payments, campaigns</text></g>
<g class="c-teal"><rect x="440" y="40" width="200" height="76" rx="4" stroke-width="0.5"/><text class="th" x="540" y="60" text-anchor="middle" dominant-baseline="central">Support staff</text><text class="ts" x="540" y="78" text-anchor="middle" dominant-baseline="central">[Person]</text><text class="ts" x="540" y="96" text-anchor="middle" dominant-baseline="central">Manages templates</text></g>
<path d="M140 116 L140 160 L290 160 L290 186" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="148" y="140" text-anchor="start" dominant-baseline="central">Sends requests [HTTPS/JSON]</text>
<path d="M540 116 L540 160 L340 160 L340 186" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="532" y="140" text-anchor="end" dominant-baseline="central">Manages templates [HTTPS]</text>
<g class="c-purple"><rect x="230" y="190" width="170" height="76" rx="4" stroke-width="0.5"/><text class="th" x="315" y="210" text-anchor="middle" dominant-baseline="central">Notification system</text><text class="ts" x="315" y="228" text-anchor="middle" dominant-baseline="central">[Software system]</text><text class="ts" x="315" y="246" text-anchor="middle" dominant-baseline="central">Sends push, SMS, email</text></g>
<g><rect class="box" x="500" y="190" width="140" height="76" rx="4" stroke-width="0.5"/><text class="th" x="570" y="210" text-anchor="middle" dominant-baseline="central">Customer profile</text><text class="ts" x="570" y="228" text-anchor="middle" dominant-baseline="central">[Software system]</text><text class="ts" x="570" y="246" text-anchor="middle" dominant-baseline="central">Contact details</text></g>
<line x1="400" y1="228" x2="496" y2="228" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="448" y="214" text-anchor="middle" dominant-baseline="central">Reads contacts</text>
<text class="ts" x="448" y="244" text-anchor="middle" dominant-baseline="central">[HTTPS]</text>
<line x1="290" y1="266" x2="290" y2="316" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="280" y="292" text-anchor="end" dominant-baseline="central">Sends messages [HTTPS]</text>
<line x1="360" y1="320" x2="360" y2="270" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="370" y="292" text-anchor="start" dominant-baseline="central">Sends receipts [HTTPS webhook]</text>
<rect x="40" y="320" width="600" height="112" rx="4" fill="none" stroke="var(--text-secondary)" stroke-width="0.5" stroke-dasharray="4 4"/>
<text class="ts" x="56" y="336" text-anchor="start" dominant-baseline="central">Delivery providers</text>
<g><rect class="box" x="60" y="350" width="176" height="70" rx="4" stroke-width="0.5"/><text class="th" x="148" y="368" text-anchor="middle" dominant-baseline="central">Push services</text><text class="ts" x="148" y="386" text-anchor="middle" dominant-baseline="central">[External system]</text><text class="ts" x="148" y="404" text-anchor="middle" dominant-baseline="central">APNs and FCM</text></g>
<g><rect class="box" x="252" y="350" width="176" height="70" rx="4" stroke-width="0.5"/><text class="th" x="340" y="368" text-anchor="middle" dominant-baseline="central">SMS provider</text><text class="ts" x="340" y="386" text-anchor="middle" dominant-baseline="central">[External system]</text><text class="ts" x="340" y="404" text-anchor="middle" dominant-baseline="central">e.g. Twilio</text></g>
<g><rect class="box" x="444" y="350" width="176" height="70" rx="4" stroke-width="0.5"/><text class="th" x="532" y="368" text-anchor="middle" dominant-baseline="central">Email provider</text><text class="ts" x="532" y="386" text-anchor="middle" dominant-baseline="central">[External system]</text><text class="ts" x="532" y="404" text-anchor="middle" dominant-baseline="central">e.g. Amazon SES</text></g>
<line x1="315" y1="432" x2="315" y2="478" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="325" y="456" text-anchor="start" dominant-baseline="central">Delivers to phone and inbox</text>
<g class="c-teal"><rect x="230" y="482" width="170" height="76" rx="4" stroke-width="0.5"/><text class="th" x="315" y="502" text-anchor="middle" dominant-baseline="central">Customer</text><text class="ts" x="315" y="520" text-anchor="middle" dominant-baseline="central">[Person]</text><text class="ts" x="315" y="538" text-anchor="middle" dominant-baseline="central">Receives notifications</text></g>
<text class="ts" x="40" y="588" text-anchor="start" dominant-baseline="central">Purple: our system. Grey: other systems. Teal: people. Dashed: grouping only.</text>
</svg>
```

### Container (L2): notification system, SMS slice

```svg
<svg width="100%" viewBox="0 0 680 696" role="img" xmlns="http://www.w3.org/2000/svg"><title>C4 container diagram for the notification system, SMS slice</title><desc>Product services call the Notification API, which reads templates from a PostgreSQL database, reads phone numbers from the customer profile system, writes status to a DynamoDB table and puts SMS jobs on an SQS queue. An SMS worker polls the queue, sends SMS through the SMS provider and updates the status table.</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<g><rect class="box" x="40" y="30" width="190" height="70" rx="4" stroke-width="0.5"/><text class="th" x="135" y="48" text-anchor="middle" dominant-baseline="central">Product services</text><text class="ts" x="135" y="65" text-anchor="middle" dominant-baseline="central">[Software system]</text><text class="ts" x="135" y="82" text-anchor="middle" dominant-baseline="central">Orders, payments, campaigns</text></g>
<g><rect class="box" x="450" y="30" width="190" height="70" rx="4" stroke-width="0.5"/><text class="th" x="545" y="48" text-anchor="middle" dominant-baseline="central">Customer profile</text><text class="ts" x="545" y="65" text-anchor="middle" dominant-baseline="central">[Software system]</text><text class="ts" x="545" y="82" text-anchor="middle" dominant-baseline="central">Phone and email</text></g>
<rect x="20" y="135" width="640" height="385" rx="4" fill="none" stroke="var(--text-secondary)" stroke-width="0.5" stroke-dasharray="4 4"/>
<text class="ts" x="36" y="508" text-anchor="start" dominant-baseline="central">Notification system [Software system]</text>
<path d="M135 100 L135 145 L300 145 L300 166" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="143" y="120" text-anchor="start" dominant-baseline="central">Sends requests [HTTPS/JSON]</text>
<path d="M380 170 L380 145 L545 145 L545 104" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="388" y="120" text-anchor="start" dominant-baseline="central">Reads phone [HTTPS]</text>
<g class="c-purple"><rect x="240" y="170" width="200" height="76" rx="4" stroke-width="0.5"/><text class="th" x="340" y="190" text-anchor="middle" dominant-baseline="central">Notification API</text><text class="ts" x="340" y="208" text-anchor="middle" dominant-baseline="central">[Container: Node.js, ECS]</text><text class="ts" x="340" y="226" text-anchor="middle" dominant-baseline="central">Validates, dedupes, queues</text></g>
<path d="M240 208 L130 208 L130 296" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="232" y="194" text-anchor="end" dominant-baseline="central">Reads templates [SQL]</text>
<path d="M440 208 L550 208 L550 296" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="448" y="194" text-anchor="start" dominant-baseline="central">Writes status [SDK]</text>
<line x1="340" y1="246" x2="340" y2="296" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="348" y="272" text-anchor="start" dominant-baseline="central">Sends SMS jobs [SQS]</text>
<g class="c-purple"><rect x="40" y="300" width="180" height="76" rx="4" stroke-width="0.5"/><text class="th" x="130" y="320" text-anchor="middle" dominant-baseline="central">Template DB</text><text class="ts" x="130" y="338" text-anchor="middle" dominant-baseline="central">[Container: PostgreSQL]</text><text class="ts" x="130" y="356" text-anchor="middle" dominant-baseline="central">Templates, preferences</text></g>
<g class="c-purple"><rect x="250" y="300" width="180" height="76" rx="4" stroke-width="0.5"/><text class="th" x="340" y="320" text-anchor="middle" dominant-baseline="central">SMS queue</text><text class="ts" x="340" y="338" text-anchor="middle" dominant-baseline="central">[Container: Amazon SQS]</text><text class="ts" x="340" y="356" text-anchor="middle" dominant-baseline="central">Jobs + dead-letter queue</text></g>
<g class="c-purple"><rect x="460" y="300" width="180" height="76" rx="4" stroke-width="0.5"/><text class="th" x="550" y="320" text-anchor="middle" dominant-baseline="central">Status table</text><text class="ts" x="550" y="338" text-anchor="middle" dominant-baseline="central">[Container: DynamoDB]</text><text class="ts" x="550" y="356" text-anchor="middle" dominant-baseline="central">Status, idempotency keys</text></g>
<line x1="340" y1="420" x2="340" y2="380" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="348" y="398" text-anchor="start" dominant-baseline="central">Polls for jobs [SQS]</text>
<g class="c-purple"><rect x="250" y="420" width="180" height="76" rx="4" stroke-width="0.5"/><text class="th" x="340" y="440" text-anchor="middle" dominant-baseline="central">SMS worker</text><text class="ts" x="340" y="458" text-anchor="middle" dominant-baseline="central">[Container: Node.js, ECS]</text><text class="ts" x="340" y="476" text-anchor="middle" dominant-baseline="central">Sends, retries, backs off</text></g>
<path d="M430 458 L550 458 L550 380" fill="none" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="438" y="446" text-anchor="start" dominant-baseline="central">Updates status</text>
<line x1="340" y1="496" x2="340" y2="556" class="arr" marker-end="url(#arrow)"/>
<text class="ts" x="348" y="538" text-anchor="start" dominant-baseline="central">Sends SMS [HTTPS]</text>
<g><rect class="box" x="250" y="560" width="180" height="70" rx="4" stroke-width="0.5"/><text class="th" x="340" y="578" text-anchor="middle" dominant-baseline="central">SMS provider</text><text class="ts" x="340" y="595" text-anchor="middle" dominant-baseline="central">[External system]</text><text class="ts" x="340" y="612" text-anchor="middle" dominant-baseline="central">e.g. Twilio</text></g>
<text class="ts" x="40" y="656" text-anchor="start" dominant-baseline="central">Purple: containers inside the system. Grey: other systems. Dashed: system boundary.</text>
<text class="ts" x="40" y="676" text-anchor="start" dominant-baseline="central">Not shown: push and email (same queue + worker shape), admin web app for staff.</text>
</svg>
```