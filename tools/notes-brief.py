#!/usr/bin/env python3
"""
슬라이드별 설명 뽑기 — 빌드된 pptx 에서 번호 · 제목 · 발표자 노트만 꺼내
A4 한 묶음으로 가볍게 만든다.

    python3 tools/notes-brief.py dist/요한복음_7강_영광_안에_거함.pptx \
            "요한복음 제7강 · 영광 안에 거함" 요한복음_7강_슬라이드별_설명

    soffice --headless --convert-to pdf --outdir dist dist/<이름>.html

notes-doc.py 는 강의하며 읽는 A5 22pt 짜리다. 이쪽은 그것과 쓰임이 다르다.
준비할 때 전체를 훑어보는 용도라서 A4 에 작은 글씨로 촘촘히 담는다.
"""
import html
import posixpath
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"


def text_of(part_xml):
    """도형 안의 <a:t> 를 문단 단위로 모은다."""
    root = ET.fromstring(part_xml)
    out = []
    for p in root.iter(A + "p"):
        line = "".join(t.text or "" for t in p.iter(A + "t"))
        out.extend(line.split("\n"))
    return out


def slide_title(xml):
    """제목 자리틀의 글을 찾는다. 없으면 첫 글줄."""
    root = ET.fromstring(xml)
    best = None
    for sp in root.iter(P + "sp"):
        ph = sp.find(".//" + P + "ph")
        t = "".join(x.text or "" for x in sp.iter(A + "t")).strip()
        if not t:
            continue
        if ph is not None and ph.get("type") == "title":
            return t
        if best is None:
            best = t
    return best or ""


def notes_of(zf, slide_name):
    base = posixpath.dirname(slide_name)
    rels = f"{base}/_rels/{posixpath.basename(slide_name)}.rels"
    if rels not in zf.namelist():
        return []
    for rel in ET.fromstring(zf.read(rels)):
        if rel.get("Type", "").endswith("/notesSlide"):
            target = posixpath.normpath(posixpath.join(base, rel.get("Target")))
            lines = text_of(zf.read(target))
            # 쪽번호 자리틀에서 올라온 숫자 한 줄은 앞뒤 양쪽에서 버린다
            return [l for l in lines if l.strip() and not re.fullmatch(r"\d+", l.strip())]
    return []


def main(src, title=None, stem=None):
    zf = zipfile.ZipFile(src)
    slides = sorted(
        (n for n in zf.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)),
        key=lambda n: int(re.search(r"(\d+)", posixpath.basename(n)).group(1)),
    )
    deck = title or Path(src).stem.replace("_", " ")

    body, with_notes = [], 0
    for i, name in enumerate(slides, 1):
        xml = zf.read(name)
        head, notes = slide_title(xml), notes_of(zf, name)
        body.append(
            f'<div class="s"><h2><span class="n">{i}</span>{html.escape(head)}</h2>'
        )
        if notes:
            with_notes += 1
            for para in notes:
                if not para.strip():
                    continue
                # 노트 안에서 두 칸 들여쓴 줄은 작은 목록이다. 그 모양을 살린다.
                cls = ' class="in"' if para.startswith(("  ", "\t")) else ""
                body.append(f"<p{cls}>{html.escape(para.strip())}</p>")
        else:
            body.append('<p class="none">— 설명 없음 (구분 슬라이드)</p>')
        body.append("</div>")

    doc = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><title>{html.escape(deck)}</title>
<style>
  /* 준비할 때 전체를 훑는 용도. A4 에 작은 글씨로 촘촘히 담는다. */
  @page {{ size: A4; margin: 15mm 14mm 14mm 14mm; }}
  body {{ font-family: "맑은 고딕", "Malgun Gothic", sans-serif;
          font-size: 10.5pt; line-height: 1.46; color: #1E2226; }}
  h1 {{ font-size: 19pt; margin: 0 0 1.5mm 0; }}
  .sub {{ font-size: 9.5pt; color: #6E767E; margin: 0 0 6mm 0;
          padding-bottom: 3mm; border-bottom: 1pt solid #9A8046; }}
  .s {{ page-break-inside: avoid; margin: 0 0 5mm 0; }}
  h2 {{ font-size: 12pt; margin: 0 0 1.5mm 0; page-break-after: avoid; }}
  h2 .n {{ display: inline-block; min-width: 9mm; color: #9A8046; }}
  p {{ margin: 0 0 1.4mm 0; }}
  p.in {{ margin-left: 5mm; color: #3C4248; }}
  p.none {{ color: #B2B8BE; }}
</style></head><body>
<h1>{html.escape(deck)}</h1>
<p class="sub">슬라이드별 설명 · 전체 {len(slides)}장 · 설명이 있는 장 {with_notes}장</p>
{chr(10).join(body)}
</body></html>"""

    out = Path("dist") / ((stem or "슬라이드별_설명") + ".html")
    out.write_text(doc, encoding="utf-8")
    print(f"{out}  (전체 {len(slides)}장, 설명 {with_notes}장)")


if __name__ == "__main__":
    main(*sys.argv[1:4])
