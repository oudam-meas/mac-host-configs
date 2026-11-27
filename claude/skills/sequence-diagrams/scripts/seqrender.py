#!/usr/bin/env python3
"""seqrender: one YAML scenario -> a native draw.io sequence diagram.

Usage:
  python3 seqrender.py scenario.yaml --check             # validate only
  python3 seqrender.py scenario.yaml --drawio out.drawio # native draw.io file
The SVG that markdown embeds is exported from the .drawio by the draw.io CLI.
Validation always runs; errors stop the render.
"""
import argparse, html, sys
import yaml

# ---------- geometry ----------
PAD, TOP = 20, 20
TITLE_H = 34
GAP = 44                 # minimum gap between two header boxes
MAXW, MINW = 150, 104    # header box width
STEP = 40                # vertical distance between messages
SELF_DROP = 26           # a self-message returns this far below where it left
SELF_X = 34              # and loops out this far to the right of its lifeline
NOTE_H = 36
TAB_H = 22               # the "alt" tab on a frame
BAR_W = 10               # activation bar
CHAR_TH, CHAR_TS = 7.6, 6.5   # px per char: 14px medium, 12px regular

IN_SCOPE = {"system", "container", "component"}
KINDS = IN_SCOPE | {"person", "external"}
FRAMES = {"alt", "opt", "loop", "par"}

# ---------- palette (the c4-diagrams house colours) ----------
PAL = {
    "purple": dict(fill="#EEEDFE", stroke="#534AB7", title="#3C3489", sub="#534AB7"),
    "teal":   dict(fill="#E1F5EE", stroke="#0F6E56", title="#085041", sub="#0F6E56"),
    "grey":   dict(fill="#F1EFE8", stroke="#888780", title="#2C2C2A", sub="#5F5E5A"),
}
LINE, TEXT_SUB, BAR_FILL = "#5F5E5A", "#5F5E5A", "#E8E6DF"

def colour(p):
    if p["kind"] == "person":
        return "teal"
    return "purple" if p["kind"] in IN_SCOPE else "grey"


# ---------- load + defaults ----------
def load(path):
    with open(path) as f:
        spec = yaml.safe_load(f)
    for p in spec.get("participants", []):
        p.setdefault("tech", "")
        name_w = len(p.get("name", "")) * CHAR_TH + 26
        p["lines"] = 2 if name_w > MAXW else 1
        p["w"] = int(min(MAXW, max(MINW, name_w, len(p["tech"]) * CHAR_TS + 26)))
        head = 22 + 18 * p["lines"] + (15 if p["tech"] else 0)
        p["hdr"] = head + 56 if p["kind"] == "person" else head
    return spec


def is_note(s):
    return "note" in s


def is_frame(s):
    return "frame" in s


def branches(s):
    return s.get("branches", [])


def walk_messages(steps):
    """Every message in the scenario, in the order it happens."""
    for s in steps:
        if is_note(s):
            continue
        if is_frame(s):
            for br in branches(s):
                yield from walk_messages(br.get("steps", []))
        else:
            yield s


def ids_in(steps):
    out = []
    for s in steps:
        if is_note(s):
            out += s.get("over", [])
        elif is_frame(s):
            for br in branches(s):
                out += ids_in(br.get("steps", []))
        else:
            out += [s.get("from"), s.get("to")]
    return [i for i in out if i]


# ---------- the model table and the C4 spec, read as written ----------
def model_aliases(path):
    """alias -> name, from the pipe table in docs/architecture/model.md."""
    rows = {}
    for line in open(path):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0].startswith("`") and cells[0].endswith("`"):
            rows[cells[0].strip("`")] = cells[2]
    return rows


def c4_pairs(path):
    """The (from, to) pairs of every relationship in a c4render spec."""
    with open(path) as f:
        spec = yaml.safe_load(f)
    return {(r["from"], r["to"]) for r in spec.get("relationships", [])}


# ---------- validation (the self-check, automated) ----------
def validate(spec):
    errs, warns = [], []
    parts = spec.get("participants", [])
    ids = [p.get("id") for p in parts]
    if len(set(ids)) != len(ids):
        errs.append("duplicate participant id")
    for p in parts:
        for k in ("id", "kind", "name"):
            if k not in p:
                errs.append(f"{p.get('id', '?')}: missing {k}")
        if p.get("kind") not in KINDS:
            errs.append(f"{p.get('id')}: unknown kind {p.get('kind')}")
        if len(p.get("tech", "").replace(",", " ").split()) > 2:
            errs.append(f"{p['id']}: technology over 2 words")
    if len(parts) > 8:
        errs.append(f"{len(parts)} participants; 8 is the maximum")
    elif len(parts) > 6:
        warns.append(f"{len(parts)} participants; 6 or fewer reads better")

    steps = spec.get("steps", [])
    used = ids_in(steps)
    for i in set(used):
        if i not in ids:
            errs.append(f"unknown participant {i}")
    for i in ids:
        if i not in used:
            warns.append(f"{i} is declared but never involved")

    order = [i for n, i in enumerate(used) if i not in used[:n] and i in ids]
    if order != [i for i in ids if i in order]:
        warns.append("participants are not in the order they are first involved: "
                     + ", ".join(order))
    for n, p in enumerate(parts):
        if p.get("kind") == "person" and n != 0:
            warns.append(f"{p['id']} is a person, so it belongs leftmost")
        if p.get("kind") == "external" and n != len(parts) - 1:
            warns.append(f"{p['id']} is external, so it belongs rightmost")

    msgs = list(walk_messages(steps))
    for m in msgs:
        mid = f"{m.get('from')}->{m.get('to')}"
        if not m.get("label"):
            errs.append(f"{mid}: every message needs a label, the return included")
        elif len(m["label"].split()) > 8:
            errs.append(f"{mid}: label over 8 words")
    if not any(m.get("return") for m in msgs):
        warns.append("no return arrow: the scenario never says what the caller gets back")

    frames = [s for s in steps if is_frame(s)]
    if len(frames) > 2:
        errs.append(f"{len(frames)} frames; two is the maximum, a third means two scenarios")
    for s in frames:
        if s["frame"] not in FRAMES:
            errs.append(f"unknown frame {s['frame']}; use alt, opt, loop or par")
        if not branches(s):
            errs.append(f"frame {s['frame']}: no branches")
        for br in branches(s):
            if not br.get("when"):
                errs.append(f"frame {s['frame']}: a branch with no condition")
            if any(is_frame(x) for x in br.get("steps", [])):
                errs.append(f"frame {s['frame']}: frames do not nest")
    for s in steps:
        if is_note(s) and len(s.get("over", [])) not in (1, 2):
            errs.append(f"note '{s['note']}': over one or two participants")

    sc = spec.get("scenario", {})
    for k in ("id", "title"):
        if k not in sc:
            errs.append(f"scenario: missing {k}")

    if sc.get("model"):
        try:
            table = model_aliases(sc["model"])
        except OSError as e:
            errs.append(f"model: {e}")
        else:
            for p in parts:
                if p["id"] not in table:
                    errs.append(f"{p['id']} is not in {sc['model']}; add it there first")
                elif table[p["id"]] != p["name"]:
                    errs.append(f"{p['id']}: name is '{p['name']}' here, "
                                f"'{table[p['id']]}' in {sc['model']}")
    else:
        warns.append("no model: the participants are not checked against the model table")

    if sc.get("c4"):
        try:
            pairs = c4_pairs(sc["c4"])
        except OSError as e:
            errs.append(f"c4: {e}")
        else:
            for m in msgs:
                if m.get("return") or m.get("from") == m.get("to"):
                    continue
                if (m["from"], m["to"]) not in pairs:
                    warns.append(f"{m['from']}->{m['to']} is not a relationship in "
                                 f"{sc['c4']}; one of the two diagrams is wrong")
    return errs, warns


# ---------- layout ----------
def place(spec):
    """Centre x of each lifeline, widened where a message label does not fit."""
    parts = spec["participants"]
    cx, x = [], PAD
    for p in parts:
        cx.append(x + p["w"] / 2)
        x += p["w"] + GAP
    index = {p["id"]: n for n, p in enumerate(parts)}
    for m in walk_messages(spec["steps"]):
        i, j = index[m["from"]], index[m["to"]]
        need = len(m["label"]) * CHAR_TS + 30
        lo, hi = min(i, j), max(i, j)
        if lo == hi:                      # a self-message borrows the gap to its right
            if hi + 1 >= len(cx):
                continue
            hi += 1
            need += SELF_X + 20 + parts[hi]["w"] / 2
        short = need - (cx[hi] - cx[lo])
        if short > 0:
            for k in range(hi, len(cx)):
                cx[k] += short
    return cx, index


def layout(spec):
    """Walk the steps once, assigning a y to every message, note and frame."""
    base = TOP + TITLE_H + max(p["hdr"] for p in spec["participants"]) + 20
    state = dict(y=base)
    msgs, notes, frames = [], [], []

    def walk(steps):
        for s in steps:
            if is_note(s):
                notes.append(dict(text=s["note"], over=s["over"], y=state["y"]))
                state["y"] += NOTE_H + 14
            elif is_frame(s):
                top = state["y"]
                state["y"] += TAB_H + 14
                dividers = []
                for n, br in enumerate(branches(s)):
                    if n:
                        dividers.append(dict(y=state["y"], when=br["when"]))
                        state["y"] += 24
                    walk(br.get("steps", []))
                s["bottom_y"] = state["y"] + 4
                frames.append(dict(kind=s["frame"], when=branches(s)[0]["when"],
                                   top=top, bottom=s["bottom_y"], dividers=dividers,
                                   ids=ids_in([s])))
                state["y"] = s["bottom_y"] + 20
            else:
                s["y"] = state["y"]
                s["num"] = len(msgs) + 1
                msgs.append(s)
                state["y"] += SELF_DROP + STEP if s["from"] == s["to"] else STEP

    walk(spec["steps"])
    return msgs, notes, frames, state["y"] + 10


def activations(steps, end_y):
    """A participant is busy from the call it receives until the reply it sends.

    The branches of a frame are alternatives, so each one starts from the state the
    frame was entered in, and only the first branch carries on past the frame.
    """
    bars = []

    def walk(steps, stack):
        for s in steps:
            if is_note(s):
                continue
            if is_frame(s):
                entry, ends = list(stack), []
                for br in branches(s):
                    out = walk(br.get("steps", []), list(entry))
                    for open_bar in out:
                        if open_bar not in entry:
                            bars.append((open_bar[0], open_bar[1], s["bottom_y"]))
                    ends.append([b for b in out if b in entry])
                stack[:] = ends[0]
                continue
            if s["from"] == s["to"]:
                continue
            if s.get("return"):
                for k in range(len(stack) - 1, -1, -1):
                    if stack[k][0] == s["from"]:
                        bars.append((s["from"], stack[k][1], s["y"]))
                        stack.pop(k)
                        break
            else:
                stack.append((s["to"], s["y"]))
        return stack

    bars += [(p, y0, end_y) for p, y0 in walk(steps, [])]
    return [(p, y0, max(y1, y0 + 20)) for p, y0, y1 in bars]


# ---------- draw.io ----------
def q(s):
    return html.escape(str(s), quote=True)


def lifeline_style(p):
    c = PAL[colour(p)]
    actor = "participant=seqActorStick;" if p["kind"] == "person" else ""
    return (f"shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;"
            f"dropTarget=0;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;"
            f"{actor}lifelineMirror=0;lifelineDashed=0;size={p['hdr']};strokeWidth=1.5;rounded=1;"
            f"absoluteArcSize=1;arcSize=8;lifelineColor={c['stroke']};fillColor={c['fill']};"
            f"strokeColor={c['stroke']};fontColor={c['title']};fontSize=14;verticalAlign=bottom;"
            f"spacingBottom=6;align=center;")


def drawio(spec):
    parts = spec["participants"]
    cx, index = place(spec)
    msgs, notes, frames, end_y = layout(spec)
    bars = activations(spec["steps"], end_y)
    sc = spec["scenario"]
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']

    cells.append(f'<mxCell id="title" value="{q(sc["title"])}" style="text;html=1;align=left;'
                 f'verticalAlign=middle;fontSize=14;fontStyle=1;fontColor=#2C2C2A;" vertex="1" '
                 f'parent="1"><mxGeometry x="{PAD}" y="{TOP}" width="560" height="22" '
                 f'as="geometry"/></mxCell>')

    top = TOP + TITLE_H
    for n, p in enumerate(parts):
        label = f'<b>{q(p["name"])}</b>'
        if p["tech"]:
            label += (f'<div><font style="font-size: 11px" color="{PAL[colour(p)]["sub"]}">'
                      f'[{q(p["tech"])}]</font></div>')
        cells.append(f'<mxCell id="{q(p["id"])}" value="{q(label)}" '
                     f'style="{lifeline_style(p)}" vertex="1" parent="1">'
                     f'<mxGeometry x="{cx[n] - p["w"] / 2:.0f}" y="{top}" width="{p["w"]}" '
                     f'height="{end_y - top:.0f}" as="geometry"/></mxCell>')

    # activation bars are children of their lifeline, so they move with it
    bar_of = {}
    for k, (pid, y0, y1) in enumerate(bars):
        p = parts[index[pid]]
        bid = f"bar{k}"
        bar_of.setdefault(pid, []).append((y0, y1, bid, y1 - y0))
        cells.append(f'<mxCell id="{bid}" value="" style="html=1;points=[];'
                     f'perimeter=orthogonalPerimeter;outlineConnect=0;targetShapes=umlLifeline;'
                     f'portConstraint=eastwest;fillColor={BAR_FILL};strokeColor={LINE};" '
                     f'vertex="1" parent="{q(pid)}"><mxGeometry x="{(p["w"] - BAR_W) / 2:.0f}" '
                     f'y="{y0 - top:.0f}" width="{BAR_W}" height="{y1 - y0:.0f}" '
                     f'as="geometry"/></mxCell>')

    def endpoint(pid, y):
        """The activation bar covering this moment, or the lifeline itself."""
        for y0, y1, bid, h in bar_of.get(pid, []):
            if y0 <= y <= y1:
                return bid
        return pid

    for f in frames:
        used = sorted(index[i] for i in set(f["ids"]))
        lo, hi = used[0], used[-1]
        x0 = cx[lo] - parts[lo]["w"] / 2 - 12
        x1 = cx[hi] + parts[hi]["w"] / 2 + 12
        tab_w = max(46, len(f["kind"]) * 8 + 18)
        fid = f'frame{frames.index(f)}'
        cells.append(f'<mxCell id="{fid}" value="{q(f["kind"])}" style="shape=umlFrame;html=1;'
                     f'dashed=1;fixDash=1;dashPattern=6 4;strokeWidth=1;pointerEvents=0;'
                     f'dropTarget=0;fillColor={PAL["grey"]["fill"]};strokeColor={LINE};'
                     f'fontColor={TEXT_SUB};fontSize=12;align=center;verticalAlign=middle;'
                     f'width={tab_w};height={TAB_H};" vertex="1" parent="1">'
                     f'<mxGeometry x="{x0:.0f}" y="{f["top"]:.0f}" width="{x1 - x0:.0f}" '
                     f'height="{f["bottom"] - f["top"]:.0f}" as="geometry"/></mxCell>')
        conds = [(2, f["when"], tab_w + 20)] + [(d["y"] - f["top"] + 3, d["when"], 10)
                                                for d in f["dividers"]]
        for n, (dy, when, dx) in enumerate(conds):
            cells.append(f'<mxCell id="{fid}c{n}" value="[{q(when)}]" style="text;html=1;'
                         f'strokeColor=none;fillColor=none;align=left;verticalAlign=middle;'
                         f'fontSize=12;fontColor={TEXT_SUB};" vertex="1" parent="{fid}">'
                         f'<mxGeometry x="{dx}" y="{dy:.0f}" width="{x1 - x0 - dx - 8:.0f}" '
                         f'height="18" as="geometry"/></mxCell>')
        for n, d in enumerate(f["dividers"]):
            cells.append(f'<mxCell id="{fid}d{n}" value="" style="shape=line;strokeColor={LINE};'
                         f'dashed=1;fixDash=1;dashPattern=6 4;" vertex="1" parent="{fid}">'
                         f'<mxGeometry x="0" y="{d["y"] - f["top"]:.0f}" width="{x1 - x0:.0f}" '
                         f'height="1" as="geometry"/></mxCell>')

    for n, nt in enumerate(notes):
        ends = [index[i] for i in nt["over"]]
        wide = parts[min(ends)]["w"] / 2 if len(ends) == 1 else 0
        x0, x1 = cx[min(ends)] - wide, cx[max(ends)] + wide
        cells.append(f'<mxCell id="note{n}" value="{q(nt["text"])}" style="rounded=0;html=1;'
                     f'whiteSpace=wrap;fontSize=12;fillColor={PAL["grey"]["fill"]};'
                     f'strokeColor={PAL["grey"]["stroke"]};fontColor={TEXT_SUB};" vertex="1" '
                     f'parent="1"><mxGeometry x="{x0:.0f}" y="{nt["y"]:.0f}" '
                     f'width="{max(140, x1 - x0):.0f}" height="{NOTE_H}" as="geometry"/></mxCell>')

    for m in msgs:
        i, j = index[m["from"]], index[m["to"]]
        src = endpoint(m["from"], m["y"])
        style = ("html=1;verticalAlign=bottom;endArrow=block;endFill=1;endSize=7;rounded=0;"
                 f"curved=0;strokeWidth=1.5;strokeColor={LINE};fontColor={TEXT_SUB};fontSize=12;"
                 "labelBackgroundColor=none;")
        if m.get("return"):
            style += "dashed=1;fixDash=1;dashPattern=4 4;"
        offset = ""
        if i == j:
            tgt = endpoint(m["from"], m["y"] + SELF_DROP)
            loop = cx[i] + SELF_X
            pts = (f'<mxPoint x="{loop:.0f}" y="{m["y"]:.0f}"/>'
                   f'<mxPoint x="{loop:.0f}" y="{m["y"] + SELF_DROP:.0f}"/>')
            style += "edgeStyle=orthogonalEdgeStyle;align=center;"
            offset = (f'<mxPoint x="{len(m["label"]) * CHAR_TS / 2 + 12:.0f}" '
                      f'y="{-SELF_DROP / 2:.0f}" as="offset"/>')
            num_x, num_y = loop, m["y"] + SELF_DROP / 2
        else:
            tgt = endpoint(m["to"], m["y"])
            pts = f'<mxPoint x="{(cx[i] + cx[j]) / 2:.0f}" y="{m["y"]:.0f}"/>'
            style += "edgeStyle=elbowEdgeStyle;elbow=vertical;"
            num_x, num_y = cx[i] + (16 if j > i else -16), m["y"]
        cells.append(f'<mxCell id="msg{m["num"]}" value="{q(m["label"])}" style="{style}" '
                     f'edge="1" parent="1" source="{q(src)}" target="{q(tgt)}">'
                     f'<mxGeometry relative="1" as="geometry"><Array as="points">{pts}</Array>'
                     f'{offset}</mxGeometry></mxCell>')
        cells.append(f'<mxCell id="num{m["num"]}" value="{m["num"]}" style="ellipse;aspect=fixed;'
                     f'html=1;fillColor=#2C2C2A;strokeColor=none;fontColor=#FFFFFF;fontSize=10;'
                     f'align=center;verticalAlign=middle;" vertex="1" parent="1">'
                     f'<mxGeometry x="{num_x - 9:.0f}" y="{num_y - 9:.0f}" width="18" height="18" '
                     f'as="geometry"/></mxCell>')

    width = cx[-1] + parts[-1]["w"] / 2 + PAD
    return ('<mxfile host="seqrender"><diagram id="{0}" name="{1}"><mxGraphModel dx="0" dy="0" '
            'grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" '
            'page="0" pageScale="1" pageWidth="{2:.0f}" pageHeight="{3:.0f}" math="0" shadow="0">'
            '<root>{4}</root></mxGraphModel></diagram></mxfile>').format(
                q(sc["id"]), q(sc["title"]), width, end_y + PAD, "".join(cells))


# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--drawio")
    a = ap.parse_args()
    spec = load(a.spec)
    errs, warns = validate(spec)
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    if errs:
        sys.exit(1)
    msgs = list(walk_messages(spec["steps"]))
    print(f"OK: {len(spec['participants'])} participants, {len(msgs)} messages")
    if a.drawio:
        open(a.drawio, "w").write(drawio(spec))


if __name__ == "__main__":
    main()
