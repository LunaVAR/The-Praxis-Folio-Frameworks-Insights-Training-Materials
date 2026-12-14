from pathlib import Path
from html import escape, unescape
from urllib.parse import quote
import re
import shutil

root = Path(__file__).resolve().parents[1]
source = root / 'publications'
site = root / '_site'
if site.exists():
    shutil.rmtree(site)
(site / 'publications').mkdir(parents=True)
items = []
for file in sorted(source.glob('*.html'), key=lambda p: p.name.casefold()):
    shutil.copy2(file, site / 'publications' / file.name)
    text = file.read_text(encoding='utf-8', errors='replace')
    match = re.search(r'<title\b[^>]*>(.*?)</title\s*>', text, re.I | re.S)
    title = unescape(re.sub(r'<[^>]+>', '', match.group(1)).strip()) if match else file.stem
    url = 'publications/' + quote(file.name)
    items.append(f'<article><h2>{escape(title)}</h2><p><a href="{url}">Read online</a> <a href="{url}" download>Download HTML</a></p></article>')
body = '\n'.join(items) if items else '<p>Publications coming soon.</p>'
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Praxis Folio</title><style>body{{font-family:system-ui,sans-serif;background:#0d1728;color:#f3f6fc;margin:0}}header{{padding:4rem 1.5rem;background:#17253d;text-align:center}}main{{max-width:850px;margin:auto;padding:2rem 1.5rem}}article{{border:1px solid #42536d;border-radius:12px;padding:1.5rem;margin:1rem 0;background:#192a43}}a{{display:inline-block;color:white;background:#285fc7;padding:.7rem 1rem;border-radius:6px;margin:.2rem;text-decoration:none}}a:focus-visible{{outline:3px solid #fff}}h2{{overflow-wrap:anywhere}}</style></head><body><header><h1>The Praxis Folio</h1><p>Frameworks · Insights · Training Materials</p></header><main><h2>Publications</h2>{body}</main></body></html>'''
(site / 'index.html').write_text(html, encoding='utf-8')
print(f'Published {len(items)} HTML documents')
