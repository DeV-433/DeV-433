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
    return f'''<g transform="translate({x} {y})"><rect rx="7" fill="#091c26" width="{width}" height="26"/>
{icon}
<text x="29" y="17">{name}</text></g>'''


def render(mobile):
    width = 320 if mobile else 720
    y = 1
    parts = []
    for title, keys in groups:
        parts.append(f'''<g transform="translate(1 {y})">
<rect rx="7" width="{width-2 if mobile else 158}" height="26" fill="#0c2933"/>
<path d="M14 5Q14 13 22 13Q14 13 14 21Q14 13 6 13Q14 13 14 5" fill="#75e5ca"/>
<text x="28" y="17" fill="#92f2d8">{escape(title)}</text></g>''')
        if mobile:
            y += 31
        columns = (2 if len(keys) == 4 else 3) if mobile else 5
        for index, key in enumerate(keys):
            row, col = divmod(index, columns)
            count = min(columns, len(keys) - row * columns) if mobile else 5
            step = 324 // count if mobile else 111
            x = (1 if mobile else 168) + col * step
            parts.append(badge(key, x, y + 31*row, step - 6 if mobile else 106))
        y += 34 + (len(keys)-1)//columns*31 + (3 if mobile else 0)
    height = y - (10 if mobile else 7)
    out = assets / 'sections' / ('skills-mobile.svg' if mobile else 'skills.svg')
    header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="monospace" font-size="11.5" fill="#ebfffb">
<title>AI engineering toolkit</title>
<style>rect{{stroke:#225052}}</style>'''
    out.write_text('\n'.join([header, *parts, '</svg>', '']))


if __name__ == '__main__':
    render(False)
    render(True)
