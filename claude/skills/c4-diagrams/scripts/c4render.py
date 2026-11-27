#!/usr/bin/env python3
"""c4render: one YAML spec -> chat SVG, standalone SVG, and draw.io XML.

Usage:
  python3 c4render.py spec.yaml --check            # validate only
  python3 c4render.py spec.yaml --svg-chat out.svg  # SVG with chat theme classes
  python3 c4render.py spec.yaml --svg-file out.svg  # standalone SVG with style block
  python3 c4render.py spec.yaml --drawio out.drawio # native draw.io file
Options can be combined. Validation always runs; errors stop the render.
"""
import argparse, html, math, sys
import yaml

W = 680
CHAR_TH, CHAR_TS = 7.6, 6.5          # px per char: 14px medium, 12px regular
IN_SCOPE = {"system", "container", "component"}
KINDS = IN_SCOPE | {"person", "external"}
GROUPS = {"boundary", "group"}

# ---------- palette (matches the chat theme ramps) ----------
PAL = {
    "purple": dict(fill="#EEEDFE", stroke="#534AB7", title="#3C3489", sub="#534AB7"),
    "teal":   dict(fill="#E1F5EE", stroke="#0F6E56", title="#085041", sub="#0F6E56"),
    "grey":   dict(fill="#F1EFE8", stroke="#888780", title="#2C2C2A", sub="#5F5E5A"),
}
LINE, TEXT_SUB = "#5F5E5A", "#5F5E5A"
CORAL = "#D85A30"

def colour(el):
    if el["kind"] == "person":
        return "teal"
    return "purple" if el["kind"] in IN_SCOPE else "grey"

# ---------- load + defaults ----------
def load(path):
    with open(path) as f:
        spec = yaml.safe_load(f)
    for el in spec.get("elements", []):
        el.setdefault("h", 76)
    for g in spec.get("groups", []):
        g.setdefault("label_pos", "bottom-left" if g["kind"] == "boundary" else "top-left")
    return spec

def rect(o):
    return o["x"], o["y"], o["x"] + o["w"], o["y"] + o["h"]

def seg_hits_rect(p, q, r, pad=1):
    """Axis-aligned segment p-q crosses the interior of rect r?"""
    x0, y0, x1, y1 = r[0] + pad, r[1] + pad, r[2] - pad, r[3] - pad
    (ax, ay), (bx, by) = p, q
    if ax == bx:  # vertical
        lo, hi = sorted((ay, by))
        return x0 < ax < x1 and lo < y1 and hi > y0
    if ay == by:  # horizontal
        lo, hi = sorted((ax, bx))
        return y0 < ay < y1 and lo < x1 and hi > x0
    return False

def text_box(x, y, s, anchor, size=12):
    wdt = len(s) * (CHAR_TS if size == 12 else CHAR_TH)
    x0 = {"start": x, "middle": x - wdt / 2, "end": x - wdt}[anchor]
    return (x0, y - 7, x0 + wdt, y + 7)

def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

# ---------- validation (the self-check, automated) ----------
def validate(spec):
    errs, warns = [], []
    els = {e["id"]: e for e in spec.get("elements", [])}
    if len(els) != len(spec.get("elements", [])):
        errs.append("duplicate element id")
    for e in els.values():
        if e["kind"] not in KINDS:
            errs.append(f"{e['id']}: unknown kind {e['kind']}")
        for k in ("name", "type", "desc", "x", "y", "w"):
            if k not in e:
                errs.append(f"{e['id']}: missing {k}")
        if e["kind"] in {"container", "component"} and ":" not in e.get("type", ""):
            errs.append(f"{e['id']}: type must name a technology, e.g. 'Container: Node.js'")
        need = max(len(e.get("name", "")) * CHAR_TH, len(e.get("type", "")) * CHAR_TS,
                   len(e.get("desc", "")) * CHAR_TS) + 12
        if need > e.get("w", 0):
            warns.append(f"{e['id']}: text may overflow (needs ~{need:.0f}px, box {e.get('w')}px)")
        x0, y0, x1, y1 = rect(e)
        if x0 < 40 or x1 > 640:
            errs.append(f"{e['id']}: outside safe area x=40..640")
        if len(e.get("desc", "").split()) > 10:
            errs.append(f"{e['id']}: description over 10 words")
    ids = list(els)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            ra, rb = rect(els[a]), rect(els[b])
            gap = (rb[0] - ra[2], ra[0] - rb[2], rb[1] - ra[3], ra[1] - rb[3])
            if overlap(ra, rb):
                errs.append(f"{a} overlaps {b}")
            elif max(gap) < 12 and max(gap[:2]) < 12 and max(gap[2:]) < 12:
                warns.append(f"{a} and {b} are closer than 12px")
    labels = []
    for r in spec.get("relationships", []):
        rid = f"{r['from']}->{r['to']}"
        for k in ("from", "to"):
            if r[k] not in els:
                errs.append(f"{rid}: unknown element {r[k]}")
        if not r.get("label") or not r.get("tech"):
            errs.append(f"{rid}: every arrow needs a label and a technology")
        if len(r.get("label", "").split()) > 5:
            errs.append(f"{rid}: label over 5 words")
        pts = r.get("path", [])
        if len(pts) < 2:
            errs.append(f"{rid}: path needs at least 2 points")
            continue
        for p, q in zip(pts, pts[1:]):
            if p[0] != q[0] and p[1] != q[1]:
                errs.append(f"{rid}: segment {p}->{q} is diagonal; use L-bends")
            for eid, e in els.items():
                if eid in (r["from"], r["to"]):
                    continue
                if seg_hits_rect(p, q, rect(e)):
                    errs.append(f"{rid}: crosses box {eid}")
        for (lx, ly, anchor, s) in label_lines(r):
            labels.append((rid, text_box(lx, ly, s, anchor)))
    # labels vs lines: no arrow may run through any label (its own included)
    segs = []
    for r in spec.get("relationships", []):
        pts = r.get("path", [])
        segs += [(f"{r['from']}->{r['to']}", p, q) for p, q in zip(pts, pts[1:])]
    for g in spec.get("groups", []):  # dashed boundary edges count as lines too
        x0, y0, x1, y1 = rect(g)
        segs += [(f"boundary {g['id']}", a, b) for a, b in
                 (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1)))]
    for rid, tb in labels:
        for sid, p, q in segs:
            if seg_hits_rect(p, q, tb, pad=-1):
                errs.append(f"{rid}: label is crossed by {sid}")
    # labels vs boxes and vs each other
    boxes = [(eid, rect(e)) for eid, e in els.items()]
    for rid, tb in labels:
        for eid, rb in boxes:
            if overlap(tb, rb):
                warns.append(f"{rid}: label overlaps box {eid}")
    for i, (ra, ta) in enumerate(labels):
        for rb, tb in labels[i + 1:]:
            if ra != rb and overlap(ta, tb):
                warns.append(f"labels of {ra} and {rb} overlap")
    return errs, warns

def label_lines(r):
    """Return [(x, y, anchor, text)] for a relationship label."""
    x, y = r["label_at"]
    anchor = r.get("anchor", "start")
    if r.get("tech_below"):  # label above the line, tech below it
        return [(x, y, anchor, r["label"]), (x, y + r.get("tech_gap", 30), anchor, f"[{r['tech']}]")]
    if r.get("two_lines"):
        return [(x, y, anchor, r["label"]), (x, y + 16, anchor, f"[{r['tech']}]")]
    return [(x, y, anchor, f"{r['label']} [{r['tech']}]")]

# ---------- SVG ----------
STYLE_BLOCK = """<style>
.t,.ts,.th{font-family:Inter,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.t{font-size:14px;fill:#2C2C2A}.th{font-size:14px;font-weight:500;fill:#2C2C2A}.ts{font-size:12px;fill:#5F5E5A}
.box{fill:#F1EFE8;stroke:#888780}.arr{stroke:#5F5E5A;stroke-width:1.5;fill:none}
.c-purple>rect{fill:#EEEDFE;stroke:#534AB7}.c-purple>.th{fill:#3C3489}.c-purple>.ts{fill:#534AB7}
.c-teal>rect{fill:#E1F5EE;stroke:#0F6E56}.c-teal>.th{fill:#085041}.c-teal>.ts{fill:#0F6E56}
.dash{stroke:#5F5E5A}
@media (prefers-color-scheme:dark){
.t,.th{fill:#F1EFE8}.ts{fill:#B4B2A9}.box{fill:#2C2C2A;stroke:#888780}.arr{stroke:#B4B2A9}
.c-purple>rect{fill:#3C3489;stroke:#AFA9EC}.c-purple>.th{fill:#CECBF6}.c-purple>.ts{fill:#AFA9EC}
.c-teal>rect{fill:#085041;stroke:#5DCAA5}.c-teal>.th{fill:#9FE1CB}.c-teal>.ts{fill:#5DCAA5}
.dash{stroke:#B4B2A9}}
</style>"""

MARKER = ('<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" '
          'markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" '
          'stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" '
          'stroke-linejoin="round"/></marker></defs>')

def esc(s):
    return html.escape(str(s), quote=True)

def txt(cls, x, y, s, anchor="middle"):
    return (f'<text class="{cls}" x="{x:g}" y="{y:g}" text-anchor="{anchor}" '
            f'dominant-baseline="central">{esc(s)}</text>')

def height(spec):
    bottoms = [e["y"] + e["h"] for e in spec["elements"]]
    bottoms += [g["y"] + g["h"] for g in spec.get("groups", [])]
    base = max(bottoms) + 34
    return base + 20 * len(spec.get("legend", [])) + 14

def svg(spec, mode):
    H = height(spec)
    d = spec["diagram"]
    out = [f'<svg width="100%" viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg">',
           f'<title>{esc(d["title"])}</title><desc>{esc(d.get("desc", d["title"]))}</desc>', MARKER]
    if mode == "file":
        out.append(STYLE_BLOCK)
    dash_stroke = 'class="dash"' if mode == "file" else 'stroke="var(--text-secondary)"'
    for g in spec.get("groups", []):
        x0, y0, x1, y1 = rect(g)
        out.append(f'<rect x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" height="{g["h"]}" rx="4" '
                   f'fill="none" {dash_stroke} stroke-width="0.5" stroke-dasharray="4 4"/>')
        pos = g["label_pos"]
        ly = y1 - 12 if pos.startswith("bottom") else y0 + 16
        lx, anc = (x0 + 16, "start") if pos.endswith("left") else (x1 - 16, "end")
        out.append(txt("ts", lx, ly, g["label"], anc))
    for e in spec["elements"]:
        c = colour(e)
        cx = e["x"] + e["w"] / 2
        rows = (20, 38, 56) if e["h"] >= 76 else (18, 35, 52)
        head = f'<g class="c-{c}">' if c != "grey" else "<g>"
        rcls = "" if c != "grey" else ' class="box"'
        out.append(f'{head}<rect{rcls} x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" '
                   f'rx="4" stroke-width="0.5"/>'
                   + txt("th", cx, e["y"] + rows[0], e["name"])
                   + txt("ts", cx, e["y"] + rows[1], f'[{e["type"]}]')
                   + txt("ts", cx, e["y"] + rows[2], e["desc"]) + "</g>")
    for r in spec.get("relationships", []):
        pts = r["path"]
        hl = f' stroke="{CORAL}" stroke-width="1.5"' if r.get("highlight") else ""
        if len(pts) == 2:
            (a, b), (c_, d_) = pts
            out.append(f'<line x1="{a}" y1="{b}" x2="{c_}" y2="{d_}" class="arr"{hl} marker-end="url(#arrow)"/>')
        else:
            dd = "M" + " L".join(f"{x} {y}" for x, y in pts)
            out.append(f'<path d="{dd}" fill="none" class="arr"{hl} marker-end="url(#arrow)"/>')
        for (lx, ly, anc, s) in label_lines(r):
            out.append(txt("ts", lx, ly, s, anc))
    ly = max([e["y"] + e["h"] for e in spec["elements"]] +
             [g["y"] + g["h"] for g in spec.get("groups", [])]) + 34
    for line in spec.get("legend", []):
        out.append(txt("ts", 40, ly, line, "start"))
        ly += 20
    out.append("</svg>")
    return "\n".join(out)

# ---------- draw.io ----------
def attach(e, p):
    """Relative (0..1) point on the edge of element e nearest to point p."""
    x0, y0, x1, y1 = rect(e)
    px, py = min(max(p[0], x0), x1), min(max(p[1], y0), y1)
    dists = {"l": abs(px - x0), "r": abs(px - x1), "t": abs(py - y0), "b": abs(py - y1)}
    side = min(dists, key=dists.get)
    if side == "l": px = x0
    if side == "r": px = x1
    if side == "t": py = y0
    if side == "b": py = y1
    return (px - x0) / e["w"], (py - y0) / e["h"]

def polyline_mid(pts):
    segs = [(p, q, math.dist(p, q)) for p, q in zip(pts, pts[1:])]
    half = sum(s[2] for s in segs) / 2
    for p, q, L in segs:
        if half <= L and L > 0:
            t = half / L
            return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
        half -= L
    return pts[-1]

C4_PAL = {  # draw.io's own C4 library colours (--drawio-palette c4)
    "person": dict(fill="#083F75", stroke="#06315C", font="#ffffff"),
    "system": dict(fill="#1061B0", stroke="#0D5091", font="#ffffff"),
    "container": dict(fill="#23A2D9", stroke="#0E7DAD", font="#ffffff"),
    "component": dict(fill="#63BEF2", stroke="#2086C9", font="#ffffff"),
    "external": dict(fill="#8C8496", stroke="#736782", font="#ffffff"),
}
C4_TYPE = {"person": "Person", "system": "Software System", "container": "Container",
           "component": "Component", "external": "Software System"}

def c4_parts(e):
    """Split the spec type line into draw.io's c4Type and c4Technology."""
    t = e["type"]
    if ":" in t:
        kind, tech = t.split(":", 1)
        return kind.strip(), tech.strip()
    return t, ""

def drawio(spec, palette="house"):
    """Native draw.io C4 objects: UserObjects with c4* fields and placeholder labels."""
    els = {e["id"]: e for e in spec["elements"]}
    q = lambda s: html.escape(str(s), quote=True)
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    for g in spec.get("groups", []):
        pos = g["label_pos"]
        va = "bottom" if pos.startswith("bottom") else "top"
        al = "left" if pos.endswith("left") else "right"
        name, _, kind = g["label"].partition(" [")
        kind = kind.rstrip("]") or "Boundary"
        label = "<font style=\"font-size: 14px\"><b>%c4Name%</b></font><div>[%c4Application%]</div>"
        style = (f"rounded=1;fontSize=11;whiteSpace=wrap;html=1;dashed=1;dashPattern=8 4;arcSize=20;"
                 f"absoluteArcSize=1;fillColor=none;strokeColor=#666666;fontColor=#333333;"
                 f"labelBackgroundColor=none;align={al};verticalAlign={va};spacing=10;metaEdit=1;"
                 f"rotatable=0;perimeter=rectanglePerimeter;allowArrows=0;connectable=0;expand=0;"
                 f"recursiveResize=0;pointerEvents=0;")
        cells.append(f'<UserObject label="{q(label)}" placeholders="1" c4Name="{q(name)}" '
                     f'c4Type="{"SystemScopeBoundary" if g["kind"] == "boundary" else "Group"}" '
                     f'c4Application="{q(kind)}" id="{q(g["id"])}"><mxCell style="{style}" '
                     f'vertex="1" parent="1"><mxGeometry x="{g["x"]}" y="{g["y"]}" width="{g["w"]}" '
                     f'height="{g["h"]}" as="geometry"/></mxCell></UserObject>')
    for e in spec["elements"]:
        kind, tech = c4_parts(e)
        if palette == "c4":
            p = C4_PAL[e["kind"]]; fill, stroke, font, sub = p["fill"], p["stroke"], p["font"], p["font"]
        else:
            p = PAL[colour(e)]; fill, stroke, font, sub = p["fill"], p["stroke"], p["title"], p["sub"]
        tline = "[%c4Type%: %c4Technology%]" if tech else "[%c4Type%]"
        label = (f"<font style=\"font-size: 14px\"><b>%c4Name%</b></font>"
                 f"<div><font style=\"font-size: 12px\" color=\"{sub}\">{tline}</font></div>"
                 f"<div><font style=\"font-size: 12px\" color=\"{sub}\">%c4Description%</font></div>")
        shape = ""
        if e.get("shape") == "db":
            shape = "shape=cylinder3;size=12;boundedLbl=1;backgroundOutline=1;"
        style = (f"{shape}rounded=1;arcSize=8;absoluteArcSize=1;whiteSpace=wrap;html=1;fontSize=14;"
                 f"labelBackgroundColor=none;fillColor={fill};strokeColor={stroke};fontColor={font};"
                 f"align=center;metaEdit=1;")
        cells.append(f'<UserObject label="{q(label)}" placeholders="1" c4Name="{q(e["name"])}" '
                     f'c4Type="{q(kind)}" c4Technology="{q(tech)}" c4Description="{q(e["desc"])}" '
                     f'id="{q(e["id"])}"><mxCell style="{style}" vertex="1" parent="1">'
                     f'<mxGeometry x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" '
                     f'as="geometry"/></mxCell></UserObject>')
    for i, r in enumerate(spec.get("relationships", [])):
        src, tgt = els[r["from"]], els[r["to"]]
        pts = r["path"]
        ex, ey = attach(src, pts[0])
        nx, ny = attach(tgt, pts[-1])
        colour_ = CORAL if r.get("highlight") else ("#828282" if palette == "c4" else LINE)
        # place the attached label where the spec puts it: offset from the path midpoint
        boxes = [text_box(lx, ly, s, anc) for (lx, ly, anc, s) in label_lines(r)]
        cx = (min(b[0] for b in boxes) + max(b[2] for b in boxes)) / 2
        cy = (min(b[1] for b in boxes) + max(b[3] for b in boxes)) / 2
        mx, my = polyline_mid(pts)
        align = {"start": "left", "middle": "center", "end": "right"}[r.get("anchor", "start")]
        if r.get("two_lines") or r.get("tech_below"):
            label = (f"<div style=\"text-align: {align}\">%c4Description%</div>"
                     f"<div style=\"text-align: {align}\">[%c4Technology%]</div>")
        else:
            label = "%c4Description% [%c4Technology%]"
        style = (f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=open;endFill=0;endSize=8;"
                 f"strokeColor={colour_};strokeWidth=1.5;fontSize=12;fontColor={TEXT_SUB};"
                 f"labelBackgroundColor=none;metaEdit=1;exitX={ex:.4f};exitY={ey:.4f};exitDx=0;exitDy=0;"
                 f"exitPerimeter=0;entryX={nx:.4f};entryY={ny:.4f};entryDx=0;entryDy=0;entryPerimeter=0;")
        way = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts[1:-1])
        cells.append(f'<UserObject label="{q(label)}" placeholders="1" c4Type="Relationship" '
                     f'c4Description="{q(r["label"])}" c4Technology="{q(r["tech"])}" id="rel{i}">'
                     f'<mxCell style="{style}" edge="1" parent="1" source="{q(r["from"])}" '
                     f'target="{q(r["to"])}"><mxGeometry relative="1" as="geometry">'
                     f'<mxPoint x="{cx - mx:.0f}" y="{cy - my:.0f}" as="offset"/>'
                     f'<Array as="points">{way}</Array></mxGeometry></mxCell></UserObject>')
    ly = max([e["y"] + e["h"] for e in spec["elements"]] +
             [g["y"] + g["h"] for g in spec.get("groups", [])]) + 34
    for k, line in enumerate(spec.get("legend", [])):
        cells.append(f'<mxCell id="legend{k}" value="{q(line)}" style="text;html=1;align=left;'
                     f'verticalAlign=middle;fontSize=12;fontColor={TEXT_SUB};" vertex="1" parent="1">'
                     f'<mxGeometry x="40" y="{ly - 10}" width="600" height="20" as="geometry"/></mxCell>')
        ly += 20
    d = spec["diagram"]
    return ('<mxfile host="c4render"><diagram id="{0}" name="{1}"><mxGraphModel dx="0" dy="0" grid="0" '
            'gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" '
            'pageScale="1" pageWidth="{2}" pageHeight="{3}" math="0" shadow="0"><root>{4}</root>'
            '</mxGraphModel></diagram></mxfile>').format(
                q(d["id"]), q(d["title"]), W, height(spec), "".join(cells))

# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--svg-chat")
    ap.add_argument("--svg-file")
    ap.add_argument("--drawio")
    ap.add_argument("--drawio-palette", choices=["house", "c4"], default="house")
    a = ap.parse_args()
    spec = load(a.spec)
    errs, warns = validate(spec)
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    if errs:
        sys.exit(1)
    print(f"OK: {len(spec['elements'])} elements, {len(spec.get('relationships', []))} relationships")
    if a.svg_chat:
        open(a.svg_chat, "w").write(svg(spec, "chat"))
    if a.svg_file:
        open(a.svg_file, "w").write(svg(spec, "file"))
    if a.drawio:
        open(a.drawio, "w").write(drawio(spec, a.drawio_palette))

if __name__ == "__main__":
    main()
