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
heading = 'Featured Publication' if len(items) == 1 else 'Publications'
categories = [
    ('Project & Program Management', 'Frameworks, methodologies, practical guidance.'),
    ('Enterprise Transformation', 'Transformation capabilities, governance, execution.'),
    ('Operational Excellence', 'Process improvement, operational frameworks.'),
    ('Training Materials', 'Structured learning resources.'),
]
cards = '\n'.join(f'<div class="card"><h3>{escape(name)}</h3><p>{escape(text)}</p></div>' for name, text in categories)
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Praxis Folio</title><style>body{{font-family:system-ui,sans-serif;background:#1a1024;color:#f7f1fb;margin:0}}header{{padding:4rem 1.5rem;background:#2a1a3a;text-align:center}}main{{max-width:850px;margin:auto;padding:2rem 1.5rem}}article{{border:1px solid #4d3a63;border-left:6px solid #d1578f;border-radius:12px;padding:1.5rem;margin:1rem 0;background:#251733}}article:nth-of-type(even){{background:#1d1c40;border-color:#3f3d78;border-left-color:#8f7bea}}a{{display:inline-block;color:white;background:#b03a70;padding:.7rem 1rem;border-radius:6px;margin:.2rem;text-decoration:none;font-weight:600}}article:nth-of-type(even) a{{background:#5b4bc4}}a:focus-visible{{outline:3px solid #fff}}h2{{overflow-wrap:anywhere}}header p{{max-width:640px;margin:.6rem auto}}.lead{{color:#d3c6e0}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1rem;margin:0 0 2.5rem}}.card{{border:1px solid #4d3a63;border-radius:12px;padding:1.2rem;background:#201430}}.card h3{{margin:0 0 .4rem;font-size:1.05rem}}.card p{{margin:0;color:#d3c6e0}}</style></head><body><header><h1>The Praxis Folio</h1><p>Frameworks · Insights · Training Materials</p><p class="lead">A curated knowledge library for Project Management, Operational Excellence &amp; Enterprise Transformation.</p><p><a href="#publications">Explore the Library</a></p></header><main><section class="grid">{cards}</section><h2 id="publications">{heading}</h2>{body}</main></body></html>'''
(site / 'index.html').write_text(html, encoding='utf-8')
print(f'Published {len(items)} HTML documents')
