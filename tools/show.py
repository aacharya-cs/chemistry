#!/usr/bin/env python3
"""Render the PDF pages that contain some text, so a figure or page can be looked at.

    python3 tools/show.py build/test-vol2-ch06-haloalkanes.pdf "backside attack"
    python3 tools/show.py build/test-vol2-ch06-haloalkanes.pdf 5        # a page number
    python3 tools/show.py main.pdf "Born--Haber" --dpi 110

Writes build/show/<pdfname>-p<N>.png for each matching page (at most 3) and prints
the paths; open them with an image viewer (or the Read tool).  Text matching ignores
case and runs of white space.  Uses ghostscript only (no poppler needed).
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def page_texts(pdf):
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=txtwrite',
                        f'-sOutputFile={d}/p%04d.txt', str(pdf)], capture_output=True)
        return [f.read_text(errors='replace') for f in sorted(Path(d).glob('p*.txt'))]


def norm(t):
    # txtwrite often drops the spaces between words, so compare without any white space
    return re.sub(r'\s+', '', t).lower()


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    pdf = Path(sys.argv[1])
    key = sys.argv[2]
    dpi = 90
    if '--dpi' in sys.argv:
        dpi = int(sys.argv[sys.argv.index('--dpi') + 1])
    if key.isdigit():
        pages = [int(key)]
    else:
        k = norm(key)
        pages = [i + 1 for i, t in enumerate(page_texts(pdf)) if k in norm(t)][:3]
    if not pages:
        print('no page contains', repr(key))
        return 1
    outdir = ROOT / 'build' / 'show'
    outdir.mkdir(parents=True, exist_ok=True)
    for p in pages:
        out = outdir / f'{pdf.stem}-p{p}.png'
        subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=png16m', f'-r{dpi}',
                        f'-dFirstPage={p}', f'-dLastPage={p}', f'-sOutputFile={out}', str(pdf)], check=True)
        print(out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
