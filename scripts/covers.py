#!/usr/bin/env python3
"""The covers of the five books given forward, drawn for the shelf at book.thonly.org (founder 2026-12-25). Each is one picture of
what its book says it is; build-site.py sets the title over it in the page's language, and build-og.py lays the five in a row.

A cover keeps its colors at every hour: it is a printed thing. Each shape is the finished still picture; motion is CSS, in
build-site.py. NOBODY HERE IS A PORTRAIT: the only people are small figures on a hill, nobody in particular.
⛔ The Seventh of January's wheel shows the Sun and the Moon and nothing else: no houses, no ascendant and no degree, because those
would publish the hour of birth, which is not public. For the same reason its sky says no hour."""
import math, os, random, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from reading_room import C,L,P,R,g,leaf,n

def grad(i,*stops): return f'<linearGradient id="{i}" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
def glow(i,c,o=.8): return f'<radialGradient id="{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
def sky(i): return R(0,0,350,490,f'url(#{i})')
def dots(seed,m,x0,y0,x1,y1,c='#fff'):
    r=random.Random(seed); s=[C(r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(.8,1.9),c,opacity=n(r.uniform(.55,1))) for _ in range(m)]
    return ''.join(s[m//4:])+''.join(f'<g class="twinkle" style="--k:{i}">{x}</g>' for i,x in enumerate((''.join(s[:m//8]),''.join(s[m//8:m//4]))))

# ------------------------------------------------------------------ Air: one flight, and the moments it is made of
def bird(x,y,s,up,rot,c,c2):
    "seen from the side, flying right; `up` is where the wing is in its beat, 1 raised, -1 lowered"
    t=-46*up; far=P(f"M-6 -2C-10 {n(t*.5)} -4 {n(t*.86)} 8 {n(t*.92)}C10 {n(t*.5)} 14 {n(t*.2)} 12 -2Z",c2)
    near=P(f"M-12 0C-24 {n(t*.45)} -26 {n(t*.9)} -20 {n(t*1.08)}C-6 {n(t*.72)} 8 {n(t*.34)} 12 0Z",c)
    body=P("M-44 5L-30 -1C-16 -8 8 -9 20 -5C28 -10 36 -9 39 -5L50 -2L39 0C30 5 6 9 -14 5L-42 10Z",c)
    return g(x,y,far+body+near+C(36,-5,1.3,'#20305e'),s,rot=rot)
def air():
    N=7; o=''
    pt=lambda t:(26+300*t,250-146*math.sin(math.pi*t))
    curve='M'+' L'.join(f"{n(x)} {n(y)}" for x,y in (pt(i/60) for i in range(61)))
    for i in range(N):
        t=.03+.94*i/(N-1); x,y=pt(t); lit=i==3; up=(.95,.35,-.75,1,.4,-.8,.9)[i]      # one wingbeat, read left to right
        slope=math.degrees(math.atan2(-146*math.pi*math.cos(math.pi*t),300))
        b=bird(x,y,.68 if lit else .52,up,round(slope*.6,1),'#f2b22c' if lit else '#ffffff','#c9861a' if lit else '#b3c9e4')
        o+=f'<g class="moment" style="--k:{i}">{b}</g>'
    cl=lambda x,y,s,c:g(x,y,P("M-90 40C-120 40 -124 4 -92 0C-92 -34 -44 -44 -28 -18C-10 -52 48 -46 50 -8C84 -22 112 8 92 40Z",c),s)
    low=''.join(cl(x,y,s,c) for x,y,s,c in ((40,318,.9,'#ffffff'),(196,300,.8,'#fff6e6'),(320,322,1,'#ffffff')))
    return grad('ca',(0,'#4f8fc4'),(.42,'#a9d3ea'),(.66,'#fde6c2'))+glow('cag','#fff3cf',.95),sky('ca')+C(176,96,92,'url(#cag)')+f'<g class="drift">{cl(66,72,.34,"#d6eaf6")}{cl(292,150,.3,"#e6f2f9")}</g>'+L(curve,'#ffffff',1.6,stroke_dasharray='1 7',opacity='.85')+o+f'<g class="drift back">{low}</g>'+P("M0 344C60 320 120 338 176 326S300 318 350 340V490H0Z",'#fffaf0'),'#20305e'

# ------------------------------------------------------------------ Earth: one river, going both ways
def palm(x,y,s,c='#2f6b52',c2='#3f8a63'):
    return g(x,y,L("M0 0C-3 -40 3 -80 0 -118",'#6d4b34',7)+f'<g class="sway" style="--k:{n(x/60)}">'+g(0,-118,''.join(leaf(a,46 if i%2 else 38,(c,c2)[i%2]) for i,a in enumerate(range(-200,30,23)))+C(-7,4,5,'#7a4b2c')+C(6,6,5,'#7a4b2c'))+'</g>',s)
def boat(x,y,s,flip=False): return g(x,y,P("M-52 -6C-34 12 34 12 52 -6L38 -2H-38Z",'#5b3420')+P("M-18 -2C-18 -22 18 -22 18 -2Z",'#e0a86a')+L("M-8 -16V-3M4 -17V-3",'#a87443',2),s,flip=flip)
def earth():
    fld=lambda x,y,w,c,c2:P(f"M{x} {y}h{w}l18 26h{-w-10}Z",c)+L(''.join(f"M{x+8+i*w/5:.0f} {y+5}l{12} 16" for i in range(1,5)),c2,2)
    water="M170 176C214 188 300 196 288 226C276 258 84 252 56 300C36 336 70 352 -10 392V500H360V372C318 352 226 352 232 316C240 278 358 268 352 224C346 192 240 184 186 176Z"
    rip=lambda pts:''.join(L(f"M{x} {y}q{n(12*s)} {n(-5*s)} {n(24*s)} 0t{n(24*s)} 0",'#e3f4f1',n(2.6*s),opacity='.8') for x,y,s in pts)
    up=rip(((250,214,.5),(214,252,.7),(92,300,.9),(60,352,1.1))); down=rip(((296,238,.55),(140,272,.75),(150,322,.95),(250,372,1.1)))
    house=lambda x,y,s:g(x,y,L("M-20 0V-24M0 0V-24M20 0V-24",'#5b3420',4)+R(-26,-48,52,26,'#b87346')+R(-6,-44,12,22,'#6d3f28')+P("M-34 -46L0 -72L34 -46Z",'#8c3f2b'),s)
    return grad('ce',(0,'#f3a65a'),(.22,'#fbd79a'),(.36,'#fff0cf'))+grad('cew',(0,'#7cc1bd'),(.5,'#2f8086'),(1,'#14505c'))+glow('ceg','#fff0b8',.9),sky('ce')+C(116,96,92,'url(#ceg)')+C(116,96,34,'#fff3cf')+P("M0 178V132Q60 92 120 134Q190 74 262 128Q310 104 350 128V178Z",'#d99a6c')+P("M0 184V158Q80 124 170 160Q260 130 350 156V184Z",'#a9875a')+R(0,174,350,316,'#8fae5c')+P("M0 174H350V200Q180 178 0 214Z",'#a9c26c')+fld(8,212,86,'#c9cf78','#8fae5c')+fld(24,186,76,'#b9cb74','#8fae5c')+fld(110,196,70,'#c9cf78','#8fae5c')+P("M0 300Q40 262 20 250L0 246Z",'#7a9b4e')+P(water,'url(#cew)')+f'<g class="flow">{up}</g><g class="flow back">{down}</g>'+palm(318,196,.5)+palm(292,190,.4)+house(326,322,.72)+palm(340,346,.8)+palm(26,300,.78)+f'<g class="bob">{boat(246,226,.34)}</g><g class="bob" style="animation-delay:-3s">{boat(140,308,.72,True)}</g>','#fff6e0'

# ------------------------------------------------------------------ Water: a life beside its chart
def water():
    cx,cy,r1,r2=175,154,118,92
    at=lambda lon,r:(cx+r*math.cos(math.radians(180+lon)),cy-r*math.sin(math.radians(180+lon)))   # Aries 0 at the left, as a chart is drawn
    tick=''.join(L("M{} {}L{} {}".format(*map(n,(*at(a,r2),*at(a,r1)))),'#f2c46d',1.4,opacity='.75') for a in range(0,360,30))+''.join(L("M{} {}L{} {}".format(*map(n,(*at(a,r2),*at(a,r2+6)))),'#f2c46d',1,opacity='.55') for a in range(0,360,10))
    (sx,sy),(mx,my)=at(285,(r1+r2)/2),at(105,(r1+r2)/2)      # the Sun, and the Moon across from it: drawn opposite, never to a degree
    sun=g(sx,sy,f'<g class="pulse">{C(0,0,34,"url(#cwg)")}</g>'+''.join(L("M0 -17V-22",'#ffc861',2.4).replace('<path',f'<path transform="rotate({a})"') for a in range(0,360,45))+C(0,0,13,'#ffc861'))
    moon=g(mx,my,f'<g class="pulse" style="animation-delay:-3s">{C(0,0,32,"url(#cwm)")}</g>'+C(0,0,13,'#f3f1ff')+C(-4,-3,2.6,'#cfcbe8')+C(4,4,1.8,'#cfcbe8')+C(5,-5,1.5,'#cfcbe8'))
    ring=''.join(f'<ellipse cx="175" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#f2c46d" stroke-width="1.6" stroke-dasharray="{d}" opacity="{o}"/>' for y,rx,ry,d,o in ((332,46,5,'26 12',.8),(340,84,10,'34 18',.55),(350,124,16,'40 26',.36)))
    waves=''.join(L(f"M{x} {y}q12 -5 24 0t24 0",'#5f97c4',2.4,opacity='.7') for x,y in ((18,318),(276,312),(36,356),(262,352)))
    b=P("M-52 -6C-34 12 34 12 52 -6L38 -2H-38Z",'#7a4b2c')+P("M-20 -2C-20 -24 16 -24 16 -2Z",'#c9935a')+L("M-10 -18V-3M2 -19V-3",'#8d5f3a',2)+L("M34 -4V-30",'#7a4b2c',2.4)+C(34,-32,26,'url(#cwg)')+C(34,-32,5,'#ffe39a')
    return grad('cw',(0,'#121a46'),(.4,'#2c4486'),(.62,'#6f8fc4'))+grad('cws',(0,'#2f689c'),(.5,'#1a3f70'),(1,'#10264c'))+glow('cwg','#ffc861',.75)+glow('cwm','#dcdcff',.6),sky('cw')+dots(5,54,8,8,342,250)+C(cx,cy,r2,'#121a46',opacity='.35')+C(cx,cy,r1,'none',stroke='#f2c46d',stroke_width=1.8)+C(cx,cy,r2,'none',stroke='#f2c46d',stroke_width=1.8)+tick+L(f"M{n(sx)} {n(sy+18)}L{n(mx)} {n(my-18)}",'#f2c46d',1.6,stroke_dasharray='2 7',opacity='.8')+sun+moon+P("M0 304V286Q60 262 118 288Q176 274 232 290Q296 262 350 284V304Z",'#24386f')+R(0,302,350,190,'url(#cws)')+f'<g class="flow">{waves}</g>'+ring+f'<g class="bob">{g(182,336,b,.8)}</g>','#fff6e0'

# ------------------------------------------------------------------ Fire: a lamp whose light runs like a circuit, in eight ways
def fire():
    cx,cy=175,168; tr=''
    for i in range(8):
        a=45*i+22.5; q=lambda r,t:(cx+r*math.cos(math.radians(a+t)),cy+r*math.sin(math.radians(a+t)))
        p=[q(58,0),q(88,0),q(108,9),q(130,9)]; s=[q(66,-9),q(96,-9),q(112,-15)]
        tr+=f'<g class="moment" style="--k:{i}">'+L('M'+'L'.join(f"{n(x)} {n(y)}" for x,y in p),'#ffc861',2.6)+L('M'+'L'.join(f"{n(x)} {n(y)}" for x,y in s),'#f08a4b',2)+C(*p[3],6,'#5a1518',stroke='#ffc861',stroke_width=2.6)+C(*s[2],3.6,'#ffb07a')+'</g>'
    petal=lambda a,l,w,c,c2:g(175,318,P(f"M0 0C{-w} {-l*.3:.0f} {-w} {-l*.72:.0f} 0 {-l}C{w} {-l*.72:.0f} {w} {-l*.3:.0f} 0 0Z",c)+P(f"M0 0C{-w*.4:.0f} {-l*.3:.0f} {-w*.4:.0f} {-l*.66:.0f} 0 {-l*.86:.0f}C{w*.4:.0f} {-l*.66:.0f} {w*.4:.0f} {-l*.3:.0f} 0 0Z",c2,opacity='.55'),rot=a)
    lotus=''.join(petal(a,l,w,c,c2) for a,l,w,c,c2 in ((-74,104,17,'#b8405a','#d9667c'),(74,104,17,'#b8405a','#d9667c'),(-52,104,20,'#d25a72','#ee8c9d'),(52,104,20,'#d25a72','#ee8c9d'),(-29,100,22,'#ea8296','#f9b3bf'),(29,100,22,'#ea8296','#f9b3bf'),(0,96,25,'#f7a9b6','#ffd9de')))
    fl=P("M0 44C-34 38 -40 0 -18 -28C-10 -40 -6 -58 0 -84C8 -56 20 -44 28 -24C40 6 32 38 0 44Z",'#f5862c')+P("M0 40C-22 34 -24 8 -10 -14C-5 -24 -2 -36 1 -48C8 -30 16 -20 18 -6C24 16 18 36 0 40Z",'#ffc04a')+P("M0 38C-11 34 -12 18 -4 4C-1 -3 0 -9 1 -14C6 -4 11 6 10 18C10 30 7 36 0 38Z",'#fff3cf')
    return grad('cf',(0,'#3d0f18'),(.5,'#7d1f22'),(1,'#3a0d17'))+glow('cfg','#ff9a3c',.85),sky('cf')+f'<g class="pulse">{C(cx,cy,176,"url(#cfg)")}</g>'+C(cx,cy,130,'none',stroke='#ffc861',stroke_width=1.2,opacity='.35')+tr+lotus+f'<g transform="translate(175 178)"><g class="flame">{fl}</g></g>'+P("M0 322C60 304 120 316 175 312S290 304 350 322V490H0Z",'#2c0a13')+L("M0 322C60 304 120 316 175 312S290 304 350 322",'#c8576b',2,opacity='.6'),'#fff0dc'

# ------------------------------------------------------------------ Space: two lights, one above and one on the hill
def space():
    cx,cy=175,130
    sat=''.join(g(96*math.cos(a),96*math.sin(a),C(0,0,17,'url(#csm)')+C(0,0,7,c)) for a,c in ((-.6,'#9fd8e8'),(.97,'#e9b7d8'),(2.54,'#c4b0ea'),(4.11,'#b7e0b5')))
    man=lambda x,y,s,c:g(x,y,P("M-9 0C-10 -26 -10 -34 -5 -38H5C10 -34 10 -26 9 0Z",c)+C(0,-46,7.5,'#1a1030')+L("M9 -34C12 -26 12 -20 11 -14",'#ffc861',1.6,opacity='.8'),s)
    crowd=''.join(man(x,y,s,c) for x,y,s,c in ((86,352,.82,'#3a2a66'),(108,347,.95,'#5a3f86'),(128,343,.62,'#7a4b7a'),(222,343,.66,'#7a4b7a'),(243,346,.98,'#4a3676'),(266,351,.84,'#3a2a66')))
    blaze=P("M0 6C-13 2 -13 -12 -5 -22C-2 -28 0 -34 0 -40C6 -28 12 -20 12 -10C12 0 8 5 0 6Z",'#ff9a3c')+P("M0 4C-6 0 -6 -8 -1 -16C4 -10 7 -4 5 1Z",'#ffe39a')
    return grad('cs',(0,'#0b0826'),(.4,'#2a1d62'),(.6,'#7a3f7e'),(.74,'#f0955a'))+glow('csg','#e3d8ff',.9)+glow('csm','#ffffff',.5)+glow('csw','#ffb45a',.95),sky('cs')+dots(9,84,6,6,344,262)+C(cx,cy,96,'none',stroke='#c4b0ea',stroke_width=1.3,opacity='.5')+C(cx,cy,62,'none',stroke='#c4b0ea',stroke_width=1.3,opacity='.75')+f'<g class="pulse">{C(cx,cy,82,"url(#csg)")}</g>'+C(cx,cy,27,'#fbf7ff')+g(cx,cy,sat,cls='orbit')+f'<g class="pulse" style="animation-delay:-3s">{C(175,326,130,"url(#csw)")}</g>'+crowd+P("M0 372C70 344 130 338 175 338S280 344 350 372V490H0Z",'#170f36')+g(175,340,L("M-12 2L12 -3M-12 -3L12 2",'#5b3420',4)+f'<g class="flame">{blaze}</g>')+L("M40 358C96 342 136 338 175 338S254 342 310 358",'#ffb45a',2,opacity='.5'),'#fff6e6'

ART={'Air':air,'Earth':earth,'Water':water,'Fire':fire,'Space':space}
def cover(key,title,face,label,width,edition=''):
    """title: (y, size, line) for each line, as build-site.py's table breaks it. edition: a line drawn under it, already markup-safe."""
    d,b,ink=ART[key]()
    t=''.join(f'<text x="175" y="{y}" text-anchor="middle" fill="{ink}" font-family="{face}" font-weight="600" font-size="{z}">{s}</text>' for y,z,s in title)
    if edition: t+=f'<text x="175" y="462" text-anchor="middle" fill="{ink}" opacity=".85" {edition}</text>'
    hinge=R(0,0,5,490,'#000',opacity='.16')+R(9,0,2,490,'#fff',opacity='.16')
    return f'<svg class="bookcover" viewBox="0 0 350 490" width="{width}" height="{int(width*1.4)}" role="img" aria-label="{label}"><defs>{d}</defs>{b}{t}{hinge}</svg>'
