#!/usr/bin/env python3
"""Složí kapitoly (NN-nazev.html) do jednoho PDF.
Použití: build.py SLOZKA_S_KAPITOLAMI VYSTUP.pdf --predmet "KIV/PTE" [--bez-obsahu]"""
import argparse, asyncio, glob, html, os, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
A = (Path(__file__).resolve().parent.parent / 'assets').as_uri()
BARVY = ['#1f4fd8', '#0b7748', '#b0206a', '#6237c4', '#00707e', '#a84600']
FRAZE = ['pojďme', 'ponořme', 'představ si', 'určitě znáš', 'možná tě napad', 'podíváme se', 'ukážeme si', 'v této kapitole', 'v následující', 'gratul', 'jednoduše řečeno', 'jinými slovy', 'klíčov', 'je důležité si uvědomit',
         'důležité je', 'nejen', 'v dnešní', 'hraje roli', 'zásadní roli', 'skvěl', 'neboj', 'zvládneš', 'háček', 'a to je celé', 'kouzlo',
         'zní to', 'tajemství', 'superschopnost', 'na závěr', 'shrňme', 'není to jen', 'v podstatě', 'jak už bylo', 'jinak řečeno', 'je dobré vědět', 'to znamená, že', '—', ' – ']

def nbsp(h):
    out, skip = [], 0
    for p in re.split(r'(<[^>]+>|\\\(.*?\\\)|\\\[.*?\\\])', h, flags=re.S):
        if re.match(r'<(pre|code|svg|style)\b', p): skip += 1
        if re.match(r'</(pre|code|svg|style)>', p): skip -= 1
        if not skip and not p.startswith(('<', '\\')):
            p = re.sub(r'(?<!\w)([kKsSvVzZoOuUaAiI]|\d+) (?=\w)', '\\1\u00a0', p)
        out.append(p)
    return ''.join(out)

CZ = 'áčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ'
def cz_vzorce(h):
    # KaTeX rozkládá písmena s diakritikou a čárky sází vedle; schovat je a po vysázení vrátit
    f = lambda m: ''.join(chr(0x48A + CZ.index(c)) if c in CZ else c for c in m[0])
    return re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', f, h, flags=re.S)

def css(kap, predmet):
    F = []
    for w, st in ((400, 'normal'), (400, 'italic'), (700, 'normal'), (800, 'normal')):
        for l, u in (('latin-ext', 'U+100-2AF,U+1E00-1EFF,U+20A0-20C0'), ('latin', 'U+0-FF,U+2B0-36F,U+2000-206F,U+2190-21FF,U+2212')):
            F.append(f'@font-face{{font-family:Atk;font-weight:{w};font-style:{st};unicode-range:{u};src:url("{A}/fonts/atkinson-hyperlegible-next-{l}-{w}-{st}.woff2")}}')
    for l, u in (('latin-ext', 'U+100-2AF'), ('latin', 'U+0-FF,U+2000-206F')):
        F.append(f'@font-face{{font-family:Scp;unicode-range:{u};src:url("{A}/fonts/source-code-pro-{l}-400-normal.woff2")}}')
    q = lambda s: s.replace('\\', '').replace('"', '\\"')
    F.append('@page{size:A4;margin:15mm 24mm 17mm 24mm;@bottom-right{content:counter(page);font:700 10pt Atk}@bottom-left{content:"%s";font:9pt Atk;color:#5a5d66}}' % q(predmet))
    for i, k in enumerate(kap):
        F.append('@page k%d{@bottom-left{content:"%s  ·  %s";font:9pt Atk;color:#5a5d66}@right-top{content:"";background:%s;width:6mm;height:24mm;margin-left:18mm;margin-top:%dmm}}'
                 % (i, q(predmet), q(k['t']), k['c'], (i * 25) % 200))
        F.append(f'#k{i}{{page:k{i};--c:{k["c"]}}}')
    return '\n'.join(F)

def dokument(kap, predmet, obsah, strany):
    toc = ''
    if obsah:
        li = ''.join(f'<li><i style="--c:{k["c"]}"></i><a href="#k{i}">{html.escape(k["t"])}</a><b>{strany.get(i, "")}</b></li>' for i, k in enumerate(kap))
        toc = f'<section class="k"><header style="background:#17181c;padding-left:9mm"><h1>{html.escape(predmet)}</h1><p>Příprava na zkoušku</p></header><ol class="obsah">{li}</ol></section>'
    body = ''.join(f'<section class="k" id="k{i}">{cz_vzorce(nbsp(k["h"]))}</section>' for i, k in enumerate(kap))
    return (f'<!doctype html><html lang="cs"><head><meta charset="utf-8"><title>{html.escape(predmet)}: příprava na zkoušku</title>'
            f'<link rel="stylesheet" href="{A}/katex/katex.min.css"><link rel="stylesheet" href="{A}/style.css"><style>{css(kap, predmet)}</style></head><body>{toc}{body}'
            f'<script src="{A}/katex/katex.min.js"></script><script src="{A}/katex/auto-render.min.js"></script>'
            '<script>renderMathInElement(document.body,{delimiters:[{left:"\\\\[",right:"\\\\]",display:true},{left:"\\\\(",right:"\\\\)",display:false}],throwOnError:false,strict:false});'
            'const Z="' + CZ + '",w=document.createTreeWalker(document.body,4);while(w.nextNode())if(w.currentNode.parentElement.closest(".katex"))w.currentNode.data=w.currentNode.data.replace(/[\\u048a-\\u04a7]/g,c=>Z[c.charCodeAt(0)-0x48a])</script></body></html>')

async def tisk(src, pdf):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = None
        for kw in ({}, {'channel': 'chrome'}, {'channel': 'msedge'}, {'executable_path': '/usr/bin/chromium'}):  # stačí nainstalovaný Chrome nebo Edge
            try: b = await p.chromium.launch(**kw); break
            except Exception as e: chyba = e
        if not b: raise SystemExit(f'Nenašel jsem Chrome ani Edge. Spusť: python -m playwright install chromium\n{chyba}')
        g = await b.new_page(viewport={'width': 612, 'height': 1000})
        await g.goto(Path(src).as_uri()); await g.evaluate('document.fonts.ready')
        err = await g.evaluate('''()=>[...document.querySelectorAll(".katex-error")].map(e=>"vzorec nejde vysázet: "+e.textContent)
          .concat([...document.querySelectorAll(".k>*,td,.uloha>*")].filter(e=>e.scrollWidth>e.clientWidth+3&&e.clientWidth).map(e=>"přetéká do strany: "+e.textContent.slice(0,60)))''')
        await g.pdf(path=pdf, prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
        await b.close(); return err

def main():
    a = argparse.ArgumentParser(); a.add_argument('slozka'); a.add_argument('pdf'); a.add_argument('--predmet', required=True); a.add_argument('--bez-obsahu', action='store_true')
    a = a.parse_args(); kap = []
    for f in sorted(glob.glob(os.path.join(a.slozka, '[0-9]*.html'))):
        h = open(f, encoding='utf-8').read(); m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
        if not m: sys.exit(f'{f}: chybí <h1>')
        kap.append(dict(h=h, t=html.unescape(re.sub('<[^>]+>', '', m[1])).strip(), c=BARVY[len(kap) % len(BARVY)], f=f))
        txt = re.sub(r'<svg.*?</svg>|<pre.*?</pre>|<[^>]+>', ' ', h, flags=re.S).lower()
        hit = [x for x in FRAZE if x in txt]
        for o in re.findall(r'<p\b[^>]*>(.*?)</p>', h, re.S):
            n = len(re.sub(r'<[^>]+>|\\\(.*?\\\)', ' ', o).split())
            if n > 60: print(f'DLOUHÉ {os.path.basename(f)}: {n} slov: {html.unescape(re.sub("<[^>]+>", "", o)).strip()[:60]}…')
        if hit: print(f'STYL {os.path.basename(f)}: zkontroluj {hit}')
    if not kap: sys.exit('žádné kapitoly NN-*.html')
    src = os.path.abspath(os.path.join(a.slozka, '_cele.html')); strany = {}
    from pypdf import PdfReader
    for _ in range(1 if a.bez_obsahu else 2):
        open(src, 'w', encoding='utf-8').write(dokument(kap, a.predmet, not a.bez_obsahu, strany))
        err = asyncio.run(tisk(src, a.pdf)); r = PdfReader(a.pdf)
        top = [o for o in r.outline if not isinstance(o, list)][0 if a.bez_obsahu else 1:]
        strany = {i: r.get_destination_page_number(o) + 1 for i, o in enumerate(top)}
    for e in err: print('CHYBA', e)
    for i, p in enumerate(r.pages, 1):
        if len(p.extract_text()) < 350 and (i > 1 or a.bez_obsahu): print(f'PRÁZDNO strana {i}: skoro bez textu')
    print(f'{a.pdf}: {len(r.pages)} stran'); sys.exit(1 if err else 0)
main()
