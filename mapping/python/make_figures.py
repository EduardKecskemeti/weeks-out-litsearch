"""Step 9: draw the figures of the paper as pgfplots/TikZ code from the tables in results/mapping.

Input : results/mapping/*.csv (written by mapping/R/run_all.R)
Output: mapping/figures/<name>.tex     TikZ body of each figure (\\input by the paper)
        mapping/figures/<name>-sa.tex  standalone wrapper, compiled by build_figures.sh

Sizes are given relative to the IEEE conference template (\\columnwidth = 252 pt,
\\textwidth = 516 pt). Colours are the Okabe-Ito colour-blind-safe palette (cb* below).
Label positions that had to be placed by hand to avoid overlaps are listed in the
dictionaries near each figure.

Usage: python mapping/python/make_figures.py
"""
import math
import os
import re

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(ROOT, 'results', 'mapping')
FIG = os.path.join(ROOT, 'mapping', 'figures')
os.makedirs(FIG, exist_ok=True)

COL = {1: 'cbBlue', 2: 'cbOrange', 3: 'cbGreen', 4: 'cbVerm', 5: 'cbPurple', 6: 'cbSky',
       7: 'cbYellow', 8: 'cbGrey', 9: 'cbBrown'}
PREAMBLE = r"""\documentclass[border=2pt]{standalone}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}\usepackage{mathptmx}
\usepackage{tikz,pgfplots}\pgfplotsset{compat=1.17}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,backgrounds,calc}
\definecolor{cbBlue}{HTML}{0072B2}\definecolor{cbOrange}{HTML}{E69F00}\definecolor{cbGreen}{HTML}{009E73}
\definecolor{cbVerm}{HTML}{D55E00}\definecolor{cbPurple}{HTML}{CC79A7}\definecolor{cbSky}{HTML}{56B4E9}
\definecolor{cbYellow}{HTML}{F0E442}\definecolor{cbGrey}{HTML}{7F7F7F}\definecolor{cbBrown}{HTML}{8C564B}
\begin{document}\setlength{\columnwidth}{252pt}\setlength{\textwidth}{516pt}
\input{%s}
\end{document}
"""


def rd(name):
    return pd.read_csv(os.path.join(D, name + '.csv'))


def tex(s):
    return s.replace('&', '\\&').replace('%', '\\%').replace('_', '\\_')


def write(name, body):
    open(os.path.join(FIG, name + '.tex'), 'w', encoding='utf-8').write(body)
    open(os.path.join(FIG, name + '-sa.tex'), 'w', encoding='utf-8').write(PREAMBLE % name)
    print(f'{name}.tex  {len(body):>6} bytes')


# ---------------------------------------------------------------- overview
def annual():
    a = rd('avgcit')
    c1 = ' '.join(f'({int(r.PY)},{int(r.n)})' for r in a.itertuples())
    c2 = ' '.join(f'({int(r.PY)},{r.TC:.1f})' for r in a.itertuples())
    write('annual', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.72\columnwidth,height=3.4cm,ybar,bar width=7pt,ymin=0,ymax=35,xtick={2016,...,2025},xticklabel style={rotate=45,anchor=east,font=\scriptsize},
 x tick label style={/pgf/number format/1000 sep=},ylabel={Papers},axis y line*=left,axis x line*=bottom,xmin=2015.4,xmax=2025.6,
 nodes near coords,nodes near coords style={font=\tiny},every axis plot/.append style={fill=cbBlue!70,draw=cbBlue}]
\addplot coordinates {""" + c1 + r"""};
\end{axis}
\begin{axis}[scale only axis,width=0.72\columnwidth,height=3.4cm,ymin=0,ymax=130,axis y line*=right,axis x line=none,ylabel={Mean citations per paper},ylabel style={text=cbVerm},
 xmin=2015.4,xmax=2025.6,yticklabel style={text=cbVerm}]
\addplot[cbVerm,thick,mark=*,mark size=1.6pt] coordinates {""" + c2 + r"""};
\end{axis}
\end{tikzpicture}""")


def bradford():
    b = rd('bradford')
    z1 = (b.Zone == 'Zone 1').sum(); z2 = z1 + (b.Zone == 'Zone 2').sum(); n = len(b)
    pts = ' '.join(f'({int(r.Rank)},{int(r.Freq)})' for r in b.itertuples())
    write('bradford', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.8\columnwidth,height=3.6cm,xmode=log,log basis x=10,xmin=0.8,xmax=""" + str(n + 20) + r""",ymin=0,ymax=13,
 xlabel={Source rank (log scale)},ylabel={Papers in source},axis y line*=left,axis x line*=bottom,
 xtick={1,10,100},xticklabels={1,10,100},axis on top]
\fill[cbBlue!12] (axis cs:0.8,0) rectangle (axis cs:""" + f'{z1 + 0.5}' + r""",13);
\fill[cbOrange!10] (axis cs:""" + f'{z1 + 0.5}' + r""",0) rectangle (axis cs:""" + f'{z2 + 0.5}' + r""",13);
\node[font=\scriptsize,anchor=north] at (axis cs:3.2,12.9) {Zone 1 (""" + str(z1) + r""")};
\node[font=\scriptsize,anchor=north] at (axis cs:""" + f'{math.sqrt((z1 + .5) * (z2 + .5)):.1f}' + r""",12.9) {Zone 2 (""" + str(z2 - z1) + r""")};
\node[font=\scriptsize,anchor=north] at (axis cs:""" + f'{math.sqrt((z2 + .5) * n):.1f}' + r""",12.9) {Zone 3 (""" + str(n - z2) + r""")};
\addplot[only marks,mark=*,mark size=1.2pt,cbBlue] coordinates {""" + pts + r"""};
\end{axis}
\end{tikzpicture}""")


def lotka():
    lt = rd('lotka'); lt.columns = ['x', 'n', 'p']
    fit = rd('lotka_fit').iloc[0]
    beta, C = float(fit.beta), float(fit.C)
    obs = ' '.join(f'({int(r.x)},{r.p:.5f})' for r in lt.itertuples())
    th = ' '.join(f'({x},{C / x ** beta:.5f})' for x in range(1, 14))
    th2 = ' '.join(f'({x},{6 / math.pi ** 2 / x ** 2:.5f})' for x in range(1, 14))
    write('lotka', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.8\columnwidth,height=3.4cm,xmode=log,ymode=log,xmin=0.85,xmax=15,ymin=0.0005,ymax=1.5,xtick={1,2,5,10},xticklabels={1,2,5,10},
 xlabel={Papers per author},ylabel={Share of authors},legend style={font=\scriptsize,draw=none,fill=none,at={(0.98,0.98)},anchor=north east},legend cell align=left]
\addplot[only marks,mark=*,mark size=1.6pt,cbBlue] coordinates {""" + obs + r"""};
\addlegendentry{Observed (""" + str(int(lt.n.sum())) + r""" authors)}
\addplot[cbVerm,thick] coordinates {""" + th + r"""};
\addlegendentry{Fitted, $\beta=""" + f'{beta:.2f}' + r"""$}
\addplot[cbGrey,dashed] coordinates {""" + th2 + r"""};
\addlegendentry{Lotka's law, $\beta=2$}
\end{axis}
\end{tikzpicture}""")


def rpys():
    r = rd('rpys'); r = r[(r.Year >= 1980) & (r.Year <= 2024)]
    bars = ' '.join(f'({int(x.Year)},{int(x.Citations)})' for x in r.itertuples())
    dev = ' '.join(f'({int(x.Year)},{int(x.diffMedian5)})' for x in r.itertuples())
    # names of the most cited references of the peak years (see results/mapping/rpys_top_references.csv)
    write('rpys', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.9\textwidth,height=4.2cm,ybar,bar width=3.2pt,xmin=1979,xmax=2025,ymin=-80,ymax=640,
 xlabel={Publication year of the cited reference},ylabel={Cited references},x tick label style={/pgf/number format/1000 sep=},
 xtick={1980,1985,...,2020},legend style={font=\scriptsize,draw=none,at={(0.02,0.97)},anchor=north west},legend cell align=left,
 axis x line*=bottom,axis y line*=left]
\addplot[fill=cbGrey!45,draw=none] coordinates {""" + bars + r"""};
\addlegendentry{References per year}
\addplot[sharp plot,cbVerm,thick,mark=*,mark size=0.9pt,restrict y to domain=-80:640] coordinates {""" + dev + r"""};
\addlegendentry{Deviation from 5-year median}
\draw[cbGrey,thin] (axis cs:1979,0) -- (axis cs:2025,0);
\node[font=\tiny,anchor=south,align=center] at (axis cs:1986,40) {1986\\Bland \& Altman};
\node[font=\tiny,anchor=south,align=center] at (axis cs:1996,70) {1996};
\node[font=\tiny,anchor=south,align=center] at (axis cs:2001,120) {2001\\Breiman};
\node[font=\tiny,anchor=south,align=center] at (axis cs:2010,215) {2010\\Maestu};
\node[font=\tiny,anchor=east,align=right] at (axis cs:2014.2,540) {2017--2018\\Mitchell, Fagerberg,\\Chappell, Pardue};
\end{axis}
\end{tikzpicture}""")


def trend():
    t = rd('trend'); t = t[t.freq >= 5].sort_values(['year_med', 'freq']).reset_index(drop=True)
    short = {'DUAL-ENERGY X-RAY ABSORPTIOMETRY': 'DXA', 'CONVOLUTIONAL NEURAL NETWORK': 'CNN'}
    lines = []
    for i, r in t.iterrows():
        y = i + 1
        lines.append(f'\\draw[cbBlue!60,line width=1.6pt] (axis cs:{r.year_q1},{y}) -- (axis cs:{r.year_q3},{y});')
        lines.append(f'\\node[circle,fill=cbBlue,inner sep=0pt,minimum size={2 + 0.25 * r.freq:.1f}pt] at (axis cs:{r.year_med},{y}) {{}};')
    labels = ','.join('{' + tex(short.get(s, s.lower())) + ' (' + str(f) + ')}' for s, f in zip(t['item'], t['freq']))
    write('trend', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.5\columnwidth,height=""" + f'{0.36 * len(t) + 1.2 - 1.4:.1f}' + r"""cm,xmin=2016.5,xmax=2025.5,ymin=0.3,ymax=""" + f'{len(t) + 0.7}' + r""",
 ytick={1,...,""" + str(len(t)) + r"""},yticklabels={""" + labels + r"""},yticklabel style={font=\scriptsize},
 xtick={2017,2019,...,2025},x tick label style={/pgf/number format/1000 sep=,font=\scriptsize},xlabel={Year (dot: median; bar: first to third quartile)},
 xmajorgrids,grid style={cbGrey!25},axis x line*=bottom,axis y line*=left]
""" + '\n'.join(lines) + r"""
\end{axis}
\end{tikzpicture}""")


def countries():
    c = rd('countries_scp_mcp'); c.columns = [x.strip() for x in c.columns]
    c = c.head(10).iloc[::-1]
    names = ','.join('{' + x.strip().title().replace('Usa', 'USA') + '}' for x in c.Country)
    scp = ' '.join(f'({int(v)},{i + 1})' for i, v in enumerate(c.SCP))
    mcp = ' '.join(f'({int(v)},{i + 1})' for i, v in enumerate(c.MCP))
    write('countries', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.68\columnwidth,height=4.2cm,xbar stacked,bar width=6pt,xmin=0,xmax=52,ytick={1,...,10},yticklabels={""" + names + r"""},
 yticklabel style={font=\scriptsize},xlabel={Papers (country of the corresponding author)},legend style={font=\scriptsize,draw=none,at={(0.97,0.05)},anchor=south east},legend cell align=left,
 axis x line*=bottom,axis y line*=left,enlarge y limits=0.07]
\addplot[fill=cbBlue!70,draw=none] coordinates {""" + scp + r"""};
\addlegendentry{Single-country (SCP)}
\addplot[fill=cbOrange!80,draw=none] coordinates {""" + mcp + r"""};
\addlegendentry{Multiple-country (MCP)}
\end{axis}
\end{tikzpicture}""")


# ---------------------------------------------------------------- conceptual structure
TM_WORDS = {'siamese network': 'siamese network\\\\multimodal learning', 'peak week': 'peak week\\\\protein, bikini',
            'body composition': 'body composition\\\\anthropometry\\\\computer vision',
            'deep learning': 'deep learning\\\\CNN\\\\machine learning', 'silhouette': 'silhouette\\\\human shape est.',
            'fat-free mass': 'fat-free mass\\\\fat mass, BIA', 'resistance training': 'resistance training\\\\fat loss',
            'bodybuilding': 'bodybuilding\\\\contest prep.\\\\diet, physique', '3d reconstruction': '3D reconstruction',
            'learning to rank': 'learning to rank\\\\computer-aided diag.', '2d image': '2D image',
            '3d from single images': '3D from\\\\single images'}
TM_COLOUR = {'bodybuilding': 'cbGreen', 'peak week': 'cbGreen', 'resistance training': 'cbGreen',
             'body composition': 'cbOrange', 'fat-free mass': 'cbOrange', '2d image': 'cbOrange'}
# (anchor, x, y, align) for labels moved off their bubble
TM_LABEL = {'deep learning': ('east', 9.3, 3.7, 'right'), 'body composition': ('north', 11.0, 2.05, 'center'),
            '2d image': ('center', 2, 8.35, 'center'), 'siamese network': ('center', 2, 6.7, 'center'),
            'fat-free mass': ('south', 8, 5.45, 'center')}


def thematic_map():
    tm = rd('thematic_map')
    cx, cy = tm.rcentrality.mean(), tm.rdensity.mean()
    nodes = []
    for r in tm.itertuples():
        c = TM_COLOUR.get(r.name, 'cbBlue'); s = 4 + 2.2 * math.sqrt(r.freq)
        nodes.append(f'\\node[circle,fill={c}!35,draw={c},minimum size={s:.1f}pt,inner sep=0pt] at (axis cs:{r.rcentrality:g},{r.rdensity:g}) {{}};')
    for r in tm.itertuples():
        an, x, y, al = TM_LABEL.get(r.name, ('center', r.rcentrality, r.rdensity, 'center'))
        nodes.append(f'\\node[font=\\tiny,align={al},anchor={an},inner sep=1pt] at (axis cs:{x:g},{y:g}) {{{TM_WORDS.get(r.name, tex(r.name))}}};')
    write('thematic_map', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.86\columnwidth,height=6.8cm,xmin=0.5,xmax=13,ymin=0,ymax=13.2,xlabel={Relevance degree (centrality rank)},ylabel={Development degree (density rank)},
 xtick=\empty,ytick=\empty,clip=false]
\draw[dashed,cbGrey] (axis cs:""" + f'{cx:.2f}' + r""",0) -- (axis cs:""" + f'{cx:.2f}' + r""",13.2);
\draw[dashed,cbGrey] (axis cs:0.5,""" + f'{cy:.2f}' + r""") -- (axis cs:13,""" + f'{cy:.2f}' + r""");
\node[font=\scriptsize\itshape,text=cbGrey,anchor=north west] at (axis cs:0.6,13.1) {Niche themes};
\node[font=\scriptsize\itshape,text=cbGrey,anchor=north east] at (axis cs:12.9,13.1) {Motor themes};
\node[font=\scriptsize\itshape,text=cbGrey,anchor=south west] at (axis cs:0.6,0.1) {Emerging or declining};
\node[font=\scriptsize\itshape,text=cbGrey,anchor=south east] at (axis cs:12.9,0.1) {Basic themes};
""" + '\n'.join(nodes) + r"""
\end{axis}
\end{tikzpicture}""")


def thematic_evolution():
    tn, te, tf = rd('te_nodes'), rd('te_edges'), rd('te_freq')
    per = {1: '2016--2020 (58)', 2: '2021--2022 (40)', 3: '2023--2025 (84)'}
    colr = {'body composition': 'cbOrange', 'bodybuilding': 'cbGreen', 'deep learning': 'cbBlue', 'neural networks': 'cbSky',
            'dual-energy x-ray absorptiometry': 'cbOrange', 'learning to rank': 'cbBlue'}
    order = {1: ['bodybuilding', 'body composition', 'deep learning', 'neural networks'],
             2: ['bodybuilding', 'body composition', 'deep learning'],
             3: ['bodybuilding', 'dual-energy x-ray absorptiometry', 'body composition', 'deep learning', 'learning to rank']}
    X = {1: 0, 2: 5.2, 3: 10.4}; pos = {}; boxes = []
    freq = lambda s, n: int(tf[(tf.period == s) & (tf.name == n)].freq.iloc[0])
    for s in (1, 2, 3):
        y = 0
        for n in order[s]:
            f = freq(s, n); h = max(0.35, f * 0.055)
            nid = int(tn[(tn.slice == s) & (tn.name == n)].id.iloc[0]); pos[nid] = (X[s], -y - h / 2)
            c = colr.get(n, 'cbGrey')
            boxes.append(f'\\fill[{c}!75] ({X[s]},{-y:.2f}) rectangle ({X[s] + 0.35},{-y - h:.2f});')
            nm = {'dual-energy x-ray absorptiometry': 'DXA'}.get(n, n)
            boxes.append(f'\\node[font=\\scriptsize,anchor=west,align=left,fill=white,fill opacity=0.85,text opacity=1,inner sep=1pt] at ({X[s] + 0.4},{-y - h / 2:.2f}) {{{nm} ({f})}};')
            y += h + 0.35
        boxes.append(f'\\node[font=\\scriptsize\\bfseries,anchor=south west] at ({X[s]},0.15) {{{per[s]}}};')
    edges = []
    for e in te.itertuples():
        (x0, y0), (x1, y1) = pos[e[1]], pos[e[2]]
        src = tn[tn.id == e[1]].name.iloc[0]; c = colr.get(src, 'cbGrey')
        edges.append(f'\\draw[{c}!55,line width={max(0.6, 7 * e.Inclusion):.1f}pt,opacity=0.75] ({x0 + 0.35},{y0:.2f}) .. controls '
                     f'({(x0 + x1) / 2 + 0.6:.2f},{y0:.2f}) and ({(x0 + x1) / 2 - 0.6:.2f},{y1:.2f}) .. ({x1},{y1:.2f});')
    write('te', '\\begin{tikzpicture}[x=0.82cm,y=0.82cm]\n' + '\n'.join(edges) + '\n' + '\n'.join(boxes) + '\n\\end{tikzpicture}')


def mca():
    m = rd('mca_terms')
    P = {r.term: (r.Dim1, r.Dim2, r.clust) for r in m.itertuples()}
    cm = {1: 'cbOrange', 2: 'cbBlue', 3: 'cbGreen'}
    L = []

    def lab(t, anchor, dx=0, dy=0):
        x, y, _ = P[t]
        L.append(f'\\node[font=\\scriptsize,anchor={anchor},inner sep=1.5pt] at (axis cs:{x + dx:.3f},{y + dy:.3f}) {{{t}}};')

    def lead(t, lx, ly, anchor, txt=None):
        x, y, _ = P[t]
        L.append(f'\\draw[cbGrey!70,very thin] (axis cs:{x:.3f},{y:.3f}) -- (axis cs:{lx:.3f},{ly:.3f}) '
                 f'node[font=\\scriptsize,anchor={anchor},inner sep=1pt,text=black] {{{txt or t}}};')
    # physique-sport group: labels next to the points
    lab('diet', 'east'); lab('nutrition', 'east'); lab('contest preparation', 'south', dy=0.05); lab('physique', 'west', dy=-0.03)
    lab('resistance training', 'north east', dy=-0.02); lab('fat loss', 'north west', dy=-0.02); lab('bodybuilding', 'west')
    lab('muscle hypertrophy', 'north'); lab('peak week', 'west')
    # image-learning group: one column of labels on the right, with leader lines
    c2 = sorted([t for t, v in P.items() if v[2] == 2], key=lambda t: -P[t][1])
    for t, yy in zip(c2, np.linspace(1.62, -0.15, len(c2))):
        lead(t, 0.98, yy, 'west', {'convolutional neural network': 'CNN'}.get(t, t))
    # dense body-composition points: column of labels on the left
    c1 = ['fat-free mass', 'fat mass', 'body fat', 'dual-energy x-ray absorptiometry', 'body composition']
    for t, yy in zip(sorted(c1, key=lambda t: -P[t][1]), np.linspace(-0.42, -1.32, 5)):
        lead(t, -0.42, yy, 'east', {'dual-energy x-ray absorptiometry': 'DXA'}.get(t, t))
    lab('obesity', 'east')
    for t in ['smartphone', 'digital anthropometry', 'mobile health']:
        lab(t, 'west')
    pts = [f'\\fill[{cm[r.clust]}] (axis cs:{r.Dim1:.3f},{r.Dim2:.3f}) circle[radius=1.5pt];' for r in m.itertuples()]
    e = rd('mca_eig')
    write('mca', r"""\begin{tikzpicture}
\begin{axis}[scale only axis,width=0.9\textwidth,height=7cm,xmin=-3.1,xmax=2.5,ymin=-2.75,ymax=1.85,xlabel={Dimension 1 (""" + f'{e.perc[0]:.1f}' + r"""\% of inertia)},ylabel={Dimension 2 (""" + f'{e.perc[1]:.1f}' + r"""\%)},
 xticklabel style={font=\scriptsize},yticklabel style={font=\scriptsize}]
\draw[cbGrey!50,dashed] (axis cs:-3.1,0) -- (axis cs:2.5,0); \draw[cbGrey!50,dashed] (axis cs:0,-2.75) -- (axis cs:0,1.85);
""" + '\n'.join(pts) + '\n' + '\n'.join(L) + r"""
\node[font=\scriptsize\bfseries,text=cbGreen,anchor=north west] at (axis cs:-3.05,-1.45) {Physique-sport preparation};
\node[font=\scriptsize\bfseries,text=cbBlue,anchor=north west] at (axis cs:0.98,-0.32) {Image-based learning};
\node[font=\scriptsize\bfseries,text=cbOrange,anchor=north east] at (axis cs:-0.42,-1.5) {Body-composition measurement};
\end{axis}
\end{tikzpicture}""")


# ---------------------------------------------------------------- networks
UP, DN, LE, RI = ('south', 0, 0.12), ('north', 0, -0.12), ('east', -0.12, 0), ('west', 0.12, 0)


def network(name, labf, W, H, edge_alpha, sizefac, show, xscale=1.0):
    nd, ed = rd(name + '_nodes'), rd(name + '_edges')
    x = (nd.x - nd.x.min()) / (nd.x.max() - nd.x.min()); y = (nd.y - nd.y.min()) / (nd.y.max() - nd.y.min())
    nd['X'] = (0.3 + x * (W - 0.6)).round(2) * xscale; nd['Y'] = (0.3 + y * (H - 0.6)).round(2)
    idx = {n: i for i, n in enumerate(nd.name)}; mx = ed.num.max(); s = []
    for _, e in ed.iterrows():
        a, b = idx[e['from']], idx[e['to']]
        col = COL[nd.cluster[a]] if nd.cluster[a] == nd.cluster[b] else 'cbGrey'
        s.append(f"\\draw[{col},opacity={edge_alpha},line width={0.2 + 1.4 * e['num'] / mx:.2f}pt] ({nd.X[a]:.2f},{nd.Y[a]:.2f}) -- ({nd.X[b]:.2f},{nd.Y[b]:.2f});")
    for r in nd.itertuples():
        s.append(f'\\node[circle,fill={COL[r.cluster]},draw=white,line width=0.3pt,minimum size={2.5 + sizefac * r.size:.1f}pt,inner sep=0pt] at ({r.X:.2f},{r.Y:.2f}) {{}};')
    found = set()
    for r in nd.itertuples():
        lab = labf(r.name)
        if lab in show:
            found.add(lab); an, dx, dy = show[lab]
            s.append(f'\\node[font=\\scriptsize,inner sep=0.8pt,fill=white,fill opacity=0.8,text opacity=1,anchor={an}] at ({r.X + dx:.2f},{r.Y + dy:.2f}) {{{lab}}};')
    missing = set(show) - found
    if missing:
        print(f'  {name}: labels not found (layout changed?): {sorted(missing)}')
    write(name, '\\begin{tikzpicture}\n' + '\n'.join(s) + '\n\\end{tikzpicture}')


def ref_label(n):  # "mitchell l. 2018-1" -> "Mitchell 2018"
    yr = re.search(r'\d{4}', n)
    return n.split(' ')[0].title() + (' ' + yr.group(0) if yr else '')


def author_label(n):  # "de souza jwm" -> "De Souza JWM"
    p = n.split(' ')
    return ' '.join(x.title() for x in p[:-1]) + ' ' + p[-1].upper()


def doc_label(n):  # "varol g, 2018, lect notes comput sci. 2018" -> "Varol 2018"
    p = n.split(',')
    return p[0].split(' ')[0].title() + ' ' + p[1].strip()


def cocit():
    network('cocit', ref_label, 8.4, 6.6, 0.15, 2.2,
            {'Mitchell 2018': LE, 'Helms 2014': UP, 'Fagerberg 2018': DN, 'Hackett 2013': RI, 'Halliday 2016': UP,
             'Spendlove 2015': LE, 'Lambert 2004': DN, 'Kistler 2014': LE, 'Chappell 2018': UP, 'Maestu 2010': LE,
             'Pardue 2017': UP, 'Mitchell 2017': UP})


def collab():
    nd = rd('collab_nodes')
    top = nd.sort_values('deg', ascending=False).groupby('cluster').head(2)
    show = {author_label(n): UP for n in top.name}
    show['Zhang J'] = DN
    network('collab', author_label, 8.4, 6.4, 0.35, 2.2, show)


def coupling():
    network('coupling', doc_label, 17.4, 8.0, 0.22, 3.2,
            {'Varol 2018': UP, 'Mocini 2023': RI, 'Porterfield 2024': RI, 'Mohammedkhan 2025': RI, 'Chen 2018': RI,
             'Dibra 2016': UP, 'Diaz 2019': LE, 'Zhu 2022': LE, 'Majmudar 2022': UP, 'Klarqvist 2022': DN,
             'Graybeal 2022': UP, 'Thomas 2025': RI, 'Nescolarde 2023': UP, 'Graybeal 2025': UP,
             'Shin 2022': UP, 'Lee 2023': RI, 'Wang 2023': DN, 'Lee 2021': UP, 'Schoenfeld 2020': UP,
             'Chappell 2018': LE, 'Escalante 2021': RI, 'Roberts 2020': RI, 'Tinsley 2019': DN, 'Halliday 2016': LE,
             'Ruiz-Castellano 2021': DN, 'Barakat 2022': LE, 'Michailidis 2025': RI, 'Jiang 2019': DN, 'Toofanee 2023': DN},
            xscale=0.95)


def historiograph():
    hn, he = rd('hist_nodes'), rd('hist_edges')
    hc = {1: 'cbBlue', 2: 'cbOrange', 3: 'cbGreen', 4: 'cbPurple'}
    hn['X'] = (hn.x - 2016) * 2.15; hn['Y'] = hn.y * 1.25
    pos = {n: (X, Y) for n, X, Y in zip(hn.name, hn.X, hn.Y)}
    s = [f'\\draw[cbGrey!30] ({(yr - 2016) * 2.15:.2f},0.3) -- ({(yr - 2016) * 2.15:.2f},9.8);' for yr in range(2016, 2024)]
    for _, e in he.iterrows():
        (x0, y0), (x1, y1) = pos[e.citing], pos[e.cited]
        s.append(f'\\draw[-{{Stealth[length=2.5pt]}},cbGrey!80,thin] ({x0:.2f},{y0:.2f}) -- ({x1:.2f},{y1:.2f});')
    for r in hn.itertuples():
        lab = r.name.split(',')[0].split(' ')[0].title() + ' ' + r.name.split(',')[1].strip()
        s.append(f'\\node[circle,fill={hc[r.cluster]},inner sep=0pt,minimum size={2.5 + 0.35 * r.LCS:.1f}pt] at ({r.X:.2f},{r.Y:.2f}) {{}};')
        s.append(f'\\node[font=\\tiny,anchor=west,inner sep=1.5pt,fill=white,fill opacity=0.8,text opacity=1] at ({r.X + 0.18 + 0.012 * r.LCS:.2f},{r.Y:.2f}) {{{lab}}};')
    # lane titles: placed above the highest paper of each lineage
    lanes = {4: ('Ordinal and ranking methods', 'cbPurple'), 3: ('Physique-sport preparation', 'cbGreen'),
             2: ('Digital body-composition measurement', 'cbOrange'), 1: ('Image-based 3D body shape', 'cbBlue')}
    for k, (t, c) in lanes.items():
        ytop = hn[hn.cluster == k].Y.max()
        s.append(f'\\node[font=\\scriptsize\\bfseries,text={c},anchor=west] at (-0.3,{ytop + 0.35:.2f}) {{{t}}};')
    for yr in range(2016, 2024):
        s.append(f'\\node[font=\\scriptsize,anchor=north] at ({(yr - 2016) * 2.15:.2f},0.25) {{{yr}}};')
    write('hist', '\\begin{tikzpicture}[x=0.93cm]\n' + '\n'.join(s) + '\n\\end{tikzpicture}')


if __name__ == '__main__':
    for f in (annual, bradford, lotka, rpys, trend, countries, thematic_map, thematic_evolution, mca,
              cocit, collab, coupling, historiograph):
        f()
