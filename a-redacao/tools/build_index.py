# -*- coding: utf-8 -*-
"""Build A-Z expression index per season. usage: python3 build_index.py [season numbers...]"""
import re, sys, glob, unicodedata, collections
def key(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r"^(o |a |os |as |um |uma |se |estar |ser |ter |fazer )", '', s.strip())
    return re.sub(r'[^a-z0-9 ]', '', s)
seasons = sys.argv[1:] or [f"{i:02d}" for i in range(1, 7)]
for n in seasons:
    n = f"{int(n):02d}"
    rows = collections.defaultdict(list)
    names = {}
    for f in sorted(glob.glob(f'src/s{n}e*.src')):
        ep = int(re.search(r'e(\d+)\.src', f).group(1)); mode = None
        for ln in open(f, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if ln.startswith('@season:'): names[n] = ln.split(': ', 1)[1]
            if ln.startswith('@expressions'): mode = 'x'; continue
            if mode == 'x' and ln.strip():
                c = [x.strip() for x in ln.split('|')]
                if len(c) >= 3: rows[c[0]].append((ep, c[1], c[2]))
    if not rows: continue
    out = [f"# {names.get(n, 'S'+n)} — A–Z 색인\n", f"핵심 표현 {len(rows)}개 (화 번호는 등장 화)\n",
           "| 표현 | 레벨 | 뜻 | 화 |", "|---|---|---|---|"]
    letter = None
    for expr in sorted(rows, key=key):
        l = (key(expr)[:1] or '#').upper()
        if l != letter:
            letter = l; out.append(f"| **{l}** | | | |")
        eps = ', '.join(str(e[0]) for e in rows[expr])
        out.append(f"| {expr} | {rows[expr][0][1]} | {rows[expr][0][2]} | {eps} |")
    open(f's{n}/_index.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(n, len(rows))
