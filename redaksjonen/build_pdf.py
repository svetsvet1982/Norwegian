#!/usr/bin/env python3
"""시즌별 PDF 생성: python3 build_pdf.py  (node + playwright(Chromium), Noto Sans CJK KR 필요)"""
import html, pathlib, re, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent
SEASONS = {1: ('Fødestua', '분만실'), 2: ('Kildene', '취재원'), 3: ('Debatten', '토론'),
           4: ('Falsk eller ekte', '가짜 또는 진짜'), 5: ('Eiere og annonsører', '소유주와 광고주'),
           6: ('Rettssaken', '재판')}
CSS = """
@page{size:A4;margin:16mm 15mm 18mm}
body{font-family:'Noto Sans CJK KR','Noto Sans',sans-serif;font-size:10pt;line-height:1.45;color:#1c1c1c;margin:0}
h1{font-size:17pt;color:#1f3a5f;border-bottom:2px solid #1f3a5f;padding-bottom:4px;margin:0 0 8px}
h2{font-size:11.5pt;color:#1f3a5f;margin:14px 0 6px;break-after:avoid}
.cover{height:250mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;break-after:page}
.cover h1{font-size:30pt;border:0}
.toc{break-after:page}.toc a{color:inherit;text-decoration:none}.toc li{margin:5px 0}
.ep{break-before:page}.ep:first-of-type{break-before:auto}
.meta{background:#f1f4f8;border-left:3px solid #1f3a5f;padding:6px 10px;font-size:9pt;margin-bottom:8px}
.turn{display:grid;grid-template-columns:9mm 1fr;margin:0 0 4px;break-inside:avoid}
.n{color:#999;font-size:8pt;padding-top:2px}
.ko{color:#666;font-size:9pt}
.stage{color:#666;font-style:italic;margin:2px 0 6px 9mm;font-size:9pt}
table{border-collapse:collapse;width:100%;font-size:9pt}
th,td{border:1px solid #ccd3de;padding:3px 7px;text-align:left}th{background:#e9eef7}
tr{break-inside:avoid}
ul,ol{margin:4px 0;padding-left:20px}
code{font-family:'Noto Sans CJK KR','Noto Sans',sans-serif;background:#f0f0f0;padding:0 3px;border-radius:2px}
"""

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', s)

def episode(path, anchor):
    lines = path.read_text(encoding='utf-8').split('\n')
    out, meta, title, i, lst, table = [], [], '', 0, None, []
    def close():
        nonlocal lst, table
        if lst:
            out.append(f'</{lst}>'); lst = None
        if table:
            rows = [r.strip().strip('|').split('|') for r in table if not re.match(r'^\|[\s:|-]+\|?$', r.strip())]
            out.append('<table><tr>' + ''.join(f'<th>{inline(c.strip())}</th>' for c in rows[0]) + '</tr>' +
                       ''.join('<tr>' + ''.join(f'<td>{inline(c.strip())}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</table>')
            table = []
    names = {'@place': '장소', '@skill': '말하기 기술', '@daily': '일상', '@level': '수준', '@summary': '줄거리'}
    while i < len(lines):
        l = lines[i]
        turn = re.match(r'(\d+)\. \*\*(.+?)\*\*: (.+)', l)
        nxt = lines[i+1] if i+1 < len(lines) else ''
        if l.startswith('|'):
            table.append(l); i += 1; continue
        if table: close()
        if turn and nxt.startswith('   '):
            close()
            out.append(f'<div class="turn"><div class="n">{turn[1]}</div><div><b>{turn[2]}</b>: {inline(turn[3].strip())}'
                       f'<div class="ko">{inline(nxt.strip())}</div></div></div>')
            i += 2; continue
        item = re.match(r'(-|\d+\.) (.*)', l)
        if item:
            kind = 'ul' if item[1] == '-' else 'ol'
            if lst != kind:
                close(); out.append(f'<{kind}>'); lst = kind
            out.append(f'<li>{inline(item[2])}</li>'); i += 1; continue
        close()
        if l.startswith('# '):
            title = l[2:].strip(); out.append(f'<h1>{inline(title)}</h1>')
        elif l.startswith('## '):
            out.append(f'<h2>{inline(l[3:])}</h2>')
        elif l.startswith('@expressions'):
            out.append('<h2>핵심 표현</h2>')
        elif l.startswith('@'):
            k, _, v = l.partition(' ')
            if k in names:
                meta.append(f'<b>{names[k]}</b> {inline(v)}')
            if k == '@summary':
                out.append('<div class="meta">' + '<br>'.join(meta) + '</div>')
        elif re.fullmatch(r'\*[^*].*[^*]\*', l.strip()):
            out.append(f'<div class="stage">{inline(l.strip()[1:-1])}</div>')
        elif l.strip():
            out.append(f'<p>{inline(l.strip())}</p>')
        i += 1
    close()
    return title, f'<section class="ep" id="{anchor}">' + ''.join(out) + '</section>'

def main():
    (ROOT / 'pdf').mkdir(exist_ok=True)
    for s, (no, ko) in SEASONS.items():
        eps = [episode(f, f'e{i}') for i, f in enumerate(sorted((ROOT / f's{s}').glob('ep*.md')), 1)]
        assert len(eps) == 12
        toc = ''.join(f'<li><a href="#e{i}">{inline(t)}</a></li>' for i, (t, _) in enumerate(eps, 1))
        doc = (f'<!DOCTYPE html><html lang="nb"><meta charset="utf-8"><style>{CSS}</style><body>'
               f'<div class="cover"><h1>Redaksjonen</h1><p style="font-size:18pt">시즌 {s} · {no} ({ko})</p>'
               f'<p>노르웨이어(보크몰) 대화문 · 한국어 번역 · 12화</p><p class="ko">모든 인물·기관·사건은 허구입니다.</p></div>'
               f'<div class="toc"><h1>차례</h1><ul>{toc}</ul></div>' + ''.join(h for _, h in eps) + '</body></html>')
        with tempfile.TemporaryDirectory() as tmp:
            src = pathlib.Path(tmp) / f's{s}.html'
            src.write_text(doc, encoding='utf-8')
            subprocess.run(['node', str(ROOT / 'render.js'), str(src), str(ROOT / 'pdf' / f'Redaksjonen-S{s}.pdf'),
                            f'Redaksjonen S{s}'], check=True)

if __name__ == '__main__':
    main()
