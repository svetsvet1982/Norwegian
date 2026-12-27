# -*- coding: utf-8 -*-
"""Build a markdown episode from a paired PT||KO source file.
usage: python3 build_md.py src/s01e01.src out.md"""
import re, sys
src, out = sys.argv[1], sys.argv[2]
meta, scenes, exprs, cur, mode = {}, [], [], None, None
for ln in open(src, encoding='utf-8').read().split('\n'):
    if not ln.strip(): continue
    if ln.startswith('@expressions'): mode='x'; continue
    m = re.match(r'@(\w+): (.*)', ln)
    if m: meta[m.group(1)] = m.group(2); continue
    if mode == 'x': exprs.append([c.strip() for c in ln.split('|')]); continue
    m = re.match(r'## (.+)', ln)
    if m: cur = {'h': m.group(1), 'l': []}; scenes.append(cur); continue
    if ln.startswith('> '):
        fr, ko = ln[2:].split(' || '); cur['l'].append(('stage', fr, ko)); continue
    sp, rest = ln.split(': ', 1); fr, ko = rest.split(' || ')
    cur['l'].append((sp, fr, ko))
turns = sum(1 for s in scenes for l in s['l'] if l[0] != 'stage')
o = [f"# {meta['season']} · 제{meta['ep']}화 — {meta['title']}\n",
     f"| 항목 | 내용 |\n|---|---|\n| 무대 | {meta['place']} |\n| 말하기 기술 | {meta['skill']} |\n| 일상 장면 | {meta['daily']} |\n| 난이도 | {meta['level']} |\n| 분량 | 대사 {turns}턴 · 장면 {len(scenes)}개 · 핵심 표현 {len(exprs)}개 |\n",
     f"> {meta['summary']}\n", "---\n", "## 1. 원어 대사\n"]
for i, s in enumerate(scenes, 1):
    o.append(f"### 장면 {s['h']}\n")
    for sp, fr, ko in s['l']:
        o.append(f"*({fr})*\n" if sp == 'stage' else f"**{sp}** : {fr}\n")
o += ["---\n", "## 2. 핵심 표현\n", "| # | 표현 | 레벨 | 뜻 | 등장 |", "|---|---|---|---|---|"]
for i, e in enumerate(exprs, 1): o.append(f"| {i} | {e[0]} | {e[1]} | {e[2]} | {e[3]} |")
o += ["", "---\n", "## 3. 한글 번역\n"]
for s in scenes:
    o.append(f"### 장면 {s['h']}\n")
    for sp, fr, ko in s['l']:
        o.append(f"*({ko})*\n" if sp == 'stage' else f"**{sp}** : {ko}\n")
open(out, 'w', encoding='utf-8').write('\n'.join(o))
print(f"turns={turns} scenes={len(scenes)} expr={len(exprs)}")
print([sum(1 for l in s['l'] if l[0]!='stage') for s in scenes])
