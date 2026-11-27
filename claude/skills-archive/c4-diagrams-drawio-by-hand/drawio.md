# Writing a C4 diagram as a draw.io file

How to write the diagram. What it should say is Steps 1 to 5 of `SKILL.md`. Read that
first, every time.

---

## 1. The .drawio file is the source

A `.drawio` file is opened and edited by a person in the draw.io app. Everything else is
made from it.

- **The `.drawio` is the source. The SVG is an export.** Never hand-edit an exported SVG,
  and never keep a second source for the same scope.
- Before editing a `.drawio`, read the file as it is on disk right now. It may have been
  moved, relabelled or extended in the app since you last saw it.
- When you edit, keep every `id` and every coordinate you were not asked to change.

## 2. Where the files go

```
docs/architecture/
  model.md                                  the shared element table
  c4-<system>-context.drawio                the source
  c4-<system>-container.drawio
  c4-<system>-component-<container>.drawio
  c4-<system>-container.csv                 optional, the text the layout was generated from
  rendered/                                 exported SVG for markdown, never hand-edited
```

The look comes from draw.io's own C4 shape library, copied into each file as style strings.
That is repetition, and it is the price of a file a person can open and edit with no include
path to resolve.

## 3. The file skeleton

```xml
<mxfile host="Electron" type="device" compressed="false">
  <diagram id="c4-container" name="Container">
    <mxGraphModel dx="1800" dy="1000" grid="1" gridSize="10" guides="1" tooltips="1"
        connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1920"
        pageHeight="1080" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <!-- elements go here, every one with parent="1" -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

`compressed="false"` matters. Without it draw.io may save the diagram as one long base64
line, which no longer diffs and which you can no longer read. If a file ever comes back as a
single unreadable line, this attribute is missing.

One diagram per file. draw.io supports tabs, and a second `<diagram>` element would be a
second scope in one file, which breaks the one-scope rule.

## 4. Element ids are the model aliases

```xml
<object id="api" ... >
```

Use the alias from `model.md` as the `id`. draw.io keeps ids across saves, so a diff stays
readable and the diagram stays tied to the model table. Edge ids are `r1`, `r2`, `r3` in
flow order.

## 5. The shapes

Every element is an `<object>` wrapping an `<mxCell>`. The `<object>` carries the C4 data,
the `<mxCell>` carries the style and the geometry. `placeholders="1"` is what makes
`%c4Name%` in the label resolve to the `c4Name` attribute, and it is what makes the
**Edit Data** dialog in draw.io show named fields instead of raw HTML. Leave it on.

These style strings are draw.io's own C4 library with one change: **the font sizes are
larger and the boxes are wider**. The sidebar defaults are sized for a dense canvas, and an
architecture diagram is usually read at page width or on a shared screen, where 11px body
text is too small. Colours, shapes and data attributes are untouched.

That change has one consequence. A shape dragged from the draw.io sidebar arrives with the
small defaults. Copy an existing box on the canvas instead, then edit its data.

| Element | `c4Type` | Size | Style |
|---|---|---|---|
| Person | `Person` | 260×230 | `html=1;fontSize=14;dashed=0;whiteSpace=wrap;fillColor=#083F75;strokeColor=#06315C;fontColor=#ffffff;shape=mxgraph.c4.person2;align=center;metaEdit=1;PTSP` |
| External person | `Person` | 260×230 | same, with `fillColor=#6C6477;strokeColor=#4D4D4D` |
| Software system | `Software System` | 320×180 | `rounded=1;whiteSpace=wrap;html=1;fontSize=14;labelBackgroundColor=none;fillColor=#1061B0;fontColor=#ffffff;align=center;arcSize=10;strokeColor=#0D5091;metaEdit=1;resizable=0;PTS` |
| External software system | `Software System` | 320×180 | same, with `fillColor=#8C8496;strokeColor=#736782` |
| Container | `Container` | 320×180 | `rounded=1;whiteSpace=wrap;html=1;fontSize=14;labelBackgroundColor=none;fillColor=#23A2D9;fontColor=#ffffff;align=center;arcSize=10;strokeColor=#0E7DAD;metaEdit=1;resizable=0;PTS` |
| Database container | `Container` | 320×180 | `shape=cylinder3;size=15;whiteSpace=wrap;html=1;fontSize=14;boundedLbl=1;rounded=0;labelBackgroundColor=none;fillColor=#23A2D9;fontColor=#ffffff;align=center;strokeColor=#0E7DAD;metaEdit=1;resizable=0;PTS8` |
| Queue container | `Container` | 320×180 | same as database, plus `direction=south` |
| Browser container | `Container` | 320×240 | `shape=mxgraph.c4.webBrowserContainer2;whiteSpace=wrap;html=1;fontSize=14;boundedLbl=1;rounded=0;labelBackgroundColor=none;fillColor=#23A2D9;strokeColor=#118ACD;strokeColor2=#0E7DAD;fontColor=#ffffff;align=center;metaEdit=1;resizable=0;PTS8` |
| Component | `Component` | 320×180 | `rounded=1;whiteSpace=wrap;html=1;fontSize=14;labelBackgroundColor=none;fillColor=#63BEF2;fontColor=#ffffff;align=center;arcSize=6;strokeColor=#2086C9;metaEdit=1;resizable=0;PTS` |
| Boundary | `SystemScopeBoundary` or `ContainerScopeBoundary` | fits children | `rounded=1;fontSize=14;whiteSpace=wrap;html=1;dashed=1;arcSize=20;fillColor=none;strokeColor=#666666;fontColor=#333333;labelBackgroundColor=none;align=left;verticalAlign=bottom;labelBorderColor=none;spacingTop=0;spacing=16;dashPattern=8 4;metaEdit=1;rotatable=0;perimeter=rectanglePerimeter;noLabel=0;labelPadding=0;allowArrows=0;connectable=0;expand=0;recursiveResize=0;editable=1;pointerEvents=0;absoluteArcSize=1;PTS` |
| Title block | `ContainerDiagramTitle` | 700×70 | `text;html=1;fontSize=14;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;rounded=0;metaEdit=1;allowArrows=0;resizable=1;rotatable=0;connectable=0;recursiveResize=0;expand=0;pointerEvents=0;` |
| Relationship | `Relationship` | edge | `endArrow=blockThin;html=1;fontSize=12;fontColor=#404040;strokeWidth=1;endFill=1;strokeColor=#828282;elbow=vertical;metaEdit=1;endSize=14;startSize=14;jumpStyle=arc;jumpSize=16;rounded=0;edgeStyle=orthogonalEdgeStyle;` |

`PTS`, `PTS8` and `PTSP` are connection-point lists, shortened only to keep the table
readable. Write them out in full.

```
PTS   points=[[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0.25,0],[1,0.5,0],[1,0.75,0],[0.75,1,0],[0.5,1,0],[0.25,1,0],[0,0.75,0],[0,0.5,0],[0,0.25,0]];
PTS8  points=[[0.5,0,0],[1,0.25,0],[1,0.5,0],[1,0.75,0],[0.5,1,0],[0,0.75,0],[0,0.5,0],[0,0.25,0]];
PTSP  points=[[0.5,0,0],[1,0.5,0],[1,0.75,0],[0.75,1,0],[0.5,1,0],[0.25,1,0],[0,0.75,0],[0,0.5,0]];resizable=0;
```

### The data attributes and the label

The label is HTML held in an XML attribute, so `<` is written `&lt;` and `"` is written
`&quot;`. Copy a label from `examples/02-container.drawio` rather than typing one.

| Element | Attributes | Label resolves to |
|---|---|---|
| Person, software system | `c4Name`, `c4Type`, `c4Description` | name, `[Type]`, description |
| Container, component | `c4Name`, `c4Type`, `c4Technology`, `c4Description` | name, `[Type: Technology]`, description |
| Boundary | `c4Name`, `c4Type`, `c4Application` | name, `[Software System]` |
| Relationship | `c4Type`, `c4Description`, `c4Technology` | description, `[Technology]` |

Inside the label, the name is `font-size: 20px` bold and the description is
`font-size: 14px`. The `[Type]` line has no size of its own and follows the `fontSize=14`
in the style. A title block uses `font-size: 24px` for its name. Keep these four numbers
the same across every diagram in a folder.

The density budget from Step 4 of `SKILL.md` applies to these fields unchanged: description
10 words, relationship label 5 words, technology 3 words.

## 6. Two ways to lay it out

### A. Let draw.io place the boxes, from CSV

The draw.io CLI reads CSV and runs a layout on it. You write one row per element and no
coordinates at all, which removes the mistake you are most likely to make. Use this for a
first draft, and for any diagram with more than about six boxes.

```bash
drawio -x -f xml -u --layout verticalFlow -o c4-shortener-container.drawio c4-shortener-container.csv
```

`--layout` takes `verticalFlow`, `horizontalFlow`, `verticalTree`, `horizontalTree`,
`radialTree`, `organic`, or a custom ELK array such as
`[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]`. `-u` keeps the XML
uncompressed. The result is an ordinary `.drawio` file, editable in the app, and from that
point it is the source: the CSV is a starting point, not a second source of truth.

The CSV header carries the styles and the edges:

```
# label: %name%
# stylename: shape
# styles: {"person": "<person style>", "container": "<container style>", \
#          "store": "<database style>", "external": "<external system style>"}
# connect: {"from": "refs", "to": "id", "invert": true, "fromlabel": "rel", \
#           "style": "<relationship style>"}
# connect: {"from": "refs2", "to": "id", "invert": true, "fromlabel": "rel2", \
#           "style": "<relationship style>"}
# namespace: c4-
# width: 260
# height: 120
# nodespacing: 60
# levelspacing: 90
# layout: verticalFlow
# ignore: id,refs,refs2,rel,rel2,shape
id,name,shape,refs,rel,refs2,rel2
staff,"<b>Staff</b><br>[Person]<br>Pastes long URLs",person,,,,
web,"<b>Link Web App</b><br>[Container: React]<br>Pastes URLs, shows links",container,staff,Pastes a URL [HTTPS],,
```

Four things that cost a run if you get them wrong:

1. **`label` is a reserved column name**, along with `id`, `tooltip`, `placeholder` and
   `link`. Call the column `name` and write `# label: %name%`.
2. **`"invert": true` is required.** The `refs` column names the element that calls *this*
   row, so without inverting, every arrow points backwards.
3. **One `connect` block per outgoing arrow slot.** A box with two outgoing arrows needs
   `refs`/`rel` and `refs2`/`rel2`. Past three, place that diagram by hand instead.
4. **The layout places boxes, not labels.** Two edge labels can still land on top of each
   other. Export the picture and look.

CSV import has no boundary box. Add the dashed system boundary afterwards, following
section 7.

### B. Place the boxes by hand

For a small diagram, or when you are editing one that already exists, write the coordinates
yourself. These numbers give a left-to-right reading with enough space around each box.

- One horizontal row, centred on **y = 320**. A second row, when a diagram needs one, is
  centred on **y = 640**.
- A 320×180 box sits at `y = centre - 90`. A 260×230 person sits at `y = centre - 115`.
- Columns are **440 apart**: a 320 box and a 120 gap.
- Where a boundary edge falls between two columns, leave **140** instead of 120. The edge
  label needs the room, or it lands on the dashed line.
- Declare left to right: people, user-facing containers, middle containers, data stores,
  external systems. That order also fixes the z-order.
- The title block sits at `x=40, y=40`, and the first row starts 60 below it.

Worked out, for one row: person at `x=40`, boundary edge at `440`, first container at
`x=500`, second at `x=940`, boundary edge at `1320`, external system at `x=1460`.

A row of four or five boxes is wider than the default page. Set `pageWidth="1920"` and
`pageHeight="1080"` on `<mxGraphModel>` so the app does not draw a page break through the
diagram. Export with `--crop`, so the page size never reaches the reader.

## 7. The boundary is a sibling, not a parent

Give the boundary `parent="1"`, the same as everything else, and declare it **before** the
boxes it surrounds so it is drawn behind them. Its geometry is absolute, sized to enclose
its children with **60 padding** on the left, right and top, and **120 at the bottom** for
its own label.

Do not make the containers children of the boundary. draw.io would then treat their
coordinates as relative to it, and one drag in the app moves everything. The palette shape
itself is `connectable=0;expand=0;recursiveResize=0` for the same reason.

## 8. Relationships

```xml
<object placeholders="1" c4Type="Relationship" c4Technology="JSON/HTTPS"
        c4Description="POST /api/quotes" label="..." id="r2">
  <mxCell style="endArrow=blockThin;..." edge="1" parent="1" source="web" target="api">
    <mxGeometry relative="1" as="geometry" />
  </mxCell>
</object>
```

`source` and `target` are element ids, so they are model aliases. Direction is
caller to callee, as always. Declare edges after every box, in flow order.

Leave `<mxGeometry relative="1" as="geometry" />` with no waypoints. draw.io routes the
line. Add waypoints only after looking at the rendered image and finding a line that
crosses a box.

## 9. Title and legend

draw.io has no legend macro, so both are plain text blocks.

- **Title block** at `x=40, y=40`, using the title shape from the table in section 5. Write
  it as `[Containers] Commission Quote App`.
- **Legend** as one or two `text` cells at the bottom left, 14px, in the secondary text
  colour `#5F5E5A`. It explains every colour on the diagram, the dashed boundary, and any
  highlighted arrow. On a sliced diagram it carries the `Not shown:` line as well.

```xml
<mxCell id="legend" value="In blue: containers inside the system. Grey: other systems. Dashed: system boundary."
    style="text;html=1;fontSize=14;fontColor=#5F5E5A;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;"
    vertex="1" parent="1">
  <mxGeometry x="40" y="640" width="900" height="24" as="geometry" />
</mxCell>
```

A legend that lists a colour the diagram does not use is worse than none. Write it last,
from what is actually on the canvas.

## 10. Export before delivering

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg --crop \
  -o docs/architecture/rendered/c4-quote-container.svg \
  docs/architecture/c4-quote-container.drawio
```

SVG because it stays sharp at any zoom, keeps the text as real text, and is what markdown
embeds: `![Container diagram](rendered/c4-quote-container.svg)`. `--crop` trims the page to
the drawing. Add a second pass with `-f png -s 1.5` when you want a picture to look at.

The export runs the full app without a window, so it takes a few seconds and prints the
input and output paths. A silent exit with no output file means the XML did not parse; run
`xmllint --noout <file>` to find where.

Then look at the image. Same three checks: no cut-off label, no line through a box, flow
reads left to right.

## 11. Self-check before delivering

- [ ] `xmllint --noout` passes, and the export produced an SVG.
- [ ] You looked at the exported image.
- [ ] `<mxfile>` has `compressed="false"`, and holds exactly one `<diagram>`.
- [ ] Every `id` is the alias from `model.md`.
- [ ] Every element has `placeholders="1"` and its `c4*` attributes filled in.
- [ ] Styles, sizes and font sizes are copied from the table, not invented, and no box was
      dragged out of the sidebar and left at its small default. No colour is hand-picked.
- [ ] The boundary is `parent="1"`, declared before its children, and no box is a child of
      it.
- [ ] A title block sits at the top left, and a legend at the bottom left naming every
      colour actually used.
- [ ] Everything Step 4 of `SKILL.md` asks for: one scope, one level, every line labelled
      and directed, protocols on cross-process lines, the density budget, under 15 boxes.
- [ ] Edits kept the ids and coordinates you were not asked to change.
- [ ] Assumptions are in your reply. An XML comment inside `<root>` is not part of the
      model, so do not rely on it surviving a save in the app.

## 12. Worked example

`examples/02-container.drawio` is the container diagram from Step 5 of `SKILL.md`, drawn in
draw.io. Same model, same four elements, same three relationships. Copy it and edit the
data attributes rather than writing a file from nothing.
