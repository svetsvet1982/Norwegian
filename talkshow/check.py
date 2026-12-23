#!/usr/bin/env python3
"""대화문 형식 검사: python3 check.py"""
import re, glob, pathlib
root = pathlib.Path(__file__).parent
files = sorted(glob.glob(str(root / "s[12]/ep*.md")))
turn = re.compile(r"^(\d+)\. \*\*([^*]+)\*\*: (.*)$")
dialect = re.compile(r"(?<![\wæøå])(ikkje|æ|mæ|dæ|eg|korleis|kva|nokon|berre)(?![\wæøå])", re.I)
bad, total = 0, 0
for f in files:
    lines = pathlib.Path(f).read_text(encoding="utf-8").split("\n")
    errs, nums, sec, secs, texts = [], [], None, {}, {}
    for i, l in enumerate(lines):
        if l.startswith("## "): sec = l
        m = turn.match(l)
        if not m or not sec or sec[3] not in "①②③": continue
        n = int(m[1]); nums.append(n); secs.setdefault(sec[3], []).append(n); texts[n] = m[3]
        if not l.endswith("  "): errs.append(f"turn {n}: 줄바꿈 공백 없음")
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if m[3].strip() != "…" and not re.match(r"^ {3}.*[가-힣]", nxt): errs.append(f"turn {n}: 번역 없음")
        if dialect.search(m[3]): errs.append(f"turn {n}: 비표준형? {m[3].strip()}")
        if re.search("[가-힣]", m[3]): errs.append(f"turn {n}: 노르웨이어 줄에 한글")
    if nums != list(range(1, 101)): errs.append(f"번호 오류 ({len(nums)}턴)")
    spans = [(v[0], v[-1]) for v in secs.values()]
    if spans != [(1, 20), (21, 85), (86, 100)]: errs.append(f"구간 오류 {spans}")
    body = "\n".join(lines)
    for h in ("## 핵심 표현 10", "## 겉뜻과 속뜻", "## 문법"):
        if h not in body: errs.append(f"{h} 없음")
    part = body.split("## 핵심 표현 10")[-1].split("## 겉뜻")[0]
    rows = [r for r in part.split("\n") if re.match(r"^\| *\d+ *\|", r)]
    if len(rows) != 10: errs.append(f"핵심 표현 {len(rows)}개")
    total += len(nums)
    if errs:
        bad += 1; print(f.split("talkshow/")[-1], *errs, sep="\n  ")
print(f"{len(files)}개 파일, {total}턴, 문제 파일 {bad}개")
