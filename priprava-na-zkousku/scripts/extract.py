#!/usr/bin/env python3
"""Vytáhne z přednášek text po slajdech a vykreslí slajdy, kde text nestačí. Windows, macOS i Linux.
Použití: extract.py VYSTUPNI_SLOZKA prednaska1.pdf [prednaska2.pdf ...]   (jde i složka nebo *.pdf)
         extract.py --strany SOUBOR.pdf VYSTUPNI_SLOZKA [1,5,8-12]         (vykreslí strany do PNG)"""
import glob, os, re, sys
import pymupdf
sys.stdout.reconfigure(encoding='utf-8')
znaku = lambda x: len(re.sub(r'\s', '', x))
def obr(d, i, cesta, dpi=80): d[i - 1].get_pixmap(dpi=dpi).save(cesta)

if sys.argv[1] == '--strany':
    pdf, out = sys.argv[2:4]; os.makedirs(out, exist_ok=True); d = pymupdf.open(pdf); vyber = range(1, len(d) + 1)
    if len(sys.argv) > 4:
        vyber = [j for c in sys.argv[4].split(',') for j in range(int(c.split('-')[0]), int(c.split('-')[-1]) + 1)]
    for i in vyber: obr(d, i, os.path.join(out, f's{i:03d}.png'))
    print(f'vykresleno {len(vyber)} stran do {out}'); sys.exit()

out = sys.argv[1]; os.makedirs(out, exist_ok=True); pdfs = []
klic = lambda p: [int(x) if x.isdigit() else x.lower() for x in re.split(r'(\d+)', os.path.basename(p))]
for a in sys.argv[2:]:
    if os.path.isdir(a): pdfs += sorted(glob.glob(os.path.join(glob.escape(a), '*.pdf')), key=klic)
    elif os.path.exists(a): pdfs.append(a)
    else: pdfs += sorted(glob.glob(a), key=klic)
if not pdfs: sys.exit('nenašel jsem žádné PDF')
for n, p in enumerate(pdfs, 1):
    base = f'{n:02d}'; d = pymupdf.open(p); t = [s.get_text(sort=True) for s in d]
    with open(os.path.join(out, base + '.txt'), 'w', encoding='utf-8') as f:
        f.write(f'# {os.path.basename(p)}\n')
        for i, x in enumerate(t, 1): f.write(f'\n=== s. {i} ===\n{x.rstrip()}\n')
    malo = {i for i, x in enumerate(t, 1) if znaku(x) < 150}
    vyskyt = {}  # obrázek na většině slajdů je šablona, ne obsah
    for s in d:
        for x in {im[0] for im in s.get_images()}: vyskyt[x] = vyskyt.get(x, 0) + 1
    look = malo | {i for i, s in enumerate(d, 1) for im in s.get_images() if im[2] * im[3] > 60000 and (len(d) < 4 or vyskyt[im[0]] < len(d) / 2)}
    look |= {i for i, s in enumerate(d, 1) if len(s.get_drawings()) > 40}  # schémata kreslená vektorově
    for i in sorted(look): obr(d, i, os.path.join(out, f'{base}-s{i:03d}.png'))
    print(f'{base} {os.path.basename(p)}: {len(t)} slajdů, prohlédnout jako obrázek: {sorted(look) or "nic"}')
