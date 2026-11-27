# Archived skills

Nothing in this folder is loaded. It sits outside `skills/` on purpose.

| Folder | What it was | Why it is here |
|---|---|---|
| `c4-diagrams-plantuml/` | `c4-diagrams` as it stood on 26 Sep 2026: the C4 model rules plus PlantUML drawing, with `.puml` examples | draw.io became the one C4 format. The model rules live on in the current `c4-diagrams`; only the PlantUML drawing was retired |
| `c4-svg-diagrams/` | C4 as hand-placed SVG, in a fixed house style | The design principles were merged into `c4-diagrams`. The format was retired because draw.io exports SVG for markdown, from a file you can also edit |
| `sequence-diagrams-plantuml/` | Sequence diagrams in C4-PlantUML, with `.puml` examples | One format everywhere. The current `sequence-diagrams` writes Mermaid and lets draw.io convert and lay it out |
| `architecture-diagrams/` | The entry point that picked which diagram to draw | Two skills left, and each says when it applies. The default set for a vague request moved into `c4-diagrams` |
| `c4-diagrams-model-only/` | `c4-diagrams` when it was model rules only, handing the drawing elsewhere | The spec-driven skill absorbed it. The modelling half is now `c4-diagrams/modelling.md` |
| `c4-diagrams-drawio-by-hand/` | `drawio.md`: writing draw.io XML by hand, and the CSV plus `--layout` route | `c4-svg-diagrams` generates the same `.drawio` from a YAML spec, with the arrows attached and a validator. Keep it for reference if you ever need the raw shape styles |

## Careful: these also exist in the claude.ai sync

`skills/synced/` holds copies pulled from claude.ai. A local skill shadows the synced copy
of the same name. Archive the local one and **the synced copy takes over**, usually an
older version of it.

`architecture-diagrams` and `c4-svg-diagrams` are both in that sync. The second one
reappeared the moment the local folder was renamed to `c4-diagrams`. To retire them for
real, remove them in claude.ai. Deleting the synced files here only invites them back.

To bring one back, move the folder into `skills/`. This repository is under git, so the
history has them either way.
