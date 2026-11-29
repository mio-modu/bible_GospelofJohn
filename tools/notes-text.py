#!/usr/bin/env python3
"""
만들어진 HTML 강의안에서 발표자 노트만 평문으로 뽑는다.

    python3 tools/notes-text.py dist/요한복음_6강_영광으로의_최후_여정.html

슬라이드 번호와 제목, 그리고 그 장의 노트만 남긴다.
서식은 넣지 않는다. 어디에 붙여 넣어도 그대로 읽히게 한다.
"""
import json
import re
import sys
from pathlib import Path

BAR = "─" * 56


def load(path):
    src = Path(path).read_text(encoding="utf-8")
    m = re.search(r"const SLIDES = (\[.*?\]);\n", src, re.S)
    if not m:
        raise SystemExit("이 파일에서 슬라이드 자료를 찾지 못했습니다.")
    t = re.search(r"<title>(.*?)</title>", src, re.S)
    return json.loads(m.group(1)), (t.group(1).strip() if t else Path(path).stem)


def title_of(s):
    """제목 자리가 비어 있으면 머리말이나 첫 글줄로 대신한다."""
    for key in ("title", "kicker"):
        if s.get(key):
            return s[key]
    for b in s.get("blocks", []):
        for k in ("text", "lines"):
            if b.get(k):
                return b[k][0]
    return "(제목 없음)"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    src = Path(sys.argv[1])
    slides, title = load(src)

    out = [title, f"발표자 노트 · 전체 {len(slides)}장", BAR, ""]
    section = None
    empty = []

    for i, s in enumerate(slides, 1):
        sec = s.get("section") or ""
        if sec and sec != section:
            section = sec
            out += [f"■ {sec}", ""]
        out.append(f"[{i}] {title_of(s)}")
        notes = [l.rstrip() for l in s.get("notes", [])]
        while notes and not notes[-1].strip():
            notes.pop()
        if notes:
            out += notes
        else:
            out.append("   (노트 없음)")
            empty.append(i)
        out += ["", BAR, ""]

    dst = src.with_name(src.stem + "_강의노트.txt")
    dst.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"{dst}")
    print(f"  {len(slides)}장, 노트 {sum(len(s.get('notes', [])) for s in slides)}줄"
          + (f", 노트 없는 장 {empty}" if empty else ""))


if __name__ == "__main__":
    main()
