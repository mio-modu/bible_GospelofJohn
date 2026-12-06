#!/usr/bin/env python3
"""
빌드된 pptx 를 브라우저용 HTML 강의안 한 장으로 바꾼다.

    python3 tools/html-deck.py dist/요한복음_6강_영광으로의_최후_여정.pptx

만들어지는 파일은 혼자 돌아간다. 더블 클릭하면 크롬에서 바로 열리고,
인터넷도 글꼴 내려받기도 필요 없다.

핵심은 발표자 보기다. P 키를 누르면 창이 하나 더 열리고 거기에만
발표자 노트가 크게 뜬다. 그 창은 노트북에 두고, 원래 창을 TV 로 보내
F 키로 전체 화면을 하면 청중에게는 슬라이드만 보인다.

슬라이드 모양은 pptx 의 도형 이름(objectName)을 읽어서 되살린다.
components.js 가 붙여 놓은 이름이 그대로 설계도 노릇을 한다.
"""
import html
import json
import posixpath
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"

SKIP_RE = re.compile(r"-(rule|badge|arrow|mark)(-\d+)?$")


def paras(sp):
    """도형 안의 글을 문단 목록으로. 런 안의 줄바꿈도 펼친다."""
    out = []
    for p in sp.iter(A + "p"):
        line = "".join(t.text or "" for t in p.iter(A + "t"))
        out.extend(line.split("\n"))
    return [l for l in out if l.strip() != ""] or ([] if not out else [])


def first_size(sp):
    """첫 런의 글자 크기(pt). 없으면 None."""
    for rpr in sp.iter(A + "rPr"):
        if rpr.get("sz"):
            return int(rpr.get("sz")) / 100.0
    return None


def layout_name(z, slide_part):
    rels = f"ppt/slides/_rels/{posixpath.basename(slide_part)}.rels"
    for rel in ET.fromstring(z.read(rels)):
        if rel.get("Type", "").endswith("slideLayout"):
            target = "ppt/" + rel.get("Target").replace("../", "")
            return ET.fromstring(z.read(target)).find(P + "cSld").get("name")
    return "CONTENT"


def notes_of(z, slide_part):
    rels = f"ppt/slides/_rels/{posixpath.basename(slide_part)}.rels"
    if rels not in z.namelist():
        return []
    for rel in ET.fromstring(z.read(rels)):
        if rel.get("Type", "").endswith("notesSlide"):
            target = "ppt/" + rel.get("Target").replace("../", "")
            root = ET.fromstring(z.read(target))
            lines = []
            for p in root.iter(A + "p"):
                line = "".join(t.text or "" for t in p.iter(A + "t"))
                lines.extend(line.split("\n"))
            # 슬라이드 번호 자리틀에서 올라온 숫자 한 줄은 앞뒤 어디에 있든 버린다
            while lines and re.fullmatch(r"\d*", lines[0].strip()):
                lines.pop(0)
            while lines and re.fullmatch(r"\d*", lines[-1].strip()):
                lines.pop()
            return lines
    return []


def tables(root):
    """pptx 의 진짜 표(a:tbl)를 블록으로. 지금까지는 통째로 빠져 있었다."""
    out = []
    for gf in root.iter(P + "graphicFrame"):
        tbl = gf.find(f".//{A}tbl")
        if tbl is None:
            continue
        off = gf.find(f".//{A}off")
        cols = [int(gc.get("w") or 0) for gc in tbl.iter(A + "gridCol")]
        rows = []
        for tr in tbl.iter(A + "tr"):
            cells = []
            for tc in tr.findall(A + "tc"):
                txt = []
                for q in tc.iter(A + "p"):
                    line = "".join(t.text or "" for t in q.iter(A + "t"))
                    txt.extend(line.split("\n"))
                cells.append("\n".join(l for l in txt if l.strip()))
            if cells:
                rows.append(cells)
        if not rows:
            continue
        sz = None
        for rpr in tbl.iter(A + "rPr"):
            if rpr.get("sz"):
                sz = int(rpr.get("sz")) / 100.0
                break
        out.append({"type": "table", "cols": cols, "rows": rows, "head": True,
                    "size": sz or 17, "_y": int(off.get("y") or 0) if off is not None else 0})
    return out


def free_grid(items):
    """어느 부품에도 속하지 않고 남은 글상자들. 가로로 나란히 놓인 것이 있으면
    자리(x, y)를 읽어 격자로 되살린다. 한 줄에 하나씩이면 예전처럼 둔다."""
    items = sorted(items, key=lambda c: (c["y"], c["x"]))
    lines, cur = [], []
    for c in items:
        if cur and c["y"] - cur[0]["y"] > 140000:   # 0.15인치
            lines.append(cur); cur = []
        cur.append(c)
    if cur:
        lines.append(cur)
    if max((len(l) for l in lines), default=0) < 2:
        return None
    ncol = max(len(l) for l in lines)
    full = [l for l in lines if len(l) == ncol] or lines
    # 열 너비는 그 열에 들어온 것 중 가장 넓은 것으로. 한 열이 지나치게
    # 좁으면 글이 한 글자씩 끊기므로 최소 폭을 준다
    cw = [max(l[j]["w"] for l in full if len(l) > j) for j in range(ncol)]
    tot = sum(cw) or 1
    pct = [max(9.0, c * 100 / tot) for c in cw]
    k = 100 / sum(pct)
    tpl = " ".join(f"{round(x * k, 2)}%" for x in pct)
    # 이름칸으로 읽을 열 — 첫 칸, 그리고 첫 칸과 너비가 같으면서 짧은 말만 든 열
    keys = []
    for j in range(ncol):
        if j == 0:
            keys.append(True); continue
        cells = [l[j]["lines"] for l in lines if len(l) > j]
        keys.append(bool(abs(cw[j] - cw[0]) <= cw[0] * 0.08
                         and all(len(" ".join(x)) <= 9 for x in cells if x)))
    return {"type": "grid", "tpl": tpl, "cols": ncol, "keys": keys,
            "rows": [[{"lines": c["lines"], "size": c["sz"] or 18} for c in l] for l in lines],
            "_y": items[0]["y"]}


def parse_slide(z, slide_part):
    root = ET.fromstring(z.read(slide_part))
    lay = layout_name(z, slide_part)
    shapes = []  # (name, ph_type, ph_idx, lines, size)
    ypos = {}    # 도형 이름 -> 세로 위치. 카드가 몇 줄로 깔렸는지 알아내는 데 쓴다
    xpos = {}    # 가로 위치와 너비 — 남은 글상자를 격자로 세울 때 쓴다
    wid = {}
    for sp in root.iter(P + "sp"):
        nv = sp.find(f"{P}nvSpPr/{P}cNvPr")
        ph = sp.find(f".//{P}ph")
        off = sp.find(f".//{A}off")
        ext = sp.find(f".//{A}ext")
        name = nv.get("name") or ""
        if off is not None and name:
            ypos[name] = int(off.get("y") or 0)
            xpos[name] = int(off.get("x") or 0)
        if ext is not None and name:
            wid[name] = int(ext.get("cx") or 0)
        lines = paras(sp)
        shapes.append((name, ph.get("type") if ph is not None else None,
                       ph.get("idx") if ph is not None else None, lines, first_size(sp)))

    out = {"layout": lay, "title": "", "kicker": "", "sub": [], "ptag": "", "blocks": []}
    named = {}
    order = []
    for name, ph_t, ph_i, lines, sz in shapes:
        if ph_t == "sldNum":
            continue
        if ph_t == "title":
            out["title"] = lines[0] if lines else ""
            continue
        if ph_t == "body":
            if ph_i == "100":
                out["kicker"] = lines[0] if lines else ""
            elif ph_i == "102":
                out["sub"] = lines
            continue
        if name == "ptag":
            out["ptag"] = lines[0] if lines else ""
            continue
        if SKIP_RE.search(name) or name in ("keyline", "rule"):
            continue
        if re.fullmatch(r"(card|cmp|flow|rows)-\d+", name):
            continue  # 패널 바탕
        if not lines:
            continue
        named[name] = {"lines": lines, "sz": sz}
        order.append(name)

    def take(pattern):
        hits = [n for n in order if re.fullmatch(pattern, n)]
        for n in hits:
            order.remove(n)
        return hits

    # 말씀 전용 블록
    if "verse-text" in named:
        v = {"type": "verse",
             "ref": named.get("verse-ref", {}).get("lines", [""])[0] if "verse-ref" in named else "",
             "lead": named.get("verse-lead", {}).get("lines", [""])[0] if "verse-lead" in named else "",
             "text": named["verse-text"]["lines"],
             "size": named["verse-text"]["sz"] or 25,
             "notes": [named[n]["lines"][0] for n in sorted(
                 [x for x in named if re.fullmatch(r"verse-note-\d+", x)],
                 key=lambda s: int(s.rsplit("-", 1)[1]))]}
        v["_y"] = ypos.get("verse-ref", ypos.get("verse-text", 0))
        out["blocks"].append(v)
        take(r"verse-(ref|lead|text)")
        take(r"verse-note-\d+")

    # 큰 한 문장
    if "stmt-text" in named:
        out["blocks"].append({
            "type": "stmt",
            "_y": ypos.get("stmt-text", 0),
            "text": named["stmt-text"]["lines"],
            "size": named["stmt-text"]["sz"] or 36,
            "sub": named.get("stmt-sub", {}).get("lines", []),
            "ref": named.get("stmt-ref", {}).get("lines", [""])[0] if "stmt-ref" in named else "",
        })
        take(r"stmt-(text|sub|ref)")

    # 가로줄 목록
    # 작은 소제목 — 금색 배지 + 굵은 한 줄
    if "subhead-text" in named:
        out["blocks"].append({
            "type": "subhead",
            "tag": named.get("subhead-badge-text", {}).get("lines", [""])[0] if "subhead-badge-text" in named else "",
            "text": named["subhead-text"]["lines"][0],
            "size": named["subhead-text"]["sz"] or 21.5,
            "_y": ypos.get("subhead-text", 0),
        })
        take(r"subhead-(text|badge-text)")

    idxs = sorted({int(m.group(1)) for n in named if (m := re.fullmatch(r"rows-(\d+)-\w+", n))})
    if idxs:
        items = []
        for i in idxs:
            items.append({
                "tag": named.get(f"rows-{i}-tag", {}).get("lines", [""])[0] if f"rows-{i}-tag" in named else "",
                "head": named.get(f"rows-{i}-head", {}).get("lines", [""])[0] if f"rows-{i}-head" in named else "",
                "body": named.get(f"rows-{i}-body", {}).get("lines", [""])[0] if f"rows-{i}-body" in named else "",
            })
        hs = named.get(f"rows-{idxs[0]}-head", {}).get("sz") or 21
        bs = named.get(f"rows-{idxs[0]}-body", {}).get("sz") or 17
        out["blocks"].append({"type": "rows", "items": items, "headSize": hs, "bodySize": bs,
                              "_y": ypos.get(f"rows-{idxs[0]}-head", 0)})
        take(r"rows-\d+-\w+")

    # 좌우 비교
    idxs = sorted({int(m.group(1)) for n in named if (m := re.fullmatch(r"cmp-(\d+)-\w+", n))})
    if idxs:
        sides = []
        for i in idxs:
            sides.append({
                "head": named.get(f"cmp-{i}-head", {}).get("lines", [""])[0] if f"cmp-{i}-head" in named else "",
                "items": named.get(f"cmp-{i}-items", {}).get("lines", []),
                "size": named.get(f"cmp-{i}-items", {}).get("sz") or 17,
            })
        out["blocks"].append({"type": "cmp", "sides": sides,
                              "_y": ypos.get(f"cmp-{idxs[0]}-head", 0)})
        take(r"cmp-\d+-\w+")

    # 카드
    idxs = sorted({int(m.group(1)) for n in named if (m := re.fullmatch(r"card-(\d+)-\w+", n))})
    if idxs:
        cards = []
        for i in idxs:
            cards.append({
                "tag": named.get(f"card-{i}-badge-text", {}).get("lines", [""])[0] if f"card-{i}-badge-text" in named else "",
                "head": named.get(f"card-{i}-head", {}).get("lines", [""])[0] if f"card-{i}-head" in named else "",
                "body": named.get(f"card-{i}-body", {}).get("lines", []),
                "foot": named.get(f"card-{i}-foot", {}).get("lines", [""])[0] if f"card-{i}-foot" in named else "",
            })
        hs = named.get(f"card-{idxs[0]}-head", {}).get("sz") or 23
        bs = named.get(f"card-{idxs[0]}-body", {}).get("sz") or 17
        rows_y = sorted({ypos.get(f"card-{i}-head", i) for i in idxs})
        nrows = max(1, len(rows_y))
        out["blocks"].append({"type": "cards", "items": cards, "headSize": hs, "bodySize": bs,
                              "cols": -(-len(cards) // nrows),
                              "_y": ypos.get(f"card-{idxs[0]}-head", 0)})
        take(r"card-\d+-[\w-]+")

    # 가로 흐름도
    idxs = sorted({int(m.group(1)) for n in named if (m := re.fullmatch(r"flow-(\d+)-\w+", n))})
    if idxs:
        steps = []
        for i in idxs:
            steps.append({
                "head": named.get(f"flow-{i}-head", {}).get("lines", [""])[0] if f"flow-{i}-head" in named else "",
                "body": named.get(f"flow-{i}-body", {}).get("lines", []),
            })
        out["blocks"].append({"type": "flow", "items": steps,
                              "_y": ypos.get(f"flow-{idxs[0]}-head", 0)})
        take(r"flow-\d+-\w+")

    # 성경 인용 블록
    if "scripture-text" in named:
        out["blocks"].append({
            "type": "scripture",
            "_y": ypos.get("scripture-text", 0),
            "text": " ".join(named["scripture-text"]["lines"]),
            "ref": named.get("scripture-ref", {}).get("lines", [""])[0] if "scripture-ref" in named else "",
        })
        take(r"scripture-(text|ref)")

    # 먹색 띠
    if "keyline-text" in named:
        out["blocks"].append({"type": "keyline", "lines": named["keyline-text"]["lines"],
                              "size": named["keyline-text"]["sz"] or 25,
                              "_y": ypos.get("keyline-text", 0)})
        take(r"keyline-text")

    # 남은 자유 글줄 (q1, q2, ref, guide, rom8, note, legacy …)
    grid = free_grid([{"x": xpos.get(n, 0), "y": ypos.get(n, 0), "w": wid.get(n, 0),
                       "lines": named[n]["lines"], "sz": named[n]["sz"]} for n in order])
    if grid:
        out["blocks"].append(grid)
    else:
        for n in order:
            out["blocks"].append({"type": "free", "name": n,
                                  "lines": named[n]["lines"], "size": named[n]["sz"] or 20,
                                  "_y": ypos.get(n, 0)})

    out["blocks"].extend(tables(root))

    # pptx 에서 보이는 차례대로 세운다. 블록 종류별로 모아 담았기 때문에
    # 정렬하지 않으면 소제목이 띠 뒤로 가는 식으로 자리가 뒤바뀐다.
    out["blocks"].sort(key=lambda b: b.get("_y", 0))
    for b in out["blocks"]:
        b.pop("_y", None)

    out["notes"] = notes_of(z, slide_part)
    return out


def sections(z, count):
    """presentation.xml 의 구역 정보를 슬라이드 번호별 구역 이름으로 편다."""
    x = z.read("ppt/presentation.xml").decode("utf-8")
    order = re.findall(r"<p:sldId\s+id=\"(\d+)\"", x)
    secs = re.findall(r'<p14:section name="([^"]*)"[^>]*>(.*?)</p14:section>', x, re.S)
    if not (order and secs):
        return [""] * count
    pos = {sid: i for i, sid in enumerate(order)}
    out = [""] * count
    for name, body in secs:
        for sid in re.findall(r'id="(\d+)"', body):
            if sid in pos and pos[sid] < count:
                out[pos[sid]] = name
    return out


def extract(pptx):
    z = zipfile.ZipFile(pptx)
    parts = sorted([n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)],
                   key=lambda s: int(re.search(r"\d+", posixpath.basename(s)).group()))
    out = [parse_slide(z, p) for p in parts]
    for sl, sec in zip(out, sections(z, len(out))):
        sl["section"] = sec
    return out


# ──────────────────────────────────────────────────────────────────────────
TEMPLATE = Path(__file__).with_name("html-deck.tpl.html")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    src = Path(sys.argv[1])
    slides = extract(src)
    title = sys.argv[2] if len(sys.argv) > 2 else src.stem
    footer = sys.argv[3] if len(sys.argv) > 3 else ""
    tpl = TEMPLATE.read_text(encoding="utf-8")
    import hashlib
    chid = hashlib.sha1(src.stem.encode("utf-8")).hexdigest()[:10]
    page = (tpl.replace("__TITLE__", html.escape(title))
               .replace("__FOOTER__", html.escape(footer))
               .replace("__CHID__", chid)
               .replace("__SLIDES__", json.dumps(slides, ensure_ascii=False)))
    out = src.with_suffix(".html")
    out.write_text(page, encoding="utf-8")
    print(f"{out}  ({len(slides)} 슬라이드, {sum(len(s['notes']) for s in slides)} 노트 줄)")


if __name__ == "__main__":
    main()
