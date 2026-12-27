# -*- coding: utf-8 -*-
"""Validate episode sources. usage: python3 tools/check_eps.py [src/s01*.src]  (run in a-redacao/)"""
import re, glob, sys
PT_PT = r'\b(autocarro|casa de banho|telemóvel|gajo|comboio|pequeno-almoço|ecrã|facto|equipa|contacto|registo|a fazer a|estás|és|tens|vais|podes|queres|sabes|falas|consegues)\b'
bad = n = 0
for f in sorted(sys.argv[1:] or glob.glob('src/s*e*.src')):
    scenes, cur, exprs, mode, issues, meta = [], None, [], None, [], set()
    last_scene_speaker = None
    for i, ln in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
        if ln.startswith('@expressions'): mode = 'x'; continue
        if not ln.strip(): continue
        if mode == 'x':
            exprs.append([c.strip() for c in ln.split('|')]); continue
        if ln.startswith('@'): meta.add(ln[1:].split(':')[0]); continue
        if ln.startswith('## '): cur = []; scenes.append(cur); continue
        stage = ln.startswith('> ')
        if ln.count(' || ') != 1: issues.append(f'L{i}:separator'); continue
        src, ko = ln.split(' || ')
        if not re.search('[가-힣]', ko): issues.append(f'L{i}:no-korean')
        if re.search(PT_PT, src, re.I): issues.append(f'L{i}:pt-PT? {re.search(PT_PT, src, re.I).group(0)}')
        if stage: continue
        if cur is None or ': ' not in src: issues.append(f'L{i}:bad-line'); continue
        sp, text = src.split(': ', 1)
        cur.append(sp)
        if len(text.split()) > 38: issues.append(f'L{i}:words={len(text.split())}')
    turns = sum(len(s) for s in scenes)
    miss = {'title','season','ep','place','skill','daily','level','summary'} - meta
    if miss: issues.append(f'missing-meta={sorted(miss)}')
    if not 130 <= turns <= 150: issues.append(f'turns={turns}')
    if not 8 <= len(scenes) <= 12: issues.append(f'scenes={len(scenes)}')
    if len(exprs) < 12: issues.append(f'expr={len(exprs)}')
    for e in exprs:
        if len(e) != 4 or e[1] not in ('A2','B1','B2','C1') or not re.fullmatch(r'장면 \d+', e[3]) or not 1 <= int(e[3][3:]) <= len(scenes):
            issues.append(f'bad-expr={e[0]}')
    run = sum(1 for s in scenes for a, b in zip(s, s[1:]) if a == b)
    if run: issues.append(f'same-speaker-consecutive={run}')
    solo = sum(1 for s in scenes if len(set(s)) < 2)
    if solo: issues.append(f'solo-scenes={solo}')
    n += 1
    if issues: bad += 1; print(f, ', '.join(issues))
print(f'{n} files, {bad} with issues')
