#!/usr/bin/env python3
"""Generate editable SVG logos using only the Python standard library."""
from pathlib import Path
from math import sin, cos, radians
from html import escape

ROOT = Path(__file__).resolve().parent
THEMES = {
    'light': ('#282C30', '#858D94', '#F57816', '#FFFFFF'),
    'dark': ('#F1F3F5', '#AAB4BE', '#FF891C', '#101318'),
    'blueprint': ('#EDF5FF', '#86B9E5', '#FF891C', '#071B40'),
}
NAMES = {'Daedalus':'platform / builder', 'Ariadne':'tracing & provenance', 'Metis':'knowledge & counsel', 'Mneme':'data & records', 'Lynceus':'extraction & resolution', 'Perdix':'generation', 'Talos':'agents & automation', 'Theseus':'execution & runs', 'Polyidus':'results & previews', 'Rhadamanthys':'review & sign-off'}

def path(d, c='ink', w=2.6, fill='none', extra=''):
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" {extra}/>'
def circle(x,y,r,c='ink',w=2.6,fill='none'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{fill}"/>'
def point(r,a,x=60,y=60):
    return (x+r*cos(radians(a)),y+r*sin(radians(a)))
def xy(p): return f'{p[0]:.3f} {p[1]:.3f}'
def arc(r,a,b,c='ink',w=2.6,x=60,y=60):
    return path(f'M {xy(point(r,a,x,y))} A {r} {r} 0 {int(abs(b-a)>180)} {int(b>a)} {xy(point(r,b,x,y))}',c,w)
def dot(x,y,r=3.5): return circle(x,y,r,'none',0,'accent')
def ticks(r=46):
    return ''.join(path(f'M {xy(point(r-5,a))} L {xy(point(r+5,a))}',w=2.2) for a in (0,90,180,270))
def arrow(x,y): return path(f'M {x-6} {y-6} L {x} {y} L {x-6} {y+6}','accent',2.8)

def rect(x,y,w,h,r,c='ink',sw=2.8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" stroke="{c}" stroke-width="{sw}" fill="none"/>'

def mark(name):
    if name=='Daedalus':
        return circle(60,60,46)+ticks()+arc(32,-48,292,'muted',2.3)+arc(24,20,72,'accent',6)+path('M 26 92 C 39 65 78 66 89 24','accent',2.8)+''.join(dot(x,y,4) for x,y in [(44,73),(59,65),(75,51)])
    if name=='Ariadne':
        # The thread leaves the centre through the inner ring's gap (top), runs between the rings
        # to the middle ring's gap (lower left), and around to the outer ring's gap (right).
        p1,p2,p3=point(25,150),point(38,150),point(38,0)
        return arc(44,12,348)+arc(31,170,490)+arc(18,290,610)+circle(60,60,5)+path(f'M 60 49 L 60 35 A 25 25 0 0 0 {xy(p1)} L {xy(p2)} A 38 38 0 0 0 {xy(p3)} L 115 60','accent',2.8)+arrow(115,60)
    if name=='Metis':
        pts=[(34,70),(48,35),(70,58),(87,38),(86,80),(52,89)]
        edges=[(0,1),(1,2),(2,4),(4,5),(5,0)]
        return circle(60,60,46)+''.join(path(f'M {xy(pts[a])} L {xy(pts[b])}','muted',2) for a,b in edges)+path('M 34 70 L 70 58 L 87 38','accent',2.8)+''.join(circle(x,y,4.8,'accent' if i in (0,2,3) else 'ink',2.3,'paper') for i,(x,y) in enumerate(pts))
    if name=='Mneme':
        # Stacked record cards (schema records) in a ring; the orange check is recorded acceptance.
        return circle(60,60,46,'ink',3.0)+ticks()+path('M 47 30 H 87 Q 90 30 90 33 V 69','muted',2.6)+path('M 39 38 H 79 Q 82 38 82 41 V 77','ink',2.8)+rect(30,46,44,39,3)+path('M 39 55 H 64 M 39 62 H 51','muted',2.4)+path('M 42 70 L 49 77 L 65 65','accent',3.6)
    if name=='Lynceus':
        return path('M 12 15 V 101 H 112 M 8 22 L 12 15 L 16 22 M 105 97 L 112 101 L 105 105',w=2.2)+circle(62,48,29,'muted',2)+path('M 62 13 V 25 M 62 71 V 83 M 27 48 H 39 M 85 48 H 97','muted',1.8)+path('M 21 94 C 42 94 45 66 53 48 C 59 28 65 28 71 48 C 80 68 82 94 104 94',w=2.5)+''.join(dot(x,y,3.5) for x,y in [(48,62),(54,45),(62,34),(70,45),(76,62)])
    if name=='Perdix':
        return arc(46,180,360,'muted',1.6,60,100).replace('/>',' stroke-dasharray="4 4"/>')+path('M 8 100 H 112 M 60 31 V 104','muted',1.3)+path('M 21 100 Q 60 61 99 100','accent',2.8)+path('M 55 23 L 55 8 H 65 V 23 M 54 33 L 20 104 L 62 36 M 66 33 L 100 104 L 58 36',w=2.5)+circle(60,27,10,'ink',2.6,'paper')+circle(60,27,3.5)
    if name=='Talos':
        h=lambda r:'M '+' L '.join(xy(point(r,a)) for a in [-90,-30,30,90,150,210])+' Z'
        return circle(60,60,46)+arc(33,28,350,'muted',2.3)+path(h(19))+path(h(10),'accent',1,'accent')+''.join(circle(*point(r,a),4.2,'accent' if a==-45 else 'ink',2.5,'paper') for r,a in [(46,-45),(46,225),(46,145),(33,28)])
    if name=='Theseus':
        return arc(46,195,525)+arc(33,205,310)+arc(33,-35,155)+arc(21,210,510)+path('M 60 14 V 27 M 81 60 H 93 M 60 93 V 106')+path('M 34 60 H 60','accent',2.8)+''.join(path(f'M {x} 55 L {x+5} 60 L {x} 65','accent',2.5) for x in (3,14,25))+dot(60,60,4.5)
    if name=='Polyidus':
        return path('M 5 60 Q 60 -2 115 60 Q 60 122 5 60 Z')+arc(29,7,173,'muted',2.4)+arc(29,187,353,'muted',2.4)+arc(17,12,168,'muted',2.4)+arc(17,192,348,'muted',2.4)+path('M 17 60 H 103','accent',2.8)+arrow(103,60)+circle(60,60,4.8,'accent',2.8,'paper')
    if name=='Rhadamanthys':
        return circle(60,60,46)+ticks()+path('M 36 42 H 84 M 60 45 V 82 M 50 83 H 70 L 74 89 H 46 Z')+circle(60,42,4.5,'ink',2.3,'paper')+''.join(path(f'M {x} 42 L {x-11} 65 H {x+11} Z',w=1.8)+path(f'M {x-11} 65 A 11 10 0 0 0 {x+11} 65 Z','ink',1.8,'accent') for x in (39,81))
    raise ValueError(name)

def svg(body,w,h,theme):
    ink,muted,accent,paper=THEMES[theme]
    for key,val in [('ink',ink),('muted',muted),('accent',accent),('paper',paper)]:
        body=body.replace(f'"{key}"',f'"{val}"')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" stroke-linecap="round" stroke-linejoin="round">\n{body}\n</svg>\n'
def text(s,x,y,size,spacing=0,color='ink'):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="DejaVu Sans Light, DejaVu Sans, sans-serif" font-weight="200" font-size="{size}" letter-spacing="{spacing}" fill="{color}">{escape(s)}</text>'
def lockup(n):
    return f'<g transform="translate(96 8) scale(1.4)">{mark(n)}</g>'+text(n.upper(),180,205,23,2)+text('DAEDALUS · '+NAMES[n],180,228,12,.35)
def main():
    for theme in THEMES:
        folder=ROOT/theme; folder.mkdir(exist_ok=True)
        cols=5; rows=-(-len(NAMES)//cols); W=cols*360; H=80+rows*244+8
        board=f'<rect width="{W}" height="{H}" fill="paper"/>'+text('DAEDALUS — logo suite',W//2,38,31,2)+text('technical blueprint identity system',W//2,62,13,2,'muted')
        for i,n in enumerate(NAMES):
            slug=n.lower()
            (folder/f'{slug}-icon.svg').write_text(svg(mark(n),120,120,theme))
            (folder/f'{slug}-logo.svg').write_text(svg(lockup(n),360,244,theme))
            board+=f'<g transform="translate({i%cols*360} {80+i//cols*244})">{lockup(n)}</g>'
        for c in range(1,cols): board+=path(f'M {c*360} 80 V {H-8}','muted',.5)
        for r in range(1,rows): board+=path(f'M 12 {80+r*244} H {W-12}','muted',.5)
        (folder/'suite.svg').write_text(svg(board,W,H,theme))
if __name__=='__main__': main()
