from PIL import Image
import random
W,H=72,114
img={}                      # (x,y)->hex
def inside(p,x,y):
    c=False
    for i in range(len(p)):
        (a,b),(d,e)=p[i],p[(i+1)%len(p)]
        if (b>y)!=(e>y) and x<a+(y-b)/(e-b)*(d-a): c=not c
    return c
def pts(s): return [tuple(map(float,q.split(','))) for q in s.split()]
def shape(s,fill,line=None):
    p=pts(s); m={(x,y) for y in range(H) for x in range(W) if inside(p,x+.5,y+.5)}
    if line:
        for x,y in m:
            for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if n not in m: img[n]=line
    for q in m: img[q]=fill
    return m
def patch(s,c,clip=None):     # a cluster of tone, kept inside what is already painted
    p=pts(s)
    for y in range(H):
        for x in range(W):
            if inside(p,x+.5,y+.5) and (x,y) in (clip if clip is not None else img): img[(x,y)]=c
def px(c,*q):
    for s in q:
        for t in s.split(): x,y=map(int,t.split(',')); img[(x,y)]=c

HO,H0,H1,H2,H3='#1d1214','#2b1b1b','#3a2524','#523430','#6e473c'
SO,S0,S1,S2='#8a4a35','#c97f57','#e3a074','#efb78c'
WO,W0,W1,W2='#8f877f','#c9c0b4','#e4ddd1','#f6f2e9'
JO,J0,J1,J2,J3='#283349','#3b4c69','#506889','#6784a4','#88a2bc'
PO,P0,P1,P2='#84454f','#bb7179','#da969b','#ecb6b6'


import math, io, base64, json
def rgb(c):
    if len(c)==4: c='#'+''.join(h*2 for h in c[1:])
    return [int(c[i:i+2],16) for i in (1,3,5)]
def mul(c,f): return '#%02x%02x%02x'%tuple(max(0,min(255,int(v*f))) for v in rgb(c))
def ramp(c): return mul(c,.52),mul(c,.72),mul(c,.86),c,mul(c,1.04 if sum(rgb(c))>500 else 1.18)   # outline, fold, shade, base, light
def limb(j,w,fill,line):
    L,R=[],[]
    for i,(x,y) in enumerate(j):
        a=j[max(0,i-1)];b=j[min(len(j)-1,i+1)]
        dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1
        L.append((x-dy/n*w[i],y+dx/n*w[i]));R.append((x+dy/n*w[i],y-dx/n*w[i]))
    return shape(' '.join(f'{x:.1f},{y:.1f}' for x,y in L+R[::-1]),fill,line)
def mix(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def hand(x,y,flip=1):
    shape(' '.join(f'{x+flip*a},{y+b}' for a,b in [(-2,-3),(2,-3),(3,-1),(3,2),(1,4),(-2,3),(-3,0)]),S1,SO)
    px(S0,f'{x},{y+1} {x+1},{y+1} {x},{y+3}'); px(S2,f'{x-1},{y-2} {x},{y-2}')
def rect(x,y,w,h,fill,line=None): return shape(f'{x},{y} {x+w},{y} {x+w},{y+h} {x},{y+h}',fill,line)
BACK_SRC='# ---- hair, back mass: uneven waves, heavier on her weight side\nshape("33,5 39,4 44,6 48,10 49,15 51,19 50,24 53,29 52,34 55,39 53,44 56,48 52,52 53,55 48,54 46,50 43,47 29,47 27,51 23,53 24,49 20,47 22,42 19,39 22,34 21,29 24,25 23,19 25,12 29,7",H1,HO)\npatch("45,26 50,31 49,36 52,41 50,46 52,50 48,49 47,42 44,38",H0)\npatch("23,30 26,32 25,39 28,44 26,49 24,45 22,40 24,36",H0)\npx(H2,"23,36 23,37 24,38 22,43 23,44 23,45 25,49 51,38 52,39 53,43 53,44 51,47 50,51 49,31 50,32 50,33")\n\n'
LEGS_SRC='# ---- jeans: hips tilted, one knee bent out, slight flare\nlegs=shape("29,56 36,55 44,57 46,63 47,70 46,76 48,81 50,89 52,96 53,103 47,105 45,101 43,93 40,85 39,79 38,72 37,68 36,73 34,81 33,86 31,93 30,99 29,105 22,104 23,98 24,91 26,84 26,79 27,73 27,65",J2,JO)\npatch("37,58 39,66 38,70 40,76 41,84 44,92 46,103 48,104 46,96 44,86 42,78 41,68 40,60",J1,legs)\npatch("44,58 46,64 47,71 46,77 49,85 52,102 50,103 48,90 44,79 45,70 43,62",J1,legs)\npatch("34,62 36,66 35,73 33,81 31,90 29,103 27,103 28,94 31,83 32,76 33,69",J1,legs)\npatch("29,66 31,64 31,72 29,79 28,77 29,73",J3,legs)\npatch("41,66 43,68 44,73 43,76 42,72",J3,legs)\npatch("26,88 28,86 27,93 26,99 25,97",J3,legs)\npatch("47,90 48,92 50,99 49,101 48,96",J3,legs)\n# knees, crotch creases, ankle stacking\npx(J0,"28,81 29,82 30,82 31,81 27,83 28,84 43,80 44,81 45,81 46,80 45,83 46,84 37,66 36,67 35,67 34,68 33,68 39,66 40,67 41,68 23,100 24,101 25,101 27,100 23,102 46,99 47,100 49,100 51,99 49,102")\npx(J3,"28,80 29,80 30,81 43,79 44,79 45,80 24,99 25,99 48,99 49,99 30,65 30,66 30,67")\npx(J0,"29,59 30,60 31,61 32,61 42,60 43,61 41,62 37,58 37,59 37,60 37,61 37,62 37,63 37,64")\n\n'
SHOES_SRC='# ---- sneakers\nshape("22,104 29,104 29,107 27,109 19,109 18,107 20,105",W2,WO); px(W0,"19,108 20,108 21,108 22,108 23,108 24,108 25,108 26,108 27,108 28,106"); px(PO,"23,105 25,105 24,106")\nshape("47,104 53,103 55,105 58,106 57,108 49,109 47,107",W2,WO); px(W0,"49,108 50,108 51,108 52,108 53,108 54,108 55,108 56,107"); px(PO,"50,104 52,104 51,105")\n\n'
NECK_SRC='# ---- neck\nshape("34,27 40,27 40,33 43,35 37,40 32,35 34,33",S1,SO); patch("34,29 40,28 40,31 37,32 34,31",S0)\n\n'
ORIG_SRC='# ---- raised arm (skin forearm, sleeve pushed to the elbow)\nshape("54,41 58,39 60,34 61,27 62,24 65,24 65,29 64,36 62,42 59,46 55,46",S1,SO)\npatch("61,33 64,29 63,37 61,42 57,46 56,44 60,40",S0)\n# ---- shirt body: untucked, pulled by the strap, uneven hem\nshirt=shape("32,34 34,33 37,39 41,33 45,35 48,37 47,42 45,46 44,51 46,56 47,60 43,59 40,61 36,59 32,60 27,58 29,52 30,48 28,43 27,37",W2,WO)\npatch("45,37 48,38 45,45 43,51 46,58 43,58 41,52 43,44",W1,shirt)\npatch("28,40 31,43 30,48 32,50 29,56 28,57 30,50 29,45",W1,shirt)\npatch("33,52 38,50 42,47 40,51 35,54 30,55",W1,shirt)\npatch("34,57 36,59 33,59",W1,shirt); patch("42,55 45,57 43,58",W0,shirt)\npx(W0,"31,45 32,46 33,46 34,47 30,54 31,54 32,53 40,49 41,48 42,47 36,58 35,57 29,57 46,59 45,40 44,41")\n# sleeves: left soft puff to the elbow, right bunched up the raised arm\nls=shape("28,36 32,36 30,41 27,47 24,52 25,55 20,56 17,52 19,48 22,42 24,38",W2,WO)\npatch("30,39 28,46 25,51 24,55 21,55 24,50 26,44",W1,ls); px(W0,"21,51 22,52 23,52 20,53 27,41 26,42 26,43")\nrs=shape("45,35 49,37 52,39 55,39 59,42 58,45 60,47 56,49 51,48 47,45 45,41",W2,WO)\npatch("46,42 50,45 55,46 59,46 56,48 51,47 47,44",W1,rs); px(W0,"53,42 54,43 55,43 56,44 49,40 50,41 58,44")\n# forearm and hand coming back to the strap\nshape("18,54 23,53 27,52 33,48 35,50 30,55 24,58 20,58",S1,SO); patch("20,56 26,55 33,50 34,51 29,55 23,58",S0)\n# collar, placket, buttons, eyelet flowers\nshape("32,33 34,32 37,39 34,42 30,37",W2,WO); shape("40,32 43,33 45,38 40,42 37,39",W2,WO)\npx(W0,"37,41 37,42 37,44 37,45 37,46 37,48 37,49 37,51 37,52 37,53 37,55 37,56 37,57")\npx(WO,"38,43 38,47 38,50 38,54")\nfor x,y in [(33,45),(42,44),(34,55),(41,54),(31,39),(44,38),(22,47),(52,43)]:\n    px(W0,f"{x},{y-1} {x},{y+1} {x-1},{y} {x+1},{y}"); px(WO,f"{x},{y}")\npx(S0,"36,37 38,37"); px(\'#d9a93f\',"35,36 36,38 37,39 38,38 39,36")\n# strap: sags over the body, then a slouchy bag\nstrap="44,34 46,35 42,42 38,48 33,54 30,60 28,63 26,62 28,58 31,53 36,46 40,40"\nshape(strap,P1,PO); px(P2,"43,37 42,39 40,42 39,44 37,46 35,49 33,52 31,55 30,57")\nbag=shape("22,61 26,60 31,62 34,64 34,69 32,73 28,74 22,73 19,70 19,65",P1,PO)\npatch("20,70 25,71 31,70 33,66 32,72 28,73 23,72",P0,bag); patch("21,63 25,61 30,63 27,64 22,65",P2,bag)\npx(PO,"21,66 22,66 23,67 24,67 25,67 26,67 27,67 28,66 29,66 30,65 31,65"); px(\'#e8c25a\',"26,68 26,69"); px(P2,"21,68 22,69 29,68")\n# hands\nshape("31,46 34,45 36,46 37,48 36,51 33,52 31,50",S1,SO); px(S0,"34,48 35,48 34,50 35,50 32,50"); px(S2,"32,47 33,47")\nshape("60,24 62,23 66,23 67,25 67,28 65,30 61,30 60,27",S1,SO)\nshape("60,15 62,15 63,19 64,24 61,24",S1,SO)\nshape("68,16 70,17 68,21 67,24 64,24 66,20",S1,SO)\npatch("61,23 66,23 66,25 61,25",S1)\npx(S2,"61,16 61,17 61,18 68,17 68,18 67,19")\npx(SO,"61,26 62,26 63,27 64,26 65,27"); px(S0,"66,27 65,28 64,29 62,27 63,28"); px(S1,"62,30 63,30 64,30"); px(S1,"61,29 65,29")\n\n'
FACE_SRC='# ---- face: soft jaw, a little off centre\nface=shape("31,13 36,11 42,12 45,15 46,20 45,24 43,27 40,29 37,30 34,29 31,26 29,22 29,17",S1,SO)\npatch("43,15 46,19 45,24 42,27 38,30 37,29 41,26 43,22 44,18",S0,face)\npx(S2,"33,13 34,13 35,13 36,14 33,14 32,23 33,23 37,21")\npx(S0,"38,22 38,23 37,23"); px(\'#dc8b7c\',"31,23 32,24 42,23 43,23")\npx(\'#9c4048\',"34,25 35,26 36,26 37,26 38,26 39,26 40,25"); px(\'#f8efe6\',"35,25 36,25 37,25 38,25 39,25"); px(\'#c96a68\',"36,27 37,27 38,27")\n'
SHADE_SRC='# ---- big hexagon sunglasses\nF,L1,L2,GL=\'#17121a\',\'#3f3148\',\'#5a4766\',\'#b7a3c0\'\nfor p in ["30,15 35,15 37,17 37,19 35,21 31,21 29,19 29,17","39,15 44,15 46,17 45,20 43,21 40,21 38,19 38,17"]:\n    m=shape(p,L1,F); patch("28,14 48,14 48,17 28,17",L2,m)\npx(F,"37,17 38,17"); px(GL,"31,18 32,17 33,16 40,18 41,17 42,16"); px(F,"28,17 47,17")\npx(\'#f0cd6a\',"29,23 29,24 45,24 45,25"); px(\'#c8933a\',"30,24 44,25")\n'
FRONT_SRC='# ---- front hair: side-swept parting, loose ragged waves\nhl=shape("36,8 31,8 27,11 25,16 25,21 23,25 25,29 22,33 24,36 21,40 25,41 24,45 29,42 28,38 31,35 29,31 30,27 28,23 29,18 30,15 33,12 37,10",H1,HO)\nhr=shape("36,8 42,8 46,11 49,16 48,21 51,25 49,29 52,33 49,37 52,41 49,45 50,48 45,44 46,40 43,36 46,32 44,28 46,24 46,19 45,15 41,12 37,10",H1,HO)\npatch("26,22 29,24 28,31 30,34 26,38 27,33 25,29",H0,hl); patch("46,22 49,27 47,31 50,36 48,42 46,39 48,35 45,30 47,26",H0,hr)\npx(H2,"31,9 30,10 29,10 28,11 27,13 26,15 26,16 26,19 26,20 24,26 24,27 25,31 24,33 23,34 23,39 40,9 41,9 43,10 44,11 45,12 47,15 47,18 48,23 49,26 50,32 49,34 50,40 48,44")\npx(H3,"32,9 31,10 28,13 27,15 25,27 25,28 42,10 44,12 47,16 47,17 49,33")\npx(H2,"34,7 35,7 36,6 39,6 40,6"); px(H1,"21,44 22,45 54,50 55,51 50,54 26,53 19,36 57,45"); px(S0,"37,10 36,10")\n\n'
NOTES_SRC="# ---- music notes\ndef note(x,y,c,d):\n    for t in [(0,0),(0,1),(0,2),(0,3),(0,4),(0,5),(1,0),(2,1),(2,2),(-1,4),(-2,4),(-1,5),(-2,5),(-1,6)]:\n        img[(x+t[0],y+t[1])]=c\n    img[(x-2,y+5)]=d; img[(x-1,y+6)]=d\nnote(12,17,'#d9a43a','#a97a26'); note(62,3,'#c2536f','#8f3550'); note(11,76,'#4a3f86','#31295e')\n\n"

def leg_art(k):
    global img
    C={0:'#e6dfcd',1:'#302e37',3:'#66849f',4:'#7f9ab5',6:'#3d3d47'}[k]
    narrow={0:(2.5,4),1:(5,4.5),3:(5,5),4:(3,2),6:(0,1)}[k]
    wide={0:2.5,1:1,3:0,4:0,6:0}[k]
    keep=img; img={}
    exec(LEGS_SRC,globals()); exec(SHOES_SRC,globals())
    art,img=img,keep
    r=ramp(C); tones=dict(zip([JO,J0,J1,J2,J3],r))
    sh={0:'#b98f66',1:'#4d3b36',3:'#ece7dc',4:'#8a4f3a',6:'#d9a53c'}[k]
    s=ramp(sh); tones.update({W2:s[3],W0:s[2],WO:s[0],PO:s[1]})
    for (x,y),c in art.items():
        t=max(0,min(1,(y-66)/34))
        side=1 if x<37 else -1
        d=side*narrow[0 if side>0 else 1]*t
        if wide and y<104: d-=side*wide*t*(1 if abs(x-37)>6 else 0)
        nx=math.floor(x+d+.5); c2=tones.get(c,c)
        img[(nx,y)]=c2
        if wide and y<104 and abs(x-37)>6:        # close the gap left by the flare
            for e in range(1,int(wide*t)+1): img.setdefault((nx+side*e,y),c2)

def mend():
    for y in range(58,104):
        for x in range(20,55):
            if (x,y) not in img and (x-1,y) in img and ((x+1,y) in img or (x+2,y) in img):
                img[(x,y)]=img[(x-1,y)]

def skirt():
    for j in ([(33,84),(32,95),(31,103)],[(41,84),(43,93),(46,101)]): limb(j,[3.2,2.6,1.6],S1,SO)
    for x,y in [(30,105),(47,103)]:
        shape(f'{x-3},{y-2} {x+2},{y-2} {x+4},{y+1} {x+2},{y+3} {x-4},{y+2}','#4a342e','#1f1412')
    O,F,Sd,B,L=ramp('#34313b')
    m=shape('30,57 44,58 47,64 49,73 52,88 46,87 41,90 34,88 28,90 22,86 26,72 28,64',B,O)
    patch('31,62 33,62 29,87 26,87',Sd,m); patch('41,61 43,62 49,86 45,86',Sd,m); patch('36,64 38,66 37,88 35,88',L,m)

def body(k):
    C={0:'#697563',1:'#34323b',2:'#34313b',3:'#453d87',4:'#57332f',6:'#ebe8e1'}[k]
    O,F,Sd,B,L=ramp(C)
    if k==6: O,F,Sd,B,L=WO,W0,W1,W2,'#ffffff'
    m=shape("32,34 34,33 37,36 41,33 45,35 48,37 47,42 45,46 44,51 46,56 47,60 43,59 40,61 36,59 32,60 27,58 29,52 30,48 28,43 27,37",B,O)
    for p in ["45,37 48,38 45,45 43,51 46,58 43,58 41,52 43,44","28,40 31,43 30,48 32,50 29,56 28,57 30,50 29,45","33,54 38,52 42,49 40,53 35,56 30,57"]: patch(p,Sd,m)
    V="33,33 41,33 37,41"
    if k==0:
        shape(V,S1,SO)
        px(F,'31,40 32,42 33,43 34,44 35,45 36,45 37,46 38,45 39,45 40,44 41,43 42,42 43,40 32,46 33,48 35,49 37,50 39,49 41,47 42,46')
        px(L,'33,42 35,44 37,45 39,44 41,42 34,47 36,49 38,49 40,47')
    if k==1:
        shape("33,33 41,33 39,36 35,36",S1,SO)
        for y in range(38,58,4):
            for x in range(31+(y//4%2)*2,45,5):
                for d in [(0,0),(1,1),(-1,1),(0,2)]:
                    if (x+d[0],y+d[1]) in m: img[(x+d[0],y+d[1])]=L
    if k==2:
        shape("32,33 42,33 37,46",S1,SO); line='#d8d4cc'
        px(line,'32,34 33,36 33,37 34,39 35,41 36,43 37,45 37,46 38,48 39,50 42,34 41,36 41,37 40,39 39,41 38,43 36,48 35,50 34,52')
        for x in range(29,46): img[(x,55)]=O; img[(x,56)]=F
    if k==3:
        shape("33,33 41,33 37,39",S1,SO)
        for p in ["32,32 35,33 37,40 33,41 30,36","42,32 39,33 37,40 41,41 44,36"]: shape(p,Sd,O)
        px('#f1eee6','31,37 32,38 33,39 34,40 35,40 43,37 42,38 41,39 40,40 39,40')
        for y in range(40,56): img[(37,y)]='#f1eee6'
        px(O,'38,43 38,47 38,51')
    if k==4:
        shape("33,33 41,33 40,35 37,36 34,35",S1,SO)
        for x in (31,34,41,44):
            for y in range(38,58):
                p=(x+(y//2)%2,y)
                if p in m: img[p]=L if y%2 else Sd
        for y in range(37,59): img[(37,y)]=F
        px('#d3ad8c','38,39 38,44 38,49 38,54')
    if k==6:
        shape("33,33 41,33 39,36 37,37 35,36",S1,SO); px(W0,'33,35 34,36 35,37 36,38 37,38 38,38 39,37 40,36 41,35')
        for x in (32,35,39,42):
            for y in range(41,57,1):
                if (x,y) in m and (y+x)%5: img[(x,y)]=W1
    if k<3:
        g='#d9a93f' if k==2 else '#dfe3e8'
        px(g,'34,34 35,36 36,38 37,39 38,38 39,36 40,34 37,40 37,41')

# joints: shoulder, elbow, hand (screen left, screen right)
ARMS={0:([(31,38),(21,48),(29,57)],[(45,38),(50,52),(51,65)]),
      1:([(31,38),(25,53),(35,63)],[(45,38),(50,53),(40,63)]),
      2:([(31,38),(20,48),(29,55)],[(45,38),(55,48),(46,55)]),
      3:([(31,38),(25,52),(24,65)],[(45,38),(50,52),(52,64)]),
      4:([(31,38),(24,52),(25,65)],[(45,39),(56,47),(57,34)]),
      6:([(31,39),(19,45),(20,34)],[(45,39),(57,44),(55,33)])}
SLEEVE={0:0,1:1,2:1.3,3:1,4:1.9,6:1}
def sleeve_cols(k):
    r=ramp({0:'#697563',1:'#34323b',2:'#34313b',3:'#453d87',4:'#57332f',6:'#ebe8e1'}[k])
    return (WO,W1,W2) if k==6 else (r[0],r[2],r[3])
def upper(k):
    O,Sd,B=sleeve_cols(k); n=SLEEVE[k]
    for s,e,h in ARMS[k]:
        s=mix(s,e,.14)
        limb([s,mix(s,e,.55),e],[2.8,2.6,2.1],S1,SO)
        if n: 
            t=min(1,n); end=mix(s,e,t*.95 if n==1 else t)
            m=limb([s,mix(s,end,.5),end],[3.6,3.7,2.8],B,O); limb([mix(s,end,.35),mix(s,end,.9)],[1,1],Sd,None)
def fore(k):
    O,Sd,B=sleeve_cols(k); n=SLEEVE[k]
    for i,(s,e,h) in enumerate(ARMS[k]):
        limb([e,mix(e,h,.35),h],[2.2,2.4,1.5],S1,SO); limb([mix(e,h,.15),mix(e,h,.7)],[.7,.6],S0,None)
        if n>1:
            limb([e,mix(e,h,min(.8,n-1))],[3,2.3],B,O)
        if k==2: limb([mix(e,h,.2),mix(e,h,.34)],[2.6,2.5],'#d8d4cc',None)
        if k in (1,4): pass

def props(k):
    L,R=[a[2] for a in ARMS[k]]
    if k==0:
        shape('22,52 30,51 32,64 24,65','#c4527a','#5b2a3f'); patch('22,52 30,51 30,54 22,55','#de7896'); patch('25,57 30,57 30,61 25,61','#f6e9d8'); px('#5b2a3f','26,59 27,59 28,59')
    if k==1:
        shape('26,49 49,46 50,60 28,63','#b7bbc4','#43464f'); patch('27,50 48,47 48,50 27,53','#d6d9df'); patch('28,59 49,56 49,60 29,62','#9fa3ad'); rect(37,53,3,3,'#80848f')
    if k==2:
        shape('53,54 61,55 60,70 52,69','#e6ddc9','#7d6d55'); px('#c6b99f','54,59 55,59 56,59 57,60 58,60 59,60'); limb([(46,37),(55,55)],[.8,.8],'#d9ceb6',None)
        shape('40,45 51,43 53,59 42,61','#a9744f','#3b2a20'); shape('41,47 50,45 51,57 43,59','#fbf8f0'); rect(44,43,4,3,'#c9cdd2','#555')
        for y in (49,52,55): px('#9a948a',' '.join(f'{x},{y}' for x in range(43,49)))
    if k==3:
        shape('23,44 37,48 51,44 50,59 37,63 24,59','#2f6f62','#163430')
        shape('25,43 36,47 36,59 26,55','#fbf6ea','#a59d8e'); shape('38,47 49,43 48,55 38,59','#fbf6ea','#a59d8e')
        for y in (48,51,54): px('#a59d8e',' '.join(f'{x},{y+(x-28)//4}' for x in range(28,34))+' '+' '.join(f'{x},{y+(46-x)//4}' for x in range(40,46)))
    if k==4:
        limb([(25,30),(26,38)],[.5,.5],'#f4f4f4','#9aa')
        shape('21,37 31,37 29,50 23,50','#c4713a','#6b3a20'); rect(20,35,12,2,'#e8eef2','#8b9aa5'); px('#f4c35a','23,40 24,40 27,45 28,45'); px('#e8975a','23,42 23,43 23,44')
        shape('46,32 53,31 55,45 48,46','#eeb4bb','#7a4a52'); rect(48,34,3,3,'#2b262b')

def thumbs(k):
    for (x,y),f in zip([a[2] for a in ARMS[k]],(1,-1)):
        limb([(x+f,y-2),(x+f,y-8)],[1.4,1.2],S1,SO); hand(x,y,f)

def clear_glasses(k,blink):
    frame='#8a5530' if k<2 else '#27233c'
    for i,x in enumerate((30,39)):
        if blink or (k==6 and i==1): px(HO,' '.join(f'{x+a},19' for a in range(1,5)))
        else:
            px(HO,f'{x+1},17 {x+2},17 {x+3},17 {x+4},17')
            px('#f7ece2',f'{x+1},18 {x+4},18 {x+1},19 {x+4},19'); px('#3a2018',f'{x+2},18 {x+3},18 {x+2},19 {x+3},19'); px('#ffffff',f'{x+2},18')
        px(frame,' '.join([f'{x+a},15' for a in range(0,7)]+[f'{x},{y}' for y in (16,17,18,19,20)]+[f'{x+6},{y}' for y in (16,17,18,19,20)]+[f'{x+a},21' for a in range(1,6)]))
        if k>=2: px(frame,f'{x-1},14 {x},14' if i==0 else f'{x+6},14 {x+7},14')
    px(frame,'37,17 38,17 29,17 46,17')
    px(HO,'31,13 32,12 33,12 34,13 40,13 41,12 42,12 43,13')
    px('#f0cd6a','29,23 29,24 45,24 45,25')

def cap():
    O,F,Sd,B,L=ramp('#33323a')
    m=shape('28,9 32,5 39,4 45,6 49,10 49,14 45,13 43,9 31,9 29,13 26,14 26,11',B,O)
    patch('28,10 33,6 40,5 34,8',L,m); patch('44,7 49,11 48,13 45,10',Sd,m)
    rect(33,9,9,2,Sd,O); rect(41,6,3,3,'#c9cdd2','#55585e')

def tongue():
    px('#6d2630','35,25 36,25 37,25 38,25 39,25 35,26 39,26'); px('#f8efe6','35,24 36,24 37,24 38,24 39,24'); px('#e2707a','36,26 37,26 38,26 36,27 37,27 38,27'); px('#a94854','37,26')

def character(k,blink=False):
    global img
    img={}
    exec(BACK_SRC,globals())
    if k==5:
        for src in (LEGS_SRC,SHOES_SRC,NECK_SRC,ORIG_SRC,FACE_SRC,SHADE_SRC,FRONT_SRC,NOTES_SRC): exec(src,globals())
    else:
        if k==2: skirt()
        else:
            leg_art(k)
            if k in (0,1): mend()
        exec(NECK_SRC,globals()); body(k)
        exec(FACE_SRC,globals()); clear_glasses(k,blink)
        if k==6: tongue()
        exec(FRONT_SRC,globals())
        if k==6: cap()
        upper(k); fore(k)
        if k==6: limb([(44,35),(31,60)],[1.2,1.2],P1,PO); shape('24,58 33,59 34,67 30,70 24,69 22,63',P1,PO); patch('25,59 31,60 29,63 24,62',P2); thumbs(k)
        else:
            for i,(a) in enumerate(ARMS[k]):
                x,y=int(a[2][0]),int(a[2][1])
                hand(x,y,1 if i==0 else -1)
                if k==4 and i==1:
                    for dx,dy in ((-3,-6),(-1,-8),(1,-8),(3,-6)): limb([(x+dx*.5,y-2),(x+dx,y+dy)],[.9,.8],S1,SO)
                    hand(x,y,-1)
    if k in (0,1): holes()
    return grain()

def holes():
    seen=set()
    for y in range(58,106):
        for x in range(20,55):
            if (x,y) in img or (x,y) in seen: continue
            q=[(x,y)];reg=[];seen.add((x,y));edge=False
            while q:
                a,b=q.pop();reg.append((a,b))
                for n in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if not(0<=n[0]<W and 0<=n[1]<H): edge=True
                    elif n not in img and n not in seen: seen.add(n);q.append(n)
            if not edge and len(reg)<=14:
                for p in reg: img[p]=img.get((p[0],p[1]-1),img.get((p[0]-1,p[1])))

def grain():
    random.seed(7)
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    for y in range(H):
        for x in range(W):
            c=img.get((x,y))
            if c:
                r,g,b=rgb(c)
                d=random.choice([-7,-3,0,0,0,0,3,6]) if (y>33 or y<14) else random.choice([0,0,0,0,-3,3])
                out.putpixel((x,y),(max(0,min(255,r+d)),max(0,min(255,g+d)),max(0,min(255,b+d)),255))
    return out

def uri(im):
    b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
sprites=[character(k) for k in range(7)]
shut=[character(k,True) for k in range(7)]
json.dump([[uri(a),uri(b)] for a,b in zip(sprites,shut)],open('sprites.json','w'))
S=6
sheet=Image.new('RGB',(W*S*4,H*S*2),(236,235,232))
for k,a in enumerate(sprites):
    big=a.resize((W*S,H*S),Image.NEAREST); sheet.paste(big,((k%4)*W*S,(k//4)*H*S),big)
sheet.save('sheet.png')
