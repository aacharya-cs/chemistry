#!/usr/bin/env python3
"""One-off converter: the two pandoc-Markdown source books -> book chapters.

    python3 -I tools/convert/md2tex.py SOURCES_DIR [VOL/CH ...]   (e.g. 1/5: that chapter only)

SOURCES_DIR holds Organic_Chemistry_source/ and Physical_Chemistry_source/
(the extracted zips).  Writes chapters/vol1 (Physical Chemistry),
chapters/vol2 (Organic Chemistry) and one file per figure in figures/vol1,
figures/vol2.  This is the mechanical first pass; each chapter is then edited
by hand into the house style (see CLAUDE.md).  Kept for reference only.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LUA = Path(__file__).with_name('tables.lua')

# (volume, number, file slug, chapter label, short prefix for labels/figures)
VOL1 = [
    (1, 'basic-concepts', 'ch:basic', 'basic'),
    (2, 'atom', 'ch:atom', 'atom'),
    (3, 'periodicity', 'ch:periodic', 'periodic'),
    (4, 'bonding', 'ch:bonding', 'bond'),
    (5, 'thermodynamics', 'ch:thermo', 'thermo'),
    (6, 'equilibrium', 'ch:equilibrium', 'eqm'),
    (7, 'redox', 'ch:redox', 'redox'),
    (8, 'gases-liquids', 'ch:gases', 'gas'),
]
VOL2 = [
    (1, 'foundations', 'ch:orgfound', 'found'),
    (2, 'isomerism', 'ch:isomerism', 'isomer'),
    (3, 'electronic-effects', 'ch:electronic', 'elec'),
    (4, 'purification', 'ch:purification', 'purif'),
    (5, 'hydrocarbons', 'ch:hydrocarbons', 'hydro'),
    (6, 'haloalkanes', 'ch:halo', 'halo'),
    (7, 'alcohols', 'ch:alcohols', 'alc'),
    (8, 'carbonyls', 'ch:carbonyl', 'carbonyl'),
    (9, 'carboxylic-acids', 'ch:acids', 'acid'),
    (10, 'amines', 'ch:amines', 'amine'),
    (11, 'biomolecules', 'ch:biomolecules', 'bio'),
    (12, 'polymers', 'ch:polymers', 'poly'),
    (13, 'road-map', 'ch:roadmap', 'roadmap'),
]

# part dividers: (volume, first chapter) -> (letter, title, thesis, chapters in part)
PARTS = {
    (1, 1): ('A', 'Atoms, Moles and the Periodic Table',
             'Chemistry counts particles it cannot see. This part fixes the units of that counting, '
             'opens the atom to find the electrons that decide all of chemistry, and shows how their '
             'arrangement repeats across the periodic table.', [1, 2, 3]),
    (1, 4): ('B', 'Bonds and Energy',
             'Why atoms join, what shapes the molecules they make, and the energy bookkeeping that decides '
             'whether any change can happen at all.', [4, 5]),
    (1, 6): ('C', 'Equilibrium, Electron Transfer and the Gaseous State',
             'Reactions that stop part-way, reactions that move electrons, and the simplest state of '
             'matter, the gas, whose laws underlie the rest.', [6, 7, 8]),
    (2, 1): ('A', 'Structure, Electrons and Analysis',
             'The language of organic structure and names, the shapes molecules take in three dimensions, '
             'the handful of electronic ideas that decide where every reaction happens, and the laboratory '
             'methods that establish what a compound is.', [1, 2, 3, 4]),
    (2, 5): ('B', 'Hydrocarbons and Halogen Compounds',
             'The carbon skeletons themselves, and the carbon--halogen bond whose substitution and '
             'elimination reactions are the template for the rest of the subject.', [5, 6]),
    (2, 7): ('C', 'Oxygen and Nitrogen Functional Groups',
             'Alcohols, phenols, ethers, carbonyl compounds, acids and amines: the functional groups of '
             'almost every drug, dye and fragrance, read through the same few ideas.', [7, 8, 9, 10]),
    (2, 11): ('D', 'Molecules of Life, Materials and the Road Map',
              'The molecules of living things, the giant molecules of materials, and finally one map that '
              'joins every reaction in the volume.', [11, 12, 13]),
}

CHAPTERS = {1: VOL1, 2: VOL2}


def slugify(text, n=4):
    text = re.sub(r'\$[^$]*\$|\\\([^)]*\\\)', ' ', text)
    text = re.sub(r'\\[a-zA-Z]+', ' ', text)
    words = re.findall(r'[A-Za-z0-9]+', text.lower())
    stop = {'the', 'a', 'an', 'of', 'and', 'in', 'to', 'for', 'its', 'their', 'is', 'are', 'on', 'by',
            'with', 'from', 'as', 'at', 'how', 'why', 'what', 'it', 'this', 'that', 'be', 'or', 'into'}
    words = [w for w in words if w not in stop]
    return '-'.join(words[:n]) or 'x'


def md_inline_to_tex(t):
    """Markdown emphasis and math delimiters in a heading -> LaTeX."""
    t = re.sub(r'\\\((.+?)\\\)', r'$\1$', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'\\emph{\1}', t)
    t = re.sub(r'~([^~ ]+)~', r'$_\\mathrm{\1}$', t)
    t = t.replace('&', '\\&').replace('%', '\\%')
    t = t.replace('—', '---').replace('–', '--')
    return t.strip()


def pdf_safe(t):
    """Wrap a title containing math in \\texorpdfstring."""
    if '$' not in t and '\\' not in t:
        return t
    plain = re.sub(r'\$([^$]*)\$', lambda m: re.sub(r'[\\{}_^]|mathrm|text', '', m.group(1)), t)
    plain = re.sub(r'\\(emph|textbf)\{([^}]*)\}', r'\2', plain)
    plain = re.sub(r'\\[a-zA-Z]+', '', plain).replace('{', '').replace('}', '')
    return f'\\texorpdfstring{{{t}}}{{{plain.strip()}}}'


def raw(s):
    return f'\n```{{=latex}}\n{s}\n```\n'


def rawin(s):
    return f'`{s}`{{=latex}}'


# ----------------------------------------------------------------- sources ---
def load_sources(src):
    org = src / 'Organic_Chemistry_source' / 'src'
    vol2 = {}
    for f in sorted(org.glob('[0-9][0-9]*.md')):
        n = int(f.name[:2])
        vol2[n] = vol2.get(n, '') + '\n' + f.read_text()
    phys = (src / 'Physical_Chemistry_source' / 'physchem.md').read_text()
    parts = re.split(r'(?m)^(?=# (?!How to Use))', phys)
    vol1 = {}
    n = 0
    for p in parts:
        if p.startswith('# '):
            n += 1
            vol1[n] = p
    # a closing fence with text on the same line (one in the Physical source)
    fix = lambda t: re.sub(r'(?m)^```[ \t]+(?=\S)', '```\n\n', t)
    return {1: {k: fix(v) for k, v in vol1.items()}, 2: {k: fix(v) for k, v in vol2.items()}}


# ------------------------------------------------------- label inventory ---
def inventory(texts):
    """Section, archetype and problem labels for every chapter, before conversion."""
    inv = {}
    for vol, chs in texts.items():
        for (n, slug, chlab, pre) in CHAPTERS[vol]:
            secs, arch = {}, {}
            used = set()
            for m in re.finditer(r'(?m)^### (\d+)\. (.+)$', chs[n]):
                s = f'sec:{pre}-{slugify(m.group(2), 3)}'
                if s in used:
                    s += f'-{m.group(1)}'
                used.add(s)
                secs[int(m.group(1))] = s
            for m in re.finditer(r'(?m)^### Archetype (\d+)\.(\d+)', chs[n]):
                arch[int(m.group(2))] = f'arch:{pre}-{m.group(2)}'
            inv[(vol, n)] = dict(secs=secs, arch=arch, chlab=chlab, pre=pre)
    return inv


# ------------------------------------------------------- cross-references ---
def make_xref(vol, ch, inv, report):
    other = 3 - vol

    def chlab(v, n):
        k = (v, n)
        if k not in inv:
            report.append(f'vol{vol} ch{ch}: unknown chapter {v}/{n}')
            return None
        return inv[k]['chlab']

    def seclab(v, n, s):
        lab = inv.get((v, n), {}).get('secs', {}).get(s)
        if not lab:
            report.append(f'vol{vol} ch{ch}: unknown section {v}/{n}/{s}')
        return lab

    def sub(text, raw_mode):
        R = (lambda s: s) if raw_mode else rawin
        # companion-volume references
        def comp(m):
            n = int(m.group(2))
            lab = chlab(other, n)
            return R(f'\\chref{{{lab}}}') if lab else m.group(0)
        text = re.sub(r'\*?(Physical Chemistry|Organic Chemistry)\*?,? Chapter (\d+)',
                      lambda m: comp(m) if ((m.group(1) == 'Physical Chemistry') == (vol == 2)) else m.group(0),
                      text)

        def chsec(m):
            n, s = int(m.group(1)), int(m.group(2))
            a, b = chlab(vol, n), seclab(vol, n, s)
            if not (a and b):
                return m.group(0)
            return R(f'\\chref{{{a}}}, Section~\\ref{{{b}}}')
        text = re.sub(r'Chapter (\d+), Sections? (\d+)', chsec, text)

        def chpair(m):
            a, b = chlab(vol, int(m.group(1))), chlab(vol, int(m.group(3)))
            if not (a and b):
                return m.group(0)
            if m.group(2) == ' and ':
                return R(f'\\chsref{{{a}}}{{{b}}}')
            return R(f'Chapters~\\ref{{{a}}}--\\ref{{{b}}}')
        text = re.sub(r'Chapters (\d+)( and |[–-])(\d+)', chpair, text)

        def chone(m):
            a = chlab(vol, int(m.group(1)))
            return R(f'\\chref{{{a}}}') if a else m.group(0)
        text = re.sub(r'(?<![\\{])Chapter (\d+)(?![\d.])', chone, text)

        def secpair(m):
            a, b = seclab(vol, ch, int(m.group(1))), seclab(vol, ch, int(m.group(3)))
            if not (a and b):
                return m.group(0)
            return R(f'Sections~\\ref{{{a}}}' + (' and~' if m.group(2) == ' and ' else '--') + f'\\ref{{{b}}}')
        text = re.sub(r'Sections (\d+)( and |[–-])(\d+)', secpair, text)

        def secone(m):
            a = seclab(vol, ch, int(m.group(1)))
            return R(f'Section~\\ref{{{a}}}') if a else m.group(0)
        text = re.sub(r'(?<![~\\])Section (\d+)(?![\d.])', secone, text)

        def arch(m):
            c, k = int(m.group(1)), int(m.group(2))
            lab = inv.get((vol, c), {}).get('arch', {}).get(k)
            if not lab:
                report.append(f'vol{vol} ch{ch}: unknown archetype {c}.{k}')
                return m.group(0)
            return R(f'Problem type~\\ref{{{lab}}}')
        text = re.sub(r'Archetypes? (\d+)\.(\d+)(?![\d.]*\d)', arch, text)

        def prob(m):
            c, k, j = m.group(1), m.group(2), m.group(3)
            pre = inv.get((vol, int(c)), {}).get('pre')
            if not pre:
                return m.group(0)
            return R(f'Problem~\\ref{{prob:{pre}-{k}-{j}}}')
        text = re.sub(r'Problem (\d+)\.(\d+)\.(\d+)', prob, text)
        if re.search(r'Figure \d+\.\d+', text):
            report.append(f'vol{vol} ch{ch}: hard-coded figure reference left: '
                          + re.search(r'.{30}Figure \d+\.\d+.{10}', text, re.S).group(0).replace('\n', ' ')
                          if re.search(r'.{30}Figure \d+\.\d+.{10}', text, re.S) else 'Figure ref')
        return text
    return sub


# ------------------------------------------------------------------ boxes ---
BOXMAP = [
    (r'\begin{keyidea}', r'\begin{ideabox}{}'), (r'\end{keyidea}', r'\end{ideabox}'),
    (r'\begin{curious}', r'\begin{beyondbox}{}'), (r'\end{curious}', r'\end{beyondbox}'),
    (r'\begin{worked}', r'\begin{exbox}{}'), (r'\end{worked}', r'\end{exbox}'),
    (r'\begin{infobox}', r'\begin{notepanel}'), (r'\end{infobox}', r'\end{notepanel}'),
    (r'\begin{principle}', r'\begin{keybox}{}'), (r'\end{principle}', r'\end{keybox}'),
    (r'\begin{keyeq}', r'\begin{keybox}{}'), (r'\end{keyeq}', r'\end{keybox}'),
    (r'\begin{reaction}', r'\begin{reactionbox}'), (r'\end{reaction}', r'\end{reactionbox}'),
    (r'\begin{mechanism}', r'\begin{mechbox}'), (r'\end{mechanism}', r'\end{mechbox}'),
]


def map_boxes(s):
    for a, b in BOXMAP:
        s = s.replace(a, b)
    return s


# ---------------------------------------------------------------- figures ---
def brace_arg(s, i):
    """s[i] == '{'; return (content, index after the closing brace)."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '{' and s[j - 1] != '\\':
            depth += 1
        elif s[j] == '}' and s[j - 1] != '\\':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    raise ValueError('unbalanced braces')


class Figures:
    def __init__(self, vol, pre):
        self.vol, self.pre = vol, pre
        self.used = set()
        self.count = 0
        self.files = {}

    def convert(self, block, xref):
        body = block
        m = re.search(r'\\begin\{figure\}(\[[^\]]*\])?', body)
        body = body[m.end():body.rindex('\\end{figure}')]
        body = re.sub(r'^\s*\\centering\s*', '', body)
        ci = body.rfind('\\caption{')
        caption = ''
        if ci >= 0:
            caption, end = brace_arg(body, ci + len('\\caption'))
            body = body[:ci] + body[end:]
        body = body.strip()
        caption = xref(caption.strip(), True)
        self.count += 1
        base = slugify(caption, 3).replace('-', '_')
        name = f'{self.pre}_{base}'
        if name in self.used:
            name += f'_{self.count}'
        self.used.add(name)
        label = 'fig:' + name.replace('_', '-')
        single_tikz = (body.startswith('\\begin{tikzpicture}') and body.endswith('\\end{tikzpicture}')
                       and body.count('\\begin{tikzpicture}') == 1
                       and 'chem' not in body and 'remember picture' not in body
                       and '#' not in body)
        macro = 'tikzfig' if single_tikz else 'figinput'
        header = (f'% {label}: converted from the source book; '
                  f'{"cached by \\tikzfig" if single_tikz else "drawn inline by \\figinput (chemfig or several pictures)"}\n')
        self.files[name] = header + body + '\n'
        return (f'\\begin{{figure}}[htbp]\n\\centering\n\\{macro}{{{name}}}\n'
                f'\\figcaption{{{label}}}{{{caption}}}\n\\end{{figure}}')


# ---------------------------------------------------------------- chapter ---
FENCE = re.compile(r'```\{=latex\}\n(.*?)\n```', re.S)


def protect_raw(text, xref, figs):
    """Convert raw LaTeX fences: boxes renamed, figures extracted, refs resolved."""
    def f(m):
        s = m.group(1)
        if s.strip() in ('\\setcounter{chapter}{0}',) or re.fullmatch(r'\s*\\setcounter\{chapter\}\{\d+\}\s*', s):
            return ''
        s = map_boxes(s)
        if '\\begin{figure}' in s:
            s = figs.convert(s, xref)
        else:
            s = xref(s, True)
        return '```{=latex}\n' + s + '\n```'
    return FENCE.sub(f, text)


def convert_chapter(vol, n, text, inv, report):
    num, slug, chlab, pre = next(c for c in CHAPTERS[vol] if c[0] == n)
    xref = make_xref(vol, n, inv, report)
    figs = Figures(vol, pre)
    text = protect_raw(text, xref, figs)

    lines = text.split('\n')
    main, problems, practice_q, practice_a, challenge = [], [], [], [], []
    mode = 'main'           # main | problems | pq | pa | ws | challenge
    group = None
    arch_open = False
    in_fence = False
    title = None
    cur = main
    secmap = inv[(vol, n)]['secs']

    def close_arch():
        nonlocal arch_open
        if arch_open:
            problems.append(raw('\\end{archetype}'))
            arch_open = False

    for line in lines:
        if line.startswith('```'):
            in_fence = not in_fence if line.strip() in ('```{=latex}', '```') else in_fence
        if in_fence or line.startswith('```'):
            target = problems if mode == 'problems' else (
                challenge if mode == 'challenge' else (
                    practice_a if mode in ('pa', 'ws') else (practice_q if mode == 'pq' else main)))
            target.append(line)
            continue
        h = re.match(r'^(#{1,4}) (.*)$', line)
        if h:
            level, t = len(h.group(1)), h.group(2).strip()
            if level == 1:
                title = md_inline_to_tex(re.sub(r'\{\..*\}', '', t))
                continue
            if level == 2:
                close_arch()
                if t.startswith('Worked Solutions'):
                    mode = 'ws'
                    continue
                mode = 'main'
                t2 = md_inline_to_tex(t)
                lab = f'sec:{pre}-part-{slugify(t, 3)}'
                main.append(raw(f'\\section{{{pdf_safe(t2)}}}\\label{{{lab}}}'))
                continue
            if level == 3:
                m = re.match(r'(\d+)\. (.*)', t)
                if m:
                    close_arch()
                    mode = 'main'
                    lab = secmap[int(m.group(1))]
                    main.append(raw(f'\\subsection{{{pdf_safe(md_inline_to_tex(m.group(2)))}}}\\label{{{lab}}}'))
                    continue
                if t.startswith('Problems:'):
                    close_arch()
                    mode = 'problems'
                    group = md_inline_to_tex(t[len('Problems:'):].strip())
                    problems.append(raw(f'\\subsection*{{{pdf_safe(group)}}}'))
                    continue
                m = re.match(r'Archetype (\d+)\.(\d+)\s*[—–-]+\s*(.*)', t)
                if m:
                    close_arch()
                    mode = 'problems'
                    at = pdf_safe(md_inline_to_tex(m.group(3)))
                    problems.append(raw(f'\\begin{{archetype}}{{{at}}}\\label{{arch:{pre}-{m.group(2)}}}'))
                    arch_open = True
                    continue
                if re.match(r'Practice questions', t, re.I):
                    close_arch()
                    mode = 'pq'
                    continue
                if re.match(r'Solutions to the practice questions', t, re.I):
                    close_arch()
                    mode = 'pa' if practice_q else 'ws'
                    continue
                if re.match(r'.*Challenge Problems', t):
                    close_arch()
                    mode = 'challenge'
                    continue
                report.append(f'vol{vol} ch{n}: unhandled ### heading: {t}')
                main.append(raw(f'\\subsection*{{{pdf_safe(md_inline_to_tex(t))}}}'))
                continue
            if level == 4:
                t2 = re.sub(r'^\d+\.\d+\s+', '', t)
                tgt = problems if mode == 'problems' else main
                tgt.append(raw(f'\\subsubsection{{{pdf_safe(md_inline_to_tex(t2))}}}'))
                continue
        if mode == 'problems':
            m = re.match(r'^\*\*(\d+)\.(\d+)\.(\d+) \(([^)]*)\)\.\*\*\s*(.*)$', line)
            if m:
                line = rawin(f'\\prob{{{m.group(4)}}}\\label{{prob:{pre}-{m.group(2)}-{m.group(3)}}}') + ' ' + m.group(5)
            line = re.sub(r'^\*\*Method\.\*\*\s*', lambda _m: rawin('\\method') + ' ', line)
            line = re.sub(r'^\*\*Tell\.\*\*\s*', lambda _m: rawin('\\tell') + ' ', line)
            line = re.sub(r'^\*\*Trap\.\*\*\s*', lambda _m: rawin('\\trap') + ' ', line)
            line = re.sub(r'\*Solution\.\*\s*', lambda _m: rawin('\\sol') + ' ', line)
            problems.append(xref(line, False))
        elif mode == 'pq':
            practice_q.append(xref(line, False))
        elif mode == 'pa':
            practice_a.append(xref(line, False))
        elif mode == 'ws':
            m = re.match(r'^\*\*(\d+)\.\s+(.*?)\*\*\s*(.*)$', line)
            if m:
                practice_q.append(f'{m.group(1)}. ' + xref(m.group(2), False))
                practice_q.append('')
                practice_a.append(f'{m.group(1)}. ' + xref(m.group(3), False))
                practice_a.append('')
            elif line.strip() == '---' or not line.strip():
                pass
            else:
                practice_a.append('    ' + xref(line, False))
        elif mode == 'challenge':
            if line.strip() != '---':
                challenge.append(xref(line, False))
        else:
            if line.strip() == '---':
                continue
            main.append(xref(line, False))
    close_arch()

    md = '\n'.join(main)
    md += raw('\\section{Summary}\\label{sec:%s-summary}\n%% TODO(upgrade): write the summary' % pre)
    if problems:
        md += raw('\\section{Problem Types}\\label{sec:%s-problem-types}' % pre) + '\n'.join(problems)
    if practice_q:
        md += raw('\\section{Practice Problems}\\label{sec:%s-practice}' % pre) + '\n'.join(practice_q)
        md += raw('\\subsection*{Answers}') + '\n'.join(practice_a)
    if challenge:
        md += raw('\\section{Challenge Problems}\\label{sec:%s-challenge}' % pre) + '\n'.join(challenge)

    tex = subprocess.run(
        ['pandoc', '-f', 'markdown+tex_math_single_backslash-auto_identifiers-implicit_figures',
         '-t', 'latex', '--wrap=auto', '--columns=108', '--lua-filter', str(LUA)],
        input=md, capture_output=True, text=True, check=True).stdout

    tex = unfloat_in_boxes(tex)
    head = ''
    if (vol, n) in PARTS:
        L, T, thesis, chs = PARTS[(vol, n)]
        lst = '\\\\[1.2mm]\n'.join(
            f'\\chref{{{c[2]}}} {chtitle[(vol, c[0])]}' for c in CHAPTERS[vol] if c[0] in chs)
        head = f'\\partdivider{{{L}}}{{{T}}}{{{thesis}}}{{{lst}}}\n\n'
    out = (f'% Volume {"I" if vol == 1 else "II"}, Chapter {n}: {title}\n'
           f'% Converted from the {"Physical" if vol == 1 else "Organic"} Chemistry source by tools/convert/md2tex.py\n'
           + head + f'\\ncertchapter{{{n}}}{{{title}}}\\chlabel{{{chlab}}}\n\n' + tex)
    return out, figs.files, title


chtitle = {}


BOXENVS = ('archetype', 'ideabox', 'keybox', 'exbox', 'beyondbox', 'reactionbox', 'mechbox',
           'misconception', 'connection', 'notepanel', 'defbox', 'remarkbox', 'tablebox')


def unfloat_in_boxes(tex):
    """A float cannot live in a box: figures inside boxes become figbox (inline)."""
    out, depth, pos = [], 0, 0
    rx = re.compile(r'\\(begin|end)\{(' + '|'.join(BOXENVS) + r'|figure)\}(\[[^\]]*\])?')
    for m in rx.finditer(tex):
        out.append(tex[pos:m.start()])
        kind, env = m.group(1), m.group(2)
        tok = m.group(0)
        if env == 'figure':
            if depth > 0:
                tok = '\\begin{figbox}' if kind == 'begin' else '\\end{figbox}'
        else:
            depth += 1 if kind == 'begin' else -1
        out.append(tok)
        pos = m.end()
    out.append(tex[pos:])
    return ''.join(out)


def main():
    src = Path(sys.argv[1])
    texts = load_sources(src)
    inv = inventory(texts)
    report = []
    for vol in (1, 2):
        for (n, slug, chlab, pre) in CHAPTERS[vol]:
            m = re.search(r'(?m)^# (.+)$', texts[vol][n])
            chtitle[(vol, n)] = md_inline_to_tex(m.group(1))
    only = set(sys.argv[2:])          # e.g. 1/5 to regenerate Volume I, Chapter 5 only
    for vol in (1, 2):
        for (n, slug, chlab, pre) in CHAPTERS[vol]:
            if only and f'{vol}/{n}' not in only:
                continue
            tex, files, title = convert_chapter(vol, n, texts[vol][n], inv, report)
            (ROOT / f'chapters/vol{vol}/ch{n:02d}-{slug}.tex').write_text(tex)
            for name, body in files.items():
                (ROOT / f'figures/vol{vol}/{name}.tex').write_text(body)
            print(f'vol{vol} ch{n:02d} {title}: {len(files)} figures')
    for r in report:
        print('NOTE', r)


if __name__ == '__main__':
    main()
