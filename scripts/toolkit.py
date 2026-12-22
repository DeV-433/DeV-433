"""Build the two GitHub toolkit layouts from the local icon badges."""
from pathlib import Path
import re
from html import escape

assets = Path(__file__).resolve().parents[1] / 'assets'
groups = [
    ('Models & agents', ['pytorch', 'tensorflow', 'langchain', 'langgraph']),
    ('Search & data', ['faiss', 'chromadb', 'pinecone', 'neo4j', 'mysql']),
    ('Languages', ['python', 'cplusplus', 'openjdk']),
    ('APIs & interfaces', ['fastapi', 'nodedotjs', 'react']),
    ('Tools & platforms', ['git', 'docker', 'aws', 'arduino']),
]


def badge(key, x, y, width):
    src = (assets / 'tools' / f'{key}.svg').read_text()
    name = re.search(r'<title>(.*?)</title>', src)[1]
    icon = src[src.index('<g '):src.rindex('</g>')+4]
    icon = icon.replace('translate(9 7) scale(.75)', 'translate(8 5) scale(.67)')
    return f'''<g transform="translate({x} {y})"><rect rx="7" fill="url(#key)" stroke="url(#rim)" filter="url(#lift)" width="{width}" height="26"/>
{icon}
<text x="29" y="17">{name}</text></g>'''


def render(mobile):
    width = 338 if mobile else 720
    y = 10
    parts = []
    for title, keys in groups:
        parts.append(f'''<g transform="translate(10 {y})">
<rect rx="7" width="{width-20 if mobile else 156}" height="26" fill="url(#well)" stroke="url(#inset)"/>
<path d="M14 5Q14 13 22 13Q14 13 14 21Q14 13 6 13Q14 13 14 5" fill="#75e5ca"/>
<text x="28" y="17" fill="#92f2d8">{escape(title)}</text></g>''')
        if mobile:
            y += 31
        columns = (2 if len(keys) == 4 else 3) if mobile else 5
        for index, key in enumerate(keys):
            row, col = divmod(index, columns)
            count = min(columns, len(keys) - row * columns) if mobile else 5
            step = (width - 14) // count if mobile else 108
            x = (10 if mobile else 176) + col * step
            parts.append(badge(key, x, y + 31*row, step - 6 if mobile else 102))
        y += 34 + (len(keys)-1)//columns*31 + (3 if mobile else 0)
    height = y + (0 if mobile else 2)
    out = assets / 'sections' / ('skills-mobile.svg' if mobile else 'skills.svg')
    header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="monospace" font-size="11.5" fill="#ebfffb">
<title>AI engineering toolkit</title>
<defs>
<filter id="lift" x="-35%" y="-50%" width="170%" height="200%" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceAlpha" stdDeviation="1.65" result="blur"/>
  <feOffset in="blur" dx="-1.5" dy="-2" result="light"/>
  <feFlood flood-color="#b3e6fa" flood-opacity="0.13"/><feComposite in2="light" operator="in" result="shine"/>
  <feOffset in="blur" dx="2" dy="3" result="shade"/>
  <feFlood flood-color="#000711" flood-opacity="0.82"/><feComposite in2="shade" operator="in" result="shadow"/>
  <feMerge><feMergeNode in="shine"/><feMergeNode in="shadow"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter><linearGradient id="key" x2=".2" y2="1"><stop stop-color="#213542"/><stop offset="1" stop-color="#13232f"/></linearGradient><linearGradient id="rim" x2=".2" y2="1"><stop stop-color="#3a525e"/><stop offset="1" stop-color="#060e17"/></linearGradient><linearGradient id="well" x2=".2" y2="1"><stop stop-color="#06101a"/><stop offset="1" stop-color="#0e202a"/></linearGradient><linearGradient id="inset" x2=".2" y2="1"><stop stop-color="#030b12"/><stop offset="1" stop-color="#30444f"/></linearGradient><linearGradient id="tray" x2=".2" y2="1"><stop stop-color="#172733"/><stop offset="1" stop-color="#0f1a25"/></linearGradient>
</defs>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="15" fill="url(#tray)" stroke="url(#rim)"/>'''
    out.write_text('\n'.join([header, *parts, '</svg>', '']))


if __name__ == '__main__':
    render(False)
    render(True)
