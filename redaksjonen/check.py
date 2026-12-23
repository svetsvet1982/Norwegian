#!/usr/bin/env python3
import re, sys, glob, os
bad = 0
for f in sorted(sys.argv[1:] or glob.glob(os.path.join(os.path.dirname(__file__) or '.', 's*/ep*.md'))):
    lines = open(f, encoding='utf-8').read().split('\n')
    errs, scenes, nums, prev = [], [], [], None
    body = True
    for i, l in enumerate(lines):
        if l.startswith('@expressions'): body = False
        if l.startswith('## 장면'): scenes.append(set())
        m = re.match(r'(\d+)\. \*\*(.+?)\*\*: (.+)', l)
        if m and body:
            n, who, text = int(m[1]), m[2], m[3].strip()
            nums.append(n)
            if who == prev: errs.append(f'{n}: same speaker twice')
            if len(text.split()) > 35: errs.append(f'{n}: over 35 words')
            if re.search('[가-힣]', text): errs.append(f'{n}: Korean in Norwegian line')
            nxt = lines[i+1] if i+1 < len(lines) else ''
            if not (nxt.startswith('   ') and re.search('[가-힣]', nxt)): errs.append(f'{n}: no translation')
            if scenes: scenes[-1].add(who)
            prev = who
    if nums != list(range(1, len(nums)+1)): errs.append('numbering')
    if not 130 <= len(nums) <= 150: errs.append(f'turns={len(nums)}')
    if not 8 <= len(scenes) <= 12: errs.append(f'scenes={len(scenes)}')
    if any(len(s) < 2 for s in scenes): errs.append('scene with <2 speakers')
    text = '\n'.join(lines)
    ex = len(re.findall(r'^\|.+\|\s*(?:A2|B1|B2|C1)\+?\s*\|\s*$', text, re.M))
    if ex < 12: errs.append(f'expressions={ex}')
    for k in ('@title','@season','@ep','@place','@skill','@daily','@level','@summary'):
        if not re.search('^'+k+r' ', text, re.M): errs.append('missing '+k)
    print(f, 'OK' if not errs else errs[:12], f'turns={len(nums)} scenes={len(scenes)} expr={ex}')
    bad += bool(errs)
sys.exit(1 if bad else 0)
