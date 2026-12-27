#!/usr/bin/env python3
"""시즌별 PDF 생성: python3 tools/build_pdf.py FONT_PKG_DIR [시즌번호...]  (newsroom/ 에서 실행)
pandoc(md→html) + playwright chromium(html→pdf). 폰트는 @fontsource/noto-sans-kr 패키지 폴더."""
import sys, glob, os, subprocess, re, html, tempfile, json
font_dir = os.path.abspath(sys.argv[1])
seasons = [int(x) for x in sys.argv[2:]] or list(range(1, 7))
root = os.path.abspath('.')
out_dir = os.path.join(root, 'pdf'); os.makedirs(out_dir, exist_ok=True)

def font_css():
    css = ''
    for w in (400, 700):
        t = open(os.path.join(font_dir, f'{w}.css'), encoding='utf8').read()
        t = t.replace('url(./files/', f'url(file://{font_dir}/files/')
        css += t
    return css

CSS = font_css() + """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: 'Noto Sans KR', sans-serif; font-size: 10pt; line-height: 1.55; color: #1a1a1a; }
h1 { font-size: 17pt; page-break-before: always; border-bottom: 2px solid #1f3a5f; padding-bottom: 4px; color: #1f3a5f; }
h1.cover { page-break-before: avoid; }
h2 { font-size: 13pt; margin-top: 1.4em; color: #1f3a5f; page-break-after: avoid; }
h3 { font-size: 11pt; margin-top: 1.1em; page-break-after: avoid; border-left: 4px solid #8aa4c8; padding-left: 6px; }
p { margin: 0.35em 0; }
blockquote { margin: 0.6em 0; padding: 0.3em 0.9em; background: #f2f5fa; border-left: 3px solid #8aa4c8; color: #333; }
table { border-collapse: collapse; width: 100%; margin: 0.6em 0; font-size: 9pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c5cfdd; padding: 3px 6px; vertical-align: top; }
th { background: #e8eef7; }
hr { border: 0; border-top: 1px solid #d0d7e2; margin: 1em 0; }
.cover-page { height: 235mm; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }
.cover-page .t { font-size: 30pt; font-weight: 700; color: #1f3a5f; }
.cover-page .s { font-size: 16pt; margin-top: 10mm; }
.cover-page .m { font-size: 10pt; margin-top: 14mm; color: #666; }
li { margin: 0.1em 0; }
"""

def season_title(md_path):
    first = open(md_path, encoding='utf8').readline()
    m = re.match(r'#\s*S\d+\s*·\s*(.+?)\s*·\s*제', first)
    return m.group(1) if m else ''

def pandoc(files):
    parts = []
    for f in files:
        parts.append(open(f, encoding='utf8').read().rstrip() + '\n')
    src = '\n\n'.join(parts)
    r = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5'], input=src.encode('utf8'),
                       capture_output=True, check=True)
    return r.stdout.decode('utf8')

js = """
const { chromium } = require('playwright');
(async () => {
  const [,, htmlPath, pdfPath, label] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + htmlPath, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: pdfPath, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;font-size:8px;color:#777;text-align:center;font-family:sans-serif">' + label + ' — <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' } });
  await b.close();
})();
"""
js_path = os.path.join(tempfile.gettempdir(), 'render_pdf.js')
open(js_path, 'w').write(js)

for n in seasons:
    d = f's{n:02d}'
    eps = sorted(glob.glob(f'{d}/ep*.md'))
    idx = f'{d}/_index.md'
    files = eps + ([idx] if os.path.exists(idx) else [])
    title = season_title(eps[0])
    body = pandoc(files)
    cover = (f'<div class="cover-page"><div class="t">A Redação</div>'
             f'<div class="s">시즌 {n} · {html.escape(title)}</div>'
             f'<div class="m">브라질 포르투갈어 낭독 학습 시리즈 · 전 {len(eps)}화 + A–Z 색인<br>모든 인물과 기관은 허구입니다</div></div>')
    doc = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>A Redação S{n}</title><style>{CSS}</style></head><body>{cover}{body}</body></html>'
    hp = os.path.join(tempfile.gettempdir(), f'ctl_s{n:02d}.html')
    open(hp, 'w', encoding='utf8').write(doc)
    pdf = os.path.join(out_dir, f'A_Redacao_S{n:02d}.pdf')
    subprocess.run(['node', js_path, hp, pdf, f'A Redação · S{n} {title}'], check=True,
                   env={**os.environ, 'NODE_PATH': subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()})
    print(n, os.path.getsize(pdf)//1024, 'KB')
