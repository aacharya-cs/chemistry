#!/usr/bin/env python3
"""Mechanical quality gate for chapters (the countable part of CLAUDE.md's quality bar).

    python3 tools/qualitygate.py                          # every chapter
    python3 tools/qualitygate.py chapters/vol2/ch06-haloalkanes.tex chapters/vol1

For each chapter file it prints PASS or FAIL with the reasons:
  structure   \\ncertchapter first (after an optional \\partdivider); a "What this chapter
              does" motivbox; Summary, then Problem Types, then Practice Problems (with
              Answers, same count) and optionally Challenge Problems
  upgrade     no TODO(upgrade) left; no box with an empty title; no hard-coded figure number
  problems    every problem type has Tell, Method and Trap; every problem has a level in
              {NEET, JEE Main, JEE Advanced}, a solution, and levels in difficulty order
  content     minimum counts (thresholds below)
  figures     every \\tikzfig/\\figinput file exists; every figure label is cited with \\ref
  style       tools/stylecheck.py finds nothing in the file
  build       the file's last single-chapter build (build/test-*.log) is newer than the file,
              with no errors and no overfull box over 1pt
  references  every \\ref/\\chref target is defined somewhere in the book
The qualitative bar is judged by a reader against tools/quality-rubric.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import stylecheck  # noqa: E402

MIN = {'worked examples': 4, 'misconceptions': 2, 'problem types': 3, 'practice problems': 10,
       'figures': 2, 'summary items': 6}
LEVELS = ['NEET', 'JEE Main', 'JEE Advanced']
BOXES = r'(ideabox|keybox|defbox|exbox|beyondbox|reactionbox|mechbox|derivbox|remarkbox|methodbox|tablebox|archetype)'


def strip(s):
    return '\n'.join(stylecheck.strip_comment(line) for line in s.splitlines())


def section_body(s, title):
    m = re.search(r'\\section\*?\{' + re.escape(title) + r'\}', s)
    if not m:
        return ''
    n = re.search(r'\\section\*?\{', s[m.end():])
    return s[m.end(): m.end() + n.start()] if n else s[m.end():]


def all_labels():
    labs = set()
    for f in (ROOT / 'chapters').rglob('*.tex'):
        t = strip(f.read_text())
        labs |= set(re.findall(r'\\(?:ch)?label\{([^}]+)\}', t))
        labs |= set(re.findall(r'\\figcaption\{([^}]+)\}', t))
    return labs


def items(body):
    """Top-level \\item count (items of nested lists are not counted)."""
    depth = n = 0
    for m in re.finditer(r'\\(begin|end)\{(enumerate|itemize|description)\}|\\item\b', body):
        if m.group(1) == 'begin':
            depth += 1
        elif m.group(1) == 'end':
            depth -= 1
        elif depth <= 1:
            n += 1
    return n


def check(path, labels):
    raw_text = path.read_text()
    s = strip(raw_text)
    fails, warns = [], []

    # structure
    head = re.sub(r'\\partdivider\{.*?\n(?=\\ncertchapter)', '', s, flags=re.S).lstrip()
    if not head.startswith('\\ncertchapter'):
        fails.append('does not start with \\ncertchapter (after an optional \\partdivider)')
    if not re.search(r'\\begin\{motivbox\}\{What this chapter does', s):
        fails.append('no "What this chapter does" motivbox after the opening')
    order = [t for t in ('Summary', 'Problem Types', 'Practice Problems', 'Challenge Problems')
             if re.search(r'\\section\{' + t + r'\}', s)]
    pos = [s.find('\\section{' + t + '}') for t in order]
    for t in ('Summary', 'Problem Types', 'Practice Problems'):
        if t not in order:
            fails.append(f'missing section {t}')
    if pos != sorted(pos):
        fails.append('end sections out of order: ' + ', '.join(order))
    prac = section_body(s, 'Practice Problems')
    if prac:
        q, _, a = prac.partition('\\subsection*{Answers}')
        if not a:
            fails.append('Practice Problems has no \\subsection*{Answers}')
        elif items(q) != items(a):
            fails.append(f'practice problems ({items(q)}) and answers ({items(a)}) differ in number')

    # upgrade leftovers
    if 'TODO(upgrade)' in raw_text:
        fails.append('TODO(upgrade) left in the file')
    empty = re.findall(r'\\begin\{' + BOXES + r'\}\{\s*\}', s)
    if empty:
        fails.append(f'{len(empty)} box(es) with an empty title')
    if re.search(r'Figure \d+\.\d+', s):
        fails.append('hard-coded figure number')

    # problems
    pt = section_body(s, 'Problem Types')
    archs = re.findall(r'\\begin\{archetype\}(.*?)\\end\{archetype\}', pt, re.S)
    for i, a in enumerate(archs, 1):
        title = re.match(r'\{([^}]*)', a).group(1)[:40]
        for k in ('\\tell', '\\method', '\\trap'):
            if k not in a:
                fails.append(f'problem type {i} ({title}) lacks {k}')
        probs = re.findall(r'\\prob\{([^}]*)\}', a)
        if not probs:
            fails.append(f'problem type {i} ({title}) has no problems')
        bad = [p for p in probs if p not in LEVELS]
        if bad:
            fails.append(f'problem type {i} ({title}): levels not in {LEVELS}: {sorted(set(bad))}')
        else:
            ranks = [LEVELS.index(p) for p in probs]
            if ranks != sorted(ranks):
                fails.append(f'problem type {i} ({title}): levels not in difficulty order')
        for chunk in re.split(r'\\prob\{', a)[1:]:
            if '\\sol' not in chunk:
                fails.append(f'problem type {i} ({title}): a problem has no \\sol')
                break

    # content
    counts = {
        'worked examples': len(re.findall(r'\\begin\{exbox\}', s)),
        'misconceptions': len(re.findall(r'\\begin\{(misconception|trapbox)\}', s)),
        'problem types': len(archs),
        'practice problems': items(prac.partition('\\subsection*{Answers}')[0]) if prac else 0,
        'figures': len(re.findall(r'\\figcaption\{', s)),
        'summary items': items(section_body(s, 'Summary')),
    }
    for k, v in counts.items():
        if v < MIN[k]:
            (warns if k == 'figures' else fails).append(f'{k}: {v} < {MIN[k]}')

    # figures
    for name in re.findall(r'\\(?:tikzfig|figinput)\{([^}]+)\}', s):
        if not list((ROOT / 'figures').glob(f'*/{name}.tex')):
            fails.append(f'figure file missing: {name}')
    for lab in re.findall(r'\\figcaption\{([^}]+)\}', s):
        if not re.search(r'\\ref\{' + re.escape(lab) + r'\}', s):
            fails.append(f'figure not cited in the text: {lab}')

    # style
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        sys.argv = ['stylecheck', str(path.relative_to(ROOT))]
        stylecheck.main()
    n = [ln for ln in buf.getvalue().splitlines() if not ln.endswith('file(s)') and not ln.startswith('duplicate')]
    if n:
        fails.append(f'stylecheck: {len(n)} issue(s), first: {n[0][:110]}')

    # build
    rel = path.relative_to(ROOT / 'chapters').with_suffix('')
    log = ROOT / 'build' / f'test-{str(rel).replace("/", "-")}.log'
    if not log.exists():
        fails.append(f'no single-chapter build log ({log.name}): run tools/chapter.sh {rel}')
    else:
        if log.stat().st_mtime < path.stat().st_mtime:
            fails.append('build log older than the file: rebuild with tools/chapter.sh')
        L = log.read_text(errors='replace')
        e = len(re.findall(r'(?m)^!', L))
        if e:
            fails.append(f'{e} LaTeX error(s) in the last build')
        over = [float(x) for x in re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide', L)]
        big = [x for x in over if x > 1.0]
        if big:
            fails.append(f'{len(big)} overfull box(es) over 1pt (max {max(big):.1f}pt)')
        if 'Missing character' in L:
            fails.append('missing glyphs (Missing character in the log)')

    # references
    for r in re.findall(r'\\(?:ref|chref|pageref)\{([^}]+)\}', s) + \
            [x for pair in re.findall(r'\\chsref\{([^}]+)\}\{([^}]+)\}', s) for x in pair]:
        if r not in labels:
            fails.append(f'undefined reference {r}')
    return fails, warns, counts


def main():
    args = [a for a in sys.argv[1:]]
    paths = []
    for a in args or ['chapters/vol1', 'chapters/vol2', 'chapters/vol3', 'chapters/vol4']:
        p = ROOT / a
        paths += sorted(p.glob('ch*.tex')) if p.is_dir() else [p]
    labels = all_labels()
    bad = 0
    for p in paths:
        fails, warns, counts = check(p, labels)
        status = 'PASS' if not fails else 'FAIL'
        bad += bool(fails)
        print(f'{status}  {p.relative_to(ROOT)}  ' + ', '.join(f'{k} {v}' for k, v in counts.items()))
        for f in fails:
            print(f'      fail: {f}')
        for w in warns:
            print(f'      warn: {w}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
