#!/usr/bin/env python3
"""book.thonly.org's drawings: a public library's reading room, one long table under tall windows. By day the garden is in the
windows; in the dark theme it is evening and the reading lamps are lit. The books lie in pairs, one worn and one new.

build-site.py imports this file and writes the drawings into the page; `python3 scripts/reading_room.py` writes the four picture
files the Terms and Privacy pages show (art/*.svg) and legal.css's colors are its LOOK. The same words in, the same bytes out.

NOBODY HERE IS A PORTRAIT: the readers are nobody in particular, no one is drawn writing a book, and no received book carries its
real cover. Colors that change with the hour are the variables in LOOK. Each shape is the finished still picture; motion is CSS."""
import math, os, random, re, sys
HERE=os.path.dirname(os.path.abspath(__file__))

# ---- the two hours. One table, so the page, the picture files and Terms and Privacy cannot disagree.
LOOK={'day':dict(k1='#bfe0f2',k2='#fff0d4',cloud='#ffffff',ray='#fff3cf',shade='rgba(60,40,80,.17)',lamp='0',star='0',beam='.5',rim='#fff4d2',
    wall='#e8e0f6',wall2='#d6caec',wall3='#c9bbe4',trim='#fffaf2',trim2='#dccfe6',d1='#a96d3d',d2='#87532d',d3='#cf955c',d4='#e0ae78',
    fl1='#e2b684',fl2='#cc9a66',rug='#7a5cb4',rug2='#e9c98f',lf1='#3f9360',lf2='#5fb277',tr='#8a6a54',far='#b9d3c4',far2='#9dbfae',
    shd='#e8a63c',brass='#b9892a',grass='#b7d6a4',grass2='#9cc48d',path='#efdcc0',stone='#ded6e6',foot='#2a1f45',a='#dcecf6',b='#efe3c6',c='#cfe6ea',
    orb='#ffd27a',river='#8fc6da',river2='#c4e4ec',deep='#3d3478',screen='#2b2559'),
 'night':dict(k1='#0f1440',k2='#4b3b7e',cloud='#37356c',ray='#8f9ae0',shade='rgba(0,0,0,.36)',lamp='1',star='1',beam='.1',rim='#ffc56b',
    wall='#3b305e',wall2='#30274e',wall3='#271f42',trim='#83739f',trim2='#5d5079',d1='#7a4c36',d2='#5b382a',d3='#a16c46',d4='#c48a55',
    fl1='#5e4452',fl2='#4a3444',rug='#4f3a80',rug2='#b98a5e',lf1='#205c4d',lf2='#2d705a',tr='#4a3a4c',far='#242f5e',far2='#2c3a6c',
    shd='#ffd98a',brass='#d9a441',grass='#26424a',grass2='#1f3842',path='#3b3158',stone='#4a3f6b',foot='#130e22',a='#2b3566',b='#4a3a3c',c='#1f3f5c',
    orb='#fff3d6',river='#27517c',river2='#3f6f98',deep='#1d1848',screen='#1b1640')}

n=lambda v:f"{v:.1f}".rstrip('0').rstrip('.')
def g(x,y,body,s=1,cls='',flip=False,rot=0,k=None):
    t=f"translate({n(x)} {n(y)})"+(f" rotate({rot})" if rot else '')+(f" scale({'-' if flip else ''}{s} {s})" if s!=1 or flip else '')
    if cls: body=f'<g class="{cls}"'+(f' style="--k:{k}"' if k is not None else '')+f'>{body}</g>'
    return f'<g transform="{t}">{body}</g>'
def P(d,fill='none',**k): return f'<path d="{d}" fill="{fill}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def L(d,c,w,**k): return P(d,'none',stroke=c,stroke_width=w,stroke_linecap='round',stroke_linejoin='round',**k)
def C(x,y,r,f,**k): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
def R(x,y,w,h,f,rx=0,**k): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"'+(f' rx="{rx}"' if rx else '')+f' fill="{f}"'+''.join(f' {q.replace("_","-")}="{v}"' for q,v in k.items())+'/>'
SK,SK2='#b87346','#94552f'
def head(kind,skin=SK,sk2=SK2):
    "profile facing right, neck at 0,0, about 84 high"
    h=(C(-31,-54,13,'#e6dfd6') if kind=='gran' else '')+P("M-12 8L-10 -20H16L15 10C6 16 -6 15 -12 8Z",sk2)
    h+=P("M-24 -44C-26 -72 -8 -84 10 -82C30 -80 36 -66 35 -52C36 -47 41 -42 42 -38C42 -35 37 -35 36 -33C37 -29 36 -27 35 -25C36 -17 30 -11 20 -11C2 -10 -20 -20 -24 -44Z",skin)
    h+=L("M36 -58C35 -52 41 -44 42 -38",'var(--rim)',2.2,opacity='.75')
    ink='#2b1410'
    if kind=='curl':
        h+=P("M-26 -26C-50 -30 -58 -66 -40 -86C-36 -112 2 -122 20 -107C40 -106 50 -84 38 -67C30 -72 18 -72 8 -66C4 -56 -2 -50 -6 -44C-10 -34 -16 -26 -26 -26Z",'#2b1a1c')+''.join(C(x,y,9,'#46303a',opacity='.55') for x,y in ((-34,-74),(-22,-94),(-2,-100),(18,-94),(-36,-52),(-14,-76)))+C(-6,-28,3.4,'#f2b22c')
    elif kind=='scarf':
        h+=P("M-16 20C-40 6 -38 -22 -34 -46C-32 -80 -8 -95 14 -91C32 -88 40 -76 38 -63C30 -71 17 -72 10 -63C3 -52 4 -32 10 -19C15 -9 21 -7 28 -8C32 10 10 26 -16 20Z",'#e9b7a4')+L("M-26 -56C-20 -76 -4 -84 12 -83M-22 -20C-18 -4 -4 8 14 6",'#cf8f7c',2.6)
    elif kind=='mother':
        h+=C(-33,-62,17,'#2a1722')+L("M-42 -70Q-34 -78 -25 -73",'#7b4a63',2.2,opacity='.8')
        h+=P("M-27 -30C-40 -70 -14 -94 14 -89C31 -86 37 -74 35 -61C24 -72 12 -71 4 -63C2 -52 -3 -46 -6 -38C-11 -26 -20 -20 -27 -30Z",'#2a1722')+L("M-18 -64C-12 -78 2 -84 15 -82",'#7b4a63',2.4,opacity='.8')
        h+=C(-6,-29,3,'#f2b22c')
    elif kind=='girl':
        h+=P("M-24 -44C-40 -46 -50 -34 -46 -14C-34 -14 -26 -22 -22 -34Z",'#2a1722')+C(-24,-42,5.5,'#e4572e')
        h+=P("M-26 -36C-36 -70 -14 -94 14 -89C31 -86 38 -72 36 -57C28 -62 18 -64 6 -61C2 -52 -4 -48 -6 -42C-12 -34 -20 -30 -26 -36Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    elif kind=='boy':
        h+=P("M-24 -34C-36 -70 -14 -93 14 -89C31 -86 38 -74 36 -62C28 -68 16 -70 6 -65C3 -56 -3 -52 -6 -46C-9 -38 -16 -34 -24 -34Z",'#2a1722')+L("M-16 -66C-10 -78 2 -83 15 -81",'#7b4a63',2.4,opacity='.8')
    else:
        h+=P("M-26 -34C-34 -68 -12 -92 14 -87C28 -84 34 -76 34 -67C24 -74 12 -72 4 -66C2 -56 -4 -52 -6 -44C-10 -34 -18 -30 -26 -34Z",'#f1ece6')+L("M-20 -62C-14 -74 -2 -80 12 -80",'#fff',2,opacity='.9')+L("M-22 -44C-18 -40 -12 -40 -8 -44",'#cfc4ba',1.6)
        h+=L("M26 -36C29 -34 31 -33 34 -34",sk2,1.3,opacity='.7')
    h+=L("M20 -47Q25.5 -42.5 31 -47",ink,2.4)+L("M18 -56Q25 -60 31.5 -56.5",'#cfc4ba' if kind=='gran' else ink,2.4)
    h+=L("M35 -27C31 -21.5 26 -21.5 21 -26",'#7a2f1c',2.4)+C(22,-34,5.5,'#e4572e',opacity='.22')
    if kind=='scarf': return h
    return h+P("M-7 -48C-13 -50 -14 -36 -6 -34Z",skin)+L("M-8 -45C-11 -44 -10 -39 -7 -38",sk2,1.6)

TOR="M-50 -34C-58 -84 -52 -128 -24 -148C-6 -158 22 -154 34 -134C46 -112 44 -72 40 -40C14 -30 -24 -28 -50 -34Z"
def torso(c,sh): return P(TOR,c)+P("M-50 -34C-58 -84 -52 -128 -24 -148C-34 -118 -34 -70 -18 -31C-30 -30 -42 -31 -50 -34Z",sh,opacity='.5')+L("M30 -139C44 -116 44 -76 40 -44",'var(--rim)',3,opacity='.8')

def shade(x,y,rx,ry): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="var(--shade)"/>'
def stars(W,y0,y1,k):
    r=random.Random(k); return '<g class="stars" fill="#fff">'+''.join(C(r.randint(8,W-8),r.randint(y0,y1),r.uniform(.8,1.7),'#fff') for _ in range(int(W/24)))+'</g>'
def cloud(x,y,w): return g(x,y,P(f"M{-w/2} 0C{n(-w*.4)} -10 {n(-w*.24)} -9 {n(-w*.18)} -15C{n(-w*.06)} -28 {n(w*.1)} -24 {n(w*.15)} -12C{n(w*.27)} -15 {n(w*.42)} -8 {w/2} 0Z",'var(--cloud)'))
def drift(b,back=False): return f'<g class="drift{" back" if back else ""}">{b}</g>'
def twinkle(W,y0,y1,k,m=6):
    r=random.Random(k*7); return '<g class="stars">'+''.join(f'<g class="twinkle" style="--k:{i}">{C(r.randint(20,W-20),r.randint(y0,y1),2.1,"#fff")}</g>' for i in range(m))+'</g>'
def butterfly(c,c2):
    w=lambda f:g(0,0,f'<g class="wing">{P("M0 0C6 -18 24 -20 22 -8C21 0 10 3 0 2Z",c)+P("M0 1C8 2 18 6 14 14C10 19 2 12 0 4Z",c2)}</g>',flip=f)
    return w(False)+w(True)+L("M0 -5V8",'#4a2d1c',2.4)
def swallow(x,y,s=1): return g(x,y,P("M0 0C-8 -8 -16 -8 -22 -4C-14 -3 -8 2 -2 6C6 2 14 -4 24 -2C16 -8 8 -6 0 0Z",'var(--far2)'),s)

DEEP,DEEP2,FAIR,FAIR2='#7d4a30','#5f3521','#e0a884','#bf8260'
def person(kind,c,sh,low,lowsh,arm,skirt=True,skin=None):
    "standing, facing right, hands where `arm` says"
    o=P("M-34 0C-34 -9 -22 -10 -14 -9C-6 -7 -2 -4 -2 0Z",SK2)+P("M4 0C4 -9 16 -10 24 -9C32 -7 38 -4 38 0Z",SK)
    if skirt: o+=P("M-36 -112C-42 -70 -38 -34 -34 -8H32C38 -40 42 -76 36 -112Z",low)+P("M-36 -112C-42 -70 -38 -34 -34 -8H-16C-24 -44 -24 -80 -18 -112Z",lowsh)+R(-35,-26,68,7,'#f2b22c',2,opacity='.75')
    else: o+=P("M-38 -112C-40 -70 -34 -36 -28 -8H-8C-4 -36 0 -60 2 -76C6 -50 8 -28 10 -8H30C36 -40 40 -76 36 -112Z",low)+P("M-38 -112C-40 -70 -34 -36 -28 -8H-16C-22 -40 -24 -76 -20 -112Z",lowsh)
    o+=g(0,-80,torso(c,sh))+g(4,-230,head(kind),rot=arm.get('nod',3))
    (ex,ey),(hx,hy)=arm['e'],arm['h']
    if 'b' in arm: (bx,by)=arm['b']; o=L(f"M6 -200L{bx} {by}",sh,22)+L(f"M{n(6+(bx-6)*.8)} {n(-200+(by+200)*.8)}L{bx} {by}",SK2,12)+o
    o+=L(f"M-4 -200Q{n(ex*.6)} {n(ey-4)} {ex} {ey}",c,28)+L(f"M{ex} {ey}L{hx} {hy}",SK,13)+C(hx,hy,8.5,SK)
    return o.replace(SK,skin[0]).replace(SK2,skin[1]) if skin else o
def leaf(a,l,c): 
    r=math.radians(a); x,y=l*math.cos(r),l*math.sin(r); px,py=-y*.2,x*.2
    return P(f"M0 0Q{n(x*.5+px)} {n(y*.5+py)} {n(x)} {n(y)}Q{n(x*.5-px)} {n(y*.5-py)} 0 0Z",c)
def pot(x,y,s=1,k=0,c='#c8694a',c2='#a24f35',l=54):
    f=''.join(leaf(a,l*(1 if i%2 else .82),('var(--lf1)','var(--lf2)')[i%2]) for i,a in enumerate((-160,-138,-116,-94,-74,-52,-28)))
    return g(x,y,g(0,-30,f,cls='sway',k=k)+P("M-20 -32H20L15 0H-15Z",c)+P("M-20 -32H-8L-7 0H-15Z",c2,opacity='.6')+R(-22,-36,44,8,c,3),s)
def tree(x,y,s=1,k=0):
    fl=''.join(g(a,b,''.join(g(0,0,P("M0 0C-5 -5 -4 -12 0 -14C4 -12 5 -5 0 0Z",'#fff4ea'),rot=q) for q in range(0,360,72))+C(0,0,3,'#f2b22c'),c) for a,b,c in ((-70,-250,1.1),(-22,-292,1.2),(40,-268,1),(76,-228,1.1),(6,-232,1.2),(-46,-206,.9)))
    return g(x,y,L("M0 0C-6 -60 8 -110 0 -170M0 -120C-20 -150 -40 -170 -52 -200M2 -110C22 -150 44 -160 56 -196",'var(--tr)',16)+g(0,-150,g(0,150,''.join(C(a,b,c,('var(--lf1)','var(--lf2)')[i%2]) for i,(a,b,c) in enumerate(((-60,-226,50),(56,-222,52),(0,-262,58),(-24,-212,44),(28,-206,40))))+fl),cls='sway',k=k),s)
def petals(ps): return ''.join(g(x,y,P("M0 0C-5 -5 -4 -12 0 -14C4 -12 5 -5 0 0Z",'#fff4ea'),1,cls='fall',k=i,rot=40*i) for i,(x,y) in enumerate(ps))

# ================================================================== the room
def defs(k): return f'<defs><linearGradient id="sky{k}" x2="0" y2="1"><stop stop-color="var(--k1)"/><stop offset=".85" stop-color="var(--k2)"/></linearGradient><linearGradient id="ry{k}" x1="1" x2="0" y2="1"><stop stop-color="var(--ray)" stop-opacity=".55"/><stop offset="1" stop-color="var(--ray)" stop-opacity="0"/></linearGradient><radialGradient id="lg{k}"><stop stop-color="#ffc861" stop-opacity=".62"/><stop offset="1" stop-color="#ffc861" stop-opacity="0"/></radialGradient></defs>'
OLD=(('#c9a468','#a98448'),('#7f9db0','#5f7f94'),('#b5705c','#935342'),('#8c9a72','#6d7b55'))     # cloth that has been read
NEW=(('#6b4fa0','#4f3a80'),('#2f7f86','#23626a'),('#c8576b','#a03f52'),('#e0a22e','#b97f1c'))     # cloth just bound
def bound(x,y,c,w=52,h=70,rot=0,old=False):
    "a closed book seen from the front, its foot at 0,0"
    o=R(-w/2+3,-h+3,w,h-1,'#efe2c6',2)+R(-w/2,-h,w,h,c[0],3)+R(-w/2,-h,9,h,c[1],2)
    if old: o+=P(f"M{n(w/2-11)} -{h}H{n(w/2)}V{n(-h+11)}ZM{n(w/2-9)} 0H{n(w/2)}V-9Z",'#e9d9b8')+L(f"M{n(-w/2+15)} {n(-h*.62)}H{n(w/2-9)}M{n(-w/2+15)} {n(-h*.52)}H{n(w/2-17)}",c[1],2,opacity='.8')+L(f"M-{n(w/2-2)} -{n(h*.3)}l5 6",'#e9d9b8',2)
    else: o+=R(-w/2+15,-h+9,w-23,h-18,'none',2,stroke='#f2c46d',stroke_width=1.8)+C(4.5,-h*.55,5,'#f2c46d')
    return g(x,y,o,rot=rot)
def flat(x,y,c,w=74,h=13,old=False):
    "a closed book lying down, its long side to us"
    return g(x,y,R(-w/2,-h,w,h,c[0],3)+R(-w/2+7,-h+3.4,w-7,h-6.8,'#f3e6cb' if not old else '#e2cfa6')+R(-w/2,-h,9,h,c[1],3))
def opened(x,y,s=1): return g(x,y,P("M-46 0Q-23 -17 0 -4Q23 -17 46 0L48 5H-48Z",'#6b4fa0')+P("M-43 0Q-22 -15 0 -3Q22 -15 43 0Z",'#fffaf0')+L("M-32 -5Q-20 -10 -8 -6M8 -6Q20 -10 32 -5",'#cbbfae',1.6),s)
def held(x,y,c,s=1,rot=0): return g(x,y,P("M0 0L-32 -13L-25 -60L6 -47Z",'#fffaf0')+L("M-22 -23L-4 -15M-20 -33L-2 -25M-18 -43L0 -35",'#d3c7b4',1.8)+P("M0 0L30 -15L37 -61L6 -47Z",c[0])+L("M0 0L6 -47",c[1],4),s,rot=rot)
def lamp(x,y,k,s=1): return g(x,y,C(0,-58,92,f'url(#lg{k})',**{'class':'lit'})+R(-19,-5,38,5,'var(--brass)',2)+L("M0 -4V-54",'var(--brass)',4)+P("M-36 -52C-34 -74 -18 -80 0 -80S34 -74 36 -52Z",'var(--shd)')+L("M-36 -52H36",'var(--brass)',3)+L("M-24 -60C-21 -70 -12 -74 -4 -75",'#fff',2.4,opacity='.5')+C(0,-83,3.4,'var(--brass)'),s)
def sits(kind,c,sh,arm,skin=None):
    "a reader at the table: 0,0 is the table's edge in front of them, and the table hides the rest"
    return g(0,112,person(kind,c,sh,OX,OX2,arm,skin=skin))
OX,OX2='#8c2f2b','#6d211f'
def hills(w,y,seed=2):
    r=random.Random(seed); o=''
    for j,c in enumerate(('var(--far)','var(--far2)')):
        d=f"M-10 {y+60}V{y-26+j*18}"; x=-10
        while x<w+10: q=r.randint(70,120); d+=f"Q{x+q//2} {y-44+j*22-r.randint(0,22)} {x+q} {y-22+j*18}"; x+=q
        o+=P(d+f"V{y+60}Z",c)
    return o
def pane(k,w,h,i=0):
    "what the window shows: the library's garden"
    t=(tree(w*.7,h+60,1.05,i),tree(w*.12,h+74,1.1,i),tree(w*.92,h+40,.92,i))[i%3]
    return R(0,0,w,h,f'url(#sky{k})')+stars(w,6,int(h*.5),4+i)+cloud(w*.4,56+i*22,w*.6)+(C(w*.3,64,17,'#fff3d6',**{'class':'stars'}) if i==1 else '')+hills(w,h-52,2+i)+R(0,h-34,w,40,'var(--grass)')+t
def arch(w,h,r=0):
    return f"M{-r} {h+r}V{n(w/2)}A{n(w/2+r)} {n(w/2+r)} 0 0 1 {w+r} {n(w/2)}V{h+r}Z"
def window(x,y,w,h,k,i=0):
    "a tall window with a round head; x,y its top left"
    c=f'cp{k}{i}'
    o=P(arch(w,h,11),'var(--trim)')+f'<clipPath id="{c}"><path d="{arch(w,h)}"/></clipPath><g clip-path="url(#{c})">{pane(k,w,h,i)}</g>'
    o+=L(f"M{w/2} 0V{h}M0 {n(w/2)}H{w}M0 {n(w/2+(h-w/2)*.52)}H{w}",'var(--trim)',6)+L(f"M{w/2} {n(w/2)}L{n(w*.15)} {n(w*.15)}M{w/2} {n(w/2)}L{n(w*.85)} {n(w*.15)}",'var(--trim)',4)
    return g(x,y,o+R(-20,h+8,w+40,13,'var(--trim2)',4)+R(-20,h+8,w+40,5,'var(--trim)',3))
def sunlit(k,x,y,w,h,dx):
    "the window's light on the floor, with its bars"
    q=lambda a,b,c,d:P(f"M{n(x+w*a-dx*c)} {n(y+h*c)}L{n(x+w*b-dx*c)} {n(y+h*c)}L{n(x+w*b-dx*d)} {n(y+h*d)}L{n(x+w*a-dx*d)} {n(y+h*d)}Z",'var(--ray)')
    return '<g class="beam">'+''.join(q(a,b,c,d) for a,b in ((0,.47),(.53,1)) for c,d in ((0,.46),(.54,1)))+'</g>'
def table(x0,x1,y,h,legs):
    "seen a little from above, so what lies on it lies on something; its front is closed, as an old library's is"
    a,b=x0+14,x1-14; m=max(2,round((b-a)/190)); st=(b-a)/m
    return shade((x0+x1)//2,y+h,(x1-x0)//2,12)+R(a,y+20,b-a,h-22,'var(--d1)')+''.join(R(a+i*st+14,y+42,st-28,h-62,'var(--d2)',4)+R(a+i*st+18,y+46,st-36,h-70,'var(--d1)',3) for i in range(m))+R(a,y+20,b-a,11,'var(--shade)')+R(a,y+h-10,b-a,10,'var(--d2)',2)+R(x0,y,x1-x0,24,'var(--d3)',8)+R(x0,y+16,x1-x0,9,'var(--d1)',4)+L(f"M{x0+10} {y+3}H{x1-10}",'var(--d4)',3)
def drawers(x,y,cols=5,rows=4,cw=46,rh=34):
    "a card catalog: the old way to find a book"
    w,h=cols*cw+16,rows*rh+16; o=shade(w//2,18,w//2+14,8)+R(10,0,16,18,'var(--d2)',3)+R(w-26,0,16,18,'var(--d2)',3)+R(0,-h,w,h,'var(--d1)',6)+R(-7,-h-9,w+14,13,'var(--d3)',5)
    for i in range(cols):
        for j in range(rows): a,b=8+i*cw,-h+8+j*rh; o+=R(a+3,b+3,cw-6,rh-6,'var(--d3)',3)+R(a+cw/2-10,b+8,20,8,'#fff6e4',1.5)+C(a+cw/2,b+rh-10,2.8,'var(--brass)')
    return g(x,y,o)
def cart(x,y):
    "books on their way back to their places"
    def row(y0,cs): 
        o='';x=-56
        for i,(c,old,w,h) in enumerate(cs): o+=R(x,y0-h,w,h,c[0],2)+R(x,y0-h+7,w,4,c[1] if old else '#f2c46d'); x+=w+1.5
        return o
    top=[(OLD[0],1,14,46),(NEW[0],0,16,54),(OLD[1],1,13,44),(NEW[1],0,15,52),(OLD[2],1,16,48),(NEW[3],0,13,50),(OLD[3],1,15,46)]
    low=[(NEW[2],0,16,44),(OLD[1],1,15,42),(OLD[0],1,17,46),(NEW[0],0,13,40),(OLD[2],1,16,44),(NEW[1],0,15,42),(OLD[3],1,13,40)]
    return g(x,y,shade(0,4,84,7)+C(-52,-8,9,'#3a3348')+C(52,-8,9,'#3a3348')+C(-52,-8,3,'#b8aecb')+C(52,-8,3,'#b8aecb')+R(-68,-130,8,120,'var(--d1)',3)+R(60,-130,8,120,'var(--d1)',3)+row(-20,low)+row(-82,top)+R(-66,-22,132,8,'var(--d3)',3)+R(-66,-84,132,8,'var(--d3)',3)+L("M-64 -128H-86",'var(--d2)',7))
def dog(x,y,s=1): return g(x,y,shade(0,2,58,7)+g(-46,-8,L("M0 0C-14 -2 -18 -14 -8 -20",'#c98f56',8),cls='tail')+P("M-52 0C-60 -30 -30 -44 0 -42C30 -44 50 -28 48 0Z",'#d9a468')+P("M-52 0C-58 -22 -40 -36 -18 -38C-34 -22 -34 -8 -28 0Z",'#b97f45',opacity='.6')+P("M22 -6C16 -28 32 -36 48 -32C62 -30 74 -16 78 -10C80 -2 70 2 58 2C44 4 28 4 22 -6Z",'#e6b57c')+P("M34 -30C26 -26 24 -10 32 -4C42 -8 44 -22 42 -32Z",'#a66d38')+L("M52 -18q5 3 9 0",'#4a2d1c',2.2)+C(76,-10,3.6,'#3a2418'),s)
def child(kind,c,sh,bk,skin=None):
    "on a cushion on the floor, a book in the lap"
    o=shade(4,4,64,9)+f'<ellipse cx="0" cy="-8" rx="58" ry="14" fill="#e08fa3"/><ellipse cx="0" cy="-13" rx="54" ry="11" fill="#f0b0bf"/>'+P("M-42 -14C-52 -44 -20 -52 6 -48C34 -48 60 -34 58 -20C56 -10 30 -8 6 -10C-14 -8 -34 -6 -42 -14Z",'#3f5f9a')+P("M-42 -14C-52 -44 -20 -52 -4 -48C-20 -38 -22 -20 -10 -9C-24 -7 -36 -8 -42 -14Z",'#2f4a7c',opacity='.7')
    o+=g(-6,6,torso(c,sh).replace('var(--rim)','var(--rim)'))+g(-2,-144,head(kind),rot=12)+held(50,-46,bk,.9,8)+L("M-10 -112Q6 -78 22 -66",c,24)+L("M22 -66L44 -58",SK,12)+C(46,-58,8,SK)
    return o.replace(SK,skin[0]).replace(SK2,skin[1]) if skin else o
def passing(k,x,y,s,gap=176):
    "the page's one sentence: a book handed on"
    a=g(x,y,sits('gran','#8f7cc8','#6f5da8',{'e':(44,-146),'h':(78,-172),'nod':3}),s); b=g(x+gap*s,y,sits('girl','#f0b83c','#cf9431',{'e':(36,-146),'h':(66,-166),'nod':-3,'b':(58,-150)}),s,flip=True)
    return a+b+bound(x+gap*s*.5,y-34*s,OLD[0],round(50*s),round(68*s),-7,True)
def wide():
    k='w'; o=defs(k)+R(0,0,1280,720,'var(--wall)')+R(0,456,1280,150,'var(--wall2)')+R(0,450,1280,10,'var(--trim2)')+''.join(R(x,482,112,96,'none',4,stroke='var(--wall3)',stroke_width=3) for x in range(16,1280,136))
    o+=R(0,600,1280,120,'var(--fl1)')+R(0,594,1280,10,'var(--trim2)')+''.join(L(f"M{n(640+(x-640)*.72)} 604L{x} 720",'var(--fl2)',2) for x in range(-160,1460,90))
    o+=''.join(window(x,58,168,340,k,i) for i,x in enumerate((640,858,1076)))
    o+=f'<ellipse cx="900" cy="668" rx="400" ry="40" fill="var(--rug)"/><ellipse cx="900" cy="668" rx="366" ry="31" fill="none" stroke="var(--rug2)" stroke-width="5"/>'+''.join(sunlit(k,x,634,150,78,64) for x in (620,838,1056))
    # behind the table
    o+=passing(k,664,500,.94)+g(944,500,sits('boy','#3f8f8a','#2c6d69',{'e':(34,-140),'h':(56,-158),'nod':10}),.94)+g(1168,500,sits('scarf','#c8576b','#a03f52',{'e':(34,-138),'h':(58,-134),'nod':12},skin=(FAIR,FAIR2)),.94,flip=True)
    o+=held(1006,468,NEW[0],1.04,4)
    o+=table(574,1330,500,128,(604,1240))
    o+=lamp(888,512,k,.92)+flat(836,514,OLD[1],78,14,True)+flat(840,500,NEW[2],72,13)+opened(1104,513,.94)+lamp(1050,512,k,.92)+flat(618,514,NEW[1],70,13)
    # in front of it
    o+=g(716,696,child('mother','#e9e4d8','#c3baa7',NEW[3],skin=(DEEP,DEEP2)),.7)+dog(900,698,.86)
    # by the wall: the card catalog, and the cart coming back
    o+=drawers(40,600,5,4,44,31)+pot(82,467,.92,2,l=60)+flat(196,467,OLD[2],70,14,True)+flat(200,453,NEW[0],64,13)+bound(248,467,OLD[3],40,54,0,True)
    o+=g(352,690,person('curl','#e0a22e','#b97f1c','#5a4a94','#443773',{'e':(40,-150),'h':(66,-168),'nod':2},skin=(DEEP,DEEP2)),.84)+cart(484,692)
    return o
def narrow():
    k='n'; o=defs(k)+R(0,0,440,580,'var(--wall)')+R(0,340,440,130,'var(--wall2)')+R(0,334,440,9,'var(--trim2)')+R(0,462,440,118,'var(--fl1)')+R(0,456,440,9,'var(--trim2)')+''.join(L(f"M{n(220+(x-220)*.7)} 466L{x} 580",'var(--fl2)',2) for x in range(-80,540,62))
    o+=window(46,28,148,262,k,0)+window(248,28,148,262,k,1)
    o+=f'<ellipse cx="220" cy="532" rx="206" ry="28" fill="var(--rug)"/><ellipse cx="220" cy="532" rx="184" ry="21" fill="none" stroke="var(--rug2)" stroke-width="4"/>'+sunlit(k,60,508,124,56,44)+sunlit(k,262,508,124,56,44)
    o+=passing(k,76,384,.86,172)+g(376,384,sits('scarf','#c8576b','#a03f52',{'e':(34,-138),'h':(56,-134),'nod':12},skin=(FAIR,FAIR2)),.86,flip=True)
    o+=table(-20,460,384,122,(34,386))+lamp(272,396,k,.84)+opened(322,397,.82)+flat(40,398,NEW[1],62,12)+flat(42,386,OLD[1],56,11,True)
    return o+g(108,556,child('mother','#e9e4d8','#c3baa7',NEW[3],skin=(DEEP,DEEP2)),.6)+dog(224,558,.72)
def scene(): return ''.join(f'<svg class="scene {c}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{b}</svg>' for c,w,h,b in (('wide',1280,720,wide()),('narrow',440,580,narrow())))

# ================================================================== the five books received, each on the sill of its own weather
def spot(k,b): return f'<svg class="spot" viewBox="0 0 420 260" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{defs(k)}{b}{R(0,206,420,54,"var(--d1)")}{R(0,202,420,12,"var(--d3)",4)}'
def frame(): return R(0,0,12,206,'var(--trim)')+R(408,0,12,206,'var(--trim)')+R(0,0,420,10,'var(--trim)')
def sp_air():
    "a paper plane, and the curve it flies"
    c=f'<g class="flap" style="--k:1">{P("M12 8H92C88 70 58 110 40 140C52 166 58 186 62 204H12Z","var(--trim)")}{L("M36 14C38 70 30 110 26 136M62 14C60 66 48 104 36 132","var(--trim2)",3)}</g>'
    pl=P("M0 0L-46 -10L-30 4Z",'#fff')+P("M0 0L-30 4L-28 18Z",'#cfd9ea')+P("M0 0L-28 18L-22 6Z",'#e9eef8')
    return spot('a',R(0,0,420,260,'url(#skya)')+stars(420,12,120,6)+twinkle(420,16,110,6)+drift(cloud(300,70,150))+drift(cloud(150,120,110),True)+hills(420,190,5)+L("M116 176C160 40 250 20 340 92",'#ffffff',3,stroke_dasharray='2 10')+frame()+c+g(0,0,g(352,104,pl,1.1,rot=42),cls='lift',k=1))+shade(238,220,62,6)+bound(236,222,OLD[1],84,112,-4,True)+'</svg>'
def sp_earth():
    "hills, stones set one on another, and a young plant"
    st=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}"/>' for x,y,a,b,c in ((0,-10,36,12,'#9a8f9e'),(3,-29,27,10,'#b5aab8'),(-2,-45,19,8,'#8d8292'),(1,-57,11,6,'#c6bccb')))
    return spot('b',R(0,0,420,260,'url(#skyb)')+stars(420,12,110,8)+twinkle(420,16,90,8)+f'<g class="pulse">{C(316,76,52,"url(#lgb)")}</g>'+C(316,76,24,'var(--orb)')+drift(cloud(120,62,120))+drift(cloud(250,38,90),True)+P("M0 206V130Q70 78 150 116Q220 60 300 112Q360 84 420 118V206Z",'var(--far2)')+P("M0 206V160Q110 122 210 156Q320 128 420 158V206Z",'var(--grass2)')+''.join(L(f"M{x} 206Q{x+(210-x)*.2} 182 {n(210+(x-210)*.45)} 160",'var(--grass)',4) for x in range(-60,500,62))+f'<g class="flock" transform="translate(236 66)">{swallow(0,0,.8)}{swallow(-34,12,.6)}{swallow(-30,-14,.55)}</g>'+frame())+shade(204,220,60,6)+bound(202,222,OLD[0],78,108,3,True)+g(312,220,st)+pot(96,222,.9,2,l=46)+g(128,150,f'<g class="flit">{g(0,0,butterfly("#f2b22c","#e4874a"),.9)}</g>')+'</svg>'
def sp_water():
    "a river under the first stars"
    w=''.join(L(f"M{x} {y}q14 -5 28 0t28 0",'var(--river2)',3,opacity='.85') for x,y in ((60,150),(260,146),(150,166),(320,176),(40,186),(210,190)))
    wh=C(0,0,30,'none',stroke='#f2c46d',stroke_width=2,opacity='.0')
    return spot('c',R(0,0,420,260,'url(#skyc)')+stars(420,12,110,11)+twinkle(420,16,100,11)+P('M116 40A21 21 0 1 0 131 66A17 17 0 0 1 116 40Z','#fff3d6')+R(0,128,420,80,'var(--river)')+hills(420,128,9).replace(f'V188',f'V128')+R(0,128,420,80,'var(--river)')+f'<g class="flow">{w}</g>'+g(0,0,g(320,158,P("M-52 -6C-34 12 34 12 52 -6L38 -2H-38Z",'#7a4b2c')+P("M-18 -2C-18 -22 18 -22 18 -2Z",'#c9935a')+L("M-8 -16V-3M4 -17V-3",'#8d5f3a',2)),cls='bob',k=1)+frame())+shade(196,220,60,6)+bound(194,222,OLD[2],80,110,-3,True)+g(104,222,P("M-20 -54H20L16 0H-16Z",'#eaf6f8',opacity='.55')+P("M-18 -36H18L16 0H-16Z",'var(--river)',opacity='.8')+L("M-13 -46L-10 -6",'#fff',3,opacity='.8'))+'</svg>'
def sp_fire():
    "a tall volume kept on a stand of its own, a flame beside it"
    fl=g(0,-62,P("M0 0C-14 -4 -13 -20 0 -40C13 -20 14 -4 0 0Z",'#f59a2c')+P("M0 -2C-7 -5 -6 -14 0 -25C6 -14 7 -5 0 -2Z",'#ffe39a'),cls='flame',k=1)
    st=P("M-66 0L-52 -30H52L66 0H46L36 -14H-36L-46 0Z",'#7a4b2c')+R(-58,-38,116,10,'#96613a',4)+R(-58,-38,116,4,'#c98f56',2)
    lot=''.join(g(0,0,P("M0 0C-10 -8 -9 -26 0 -36C9 -26 10 -8 0 0Z",c),rot=a) for a,c in ((-58,'#e08fa3'),(58,'#e08fa3'),(-30,'#f0b0bf'),(30,'#f0b0bf'),(0,'#fbd6de')))
    return spot('d',R(0,0,420,260,'url(#skyd)')+stars(420,12,100,13)+twinkle(420,16,90,13)+f'<g class="pulse">{C(210,150,150,"url(#lgd)",opacity=".75")}</g>'+hills(420,180,14)+frame())+shade(210,222,90,7)+g(210,222,st)+bound(210,184,('#8c2f2b','#6d211f'),84,116,0)+g(332,222,f'<g class="pulse">{C(0,-82,62,"url(#lgd)")}</g>'+R(-11,-60,22,60,'#fff2d8',3)+R(-20,-6,40,8,'var(--brass)',3)+L("M0 -60V-66",'#4a2d1c',2.4)+fl)+g(92,222,L("M0 0V-22",'#3f9360',4)+g(0,-20,lot,1.1))+'</svg>'
def sp_space():
    "one screen, and every book going round in it"
    # the ring is a flat circle seen at a slant: the circle turns, and every book turns back by as much, so it stays upright
    m=12; ring='<g transform="translate(210 98) scale(1 .46)"><g class="orbit">'+''.join('<g transform="rotate(%s) translate(90 0) rotate(%s)"><g class="upright"><g transform="scale(1 2.174)"><g class="near" style="--k:%s">%s</g></g></g></g>'%(n(360*i/m),n(-360*i/m),n(i/m),R(-7.5,-10,15,20,c[0],1.5)+R(-7.5,-10,3.4,20,c[1],1)) for i,c in ((i,(OLD+NEW)[i*3%8]) for i in range(m)))+'</g></g>'
    r=random.Random(21); st=''.join(C(r.randint(104,316),r.randint(34,164),r.uniform(.8,1.8),'#fff',opacity='.8') for _ in range(34))
    return spot('e',R(0,0,420,260,'var(--deep)')+''.join(C(r.randint(14,406),r.randint(14,190),r.uniform(.8,2),'#fff',opacity='.75') for _ in range(54))+''.join(f'<g class="twinkle" style="--k:{i}">{C(x,y,2.2,"#fff")}</g>' for i,(x,y) in enumerate(((34,40),(66,120),(44,170),(368,34),(388,96),(352,160))))+f'<g class="shoot" opacity="0">{L("M0 0L-34 -12","#fff",2)}</g>'+frame())+shade(210,224,150,7)+R(90,22,240,158,'#a79cc4',12)+R(98,30,224,142,'var(--screen)',7)+st+f'<g class="pulse">{C(210,98,42,"url(#lge)")}</g>'+C(210,98,11,'#fff3d6')+ring+P("M74 180H346L364 218H56Z",'#c3bad8')+P("M56 218H364V223C364 226 360 226 358 226H62C58 226 56 226 56 223Z",'#8f84ad')+''.join(R(112+i*17,188+j*8,13,5,'#8f84ad',1.5) for i in range(12) for j in range(2))+R(180,205,60,9,'#a79cc4',2)+'</svg>'
SPOT={'Air':sp_air,'Earth':sp_earth,'Water':sp_water,'Fire':sp_fire,'Space':sp_space}

# ================================================================== the foot of the page: the library's garden
def bench(x,y,s=1): return g(x,y,shade(0,2,110,7)+R(-92,-40,12,40,'var(--d2)',3)+R(80,-40,12,40,'var(--d2)',3)+R(-104,-48,208,11,'var(--d3)',4)+R(-98,-92,196,9,'var(--d3)',4)+R(-98,-74,196,9,'var(--d1)',4)+R(-90,-92,7,46,'var(--d2)')+R(83,-92,7,46,'var(--d2)'),s)
def seated(kind,c,sh,low,lowsh,bk,skin=None):
    "on a bench 48 high, side on, reading"
    o=L("M-8 -56H44",low,34)+L("M46 -52V-10",low,24)+L("M46 -30V-10",lowsh,24,opacity='.5')+P("M34 0C34 -10 48 -12 58 -9C68 -6 72 -4 72 0Z",SK2)+g(-14,-28,torso(c,sh))+g(-10,-178,head(kind),rot=10)+(held(66,-92,bk,1,4) if bk else '')+L("M-18 -146Q2 -112 22 -102",c,26)+L("M22 -102L56 -104",SK,13)+C(58,-104,8.5,SK)
    return o.replace(SK,skin[0]).replace(SK2,skin[1]) if skin else o
def hedge(x,w,y,h): return P(f"M{x} {y}V{y-h+14}"+''.join(f"q{n(w/12)} -{16+(i%3)*5} {n(w/6)} 0" for i in range(6))+f"V{y}Z",'var(--lf1)',opacity='.55')
def foot():
    """2560 wide, seen through a window of fixed height, so a wide screen shows more garden, never a cropped top."""
    k='f'; W,H,y,c=2560,300,236,1280
    far=''.join(C(x,y-26-(x*7)%23,46+(x*3)%26,'var(--far)') for x in range(20,W,86))+R(0,y-34,W,40,'var(--far)')
    o=far+''.join(hedge(c+x,w,y+6,30) for x,w in ((-1240,260),(-700,220),(-250,150),(330,240),(860,260)))+R(0,y,W,H-y,'var(--grass)')+P(f"M0 {y+30}Q{c} {y+8} {W} {y+30}V{H}H0Z",'var(--path)')
    o+=''.join(tree(c+x,y+12,s,i%3) for i,(x,s) in enumerate(((-1120,.62),(-610,.66),(-196,.52),(470,.64),(1010,.6))))
    o+=bench(c+92,y+20,.56)+g(c+66,y+20,seated('mother','#8f7cc8','#6f5da8',OX,OX2,NEW[2]),.56)+g(c+128,y+20,seated('boy','#3f8f8a','#2c6d69','#46587f','#34436a',None),.5,flip=True)
    o+=bench(c-430,y+20,.56)+g(c-440,y+20,seated('gran','#e9e4d8','#c3baa7','#5a4a94','#443773',OLD[1]),.56)+bench(c+760,y+20,.56)+g(c+746,y+20,seated('curl','#e0a22e','#b97f1c','#5a4a94','#443773',NEW[0],skin=(DEEP,DEEP2)),.56)
    return f'<svg class="garden" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">{defs(k)}{o}{R(0,y+46,W,30,"var(--foot)")}{R(0,y+42,W,6,"var(--stone)")}</svg>'

# ================================================================== Terms and Privacy: picture files, so their colors are fixed
def strip(k,b): return f'<svg viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice">{defs(k)}{R(0,0,1200,420,"var(--wall)")}{R(0,330,1200,90,"var(--fl1)")}{R(0,324,1200,9,"var(--trim2)")}{b}</svg>'
def st_terms():
    "the catalog, where anyone can look a thing up"
    k='t'; return strip(k,window(140,40,168,226,k,0)+window(892,40,168,226,k,2)+drawers(420,352,8,5,43,34)+lamp(486,166,k,1)+flat(600,164,OLD[2],84,15,True)+flat(604,149,NEW[0],78,14)+bound(700,164,OLD[3],46,62,0,True)+bound(748,164,NEW[1],46,64,5)+pot(96,372,1.5,1,l=66)+pot(1106,374,1.4,3,l=68))
def st_privacy():
    "the curtains drawn, and a book closed with its ribbon"
    k='p'; W2=lambda x,f:g(x,30,P("M0 0H176C172 90 150 160 158 246H0Z",'var(--rug)')+L("M40 4C44 100 34 170 36 242M84 4C88 100 72 170 74 242M128 4C130 96 108 170 114 242",'var(--shade)',5),flip=f)
    return strip(k,window(516,40,168,226,k,1)+L("M330 26H870",'var(--brass)',9)+W2(360,False)+W2(840,True)+table(360,840,300,112,(396,784))+bound(600,316,NEW[0],116,150,0)+R(536,234,122,12,'#c8576b')+g(600,240,P("M0 0C-26 -22 -34 0 0 2C34 0 26 -22 0 0Z",'#c8576b')+L("M-2 2L-14 26M2 2L14 26",'#c8576b',7))+lamp(456,312,k,1)+pot(752,316,.9,2,l=52)+pot(110,376,1.5,1,l=66)+pot(1092,376,1.4,3,l=68))
def still(s,hour):
    v=LOOK[hour]; s=re.sub(r'var\(--([\w-]+)\)',lambda m:v[m[1]],s)
    s=s.replace('class="lit"',f'opacity="{v["lamp"]}"').replace('class="stars"',f'opacity="{v["star"]}"').replace('class="beam"',f'opacity="{v["beam"]}"')
    return re.sub(r' (class|style)="[^"]*"','',s).replace('<svg','<svg xmlns="http://www.w3.org/2000/svg"',1)+'\n'
def css_vars(hour): return ';'.join(f'--{a}:{b}' for a,b in LOOK[hour].items())+';'
def files(): return {f'art/{a}-{h}.svg':still(f(),h) for a,f in (('terms',st_terms),('privacy',st_privacy)) for h in LOOK}
if __name__=='__main__':
    root=os.path.dirname(HERE); os.makedirs(os.path.join(root,'art'),exist_ok=True)
    for p,t in files().items(): open(os.path.join(root,p),'w').write(t)
    print(sum(map(len,(scene(),foot(),*(f() for f in SPOT.values()))))//1024,'KB in the page')
