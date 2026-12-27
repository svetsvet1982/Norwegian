import re, sys

def check(path):
    text = open(path, encoding="utf-8").read()
    errs, turns, sec = [], {}, {}
    lines = text.split("\n")
    cur = None
    for i, l in enumerate(lines):
        if l.startswith("## "):
            cur = l[3:].strip()
        m = re.match(r"(\d+)\. \*\*(.+?)\*\*: (.+)$", l)
        if m:
            n = int(m[1])
            if n in turns:
                errs.append(f"duplicate turn {n}")
            turns[n] = m[3].strip()
            sec[n] = cur or ""
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if not (nxt.startswith("   ") and re.search("[가-힣]", nxt)):
                errs.append(f"turn {n}: missing translation")
            if re.search("[가-힣]", m[3]):
                errs.append(f"turn {n}: Korean in Portuguese line")
            if not l.endswith("  "):
                errs.append(f"turn {n}: no trailing double space")
    if list(turns) != list(range(1, 101)):
        errs.append(f"turns not 1..100 (count {len(turns)})")
    for n, s in sec.items():
        want = "①" if n <= 20 else "②" if n <= 85 else "③"
        if not s.startswith(want):
            errs.append(f"turn {n}: wrong section")
            break
    part = text.split("## 핵심 표현 10")
    rows = []
    if len(part) == 2:
        rows = re.findall(r"^\| *(.+?) *\| *.+? *\| *(\d+) *\|$", part[1], re.M)
    if len(rows) != 10:
        errs.append(f"expressions: {len(rows)} rows")
    for e, n in rows:
        if e.strip("*`").lower() not in turns.get(int(n), "").lower():
            errs.append(f"expression '{e}' not in turn {n}")
    m = re.search(r"\*\*문장\*\*\(턴 (\d+)\): *\*[“\"](.+?)[”\"]\*", text)
    if not m:
        errs.append("no hidden-meaning sentence")
    elif m[2] not in turns.get(int(m[1]), ""):
        errs.append(f"hidden-meaning quote not in turn {m[1]}")
    return errs

bad = 0
for p in sys.argv[1:]:
    e = check(p)
    bad += bool(e)
    print(p, "OK" if not e else "\n  " + "\n  ".join(e[:15]))
sys.exit(bad > 0)
