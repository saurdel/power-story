"""Tiny SVG drawing kit. House style: engineering drawing set (paper, ink, ember, sea) with title blocks."""
from xml.sax.saxutils import escape
PAPER="#FBF8F3"; INK="#1F2326"; EMBER="#D9531E"; SEA="#1F7A80"; ASH="#7B8186"; RULE="#CFC8BD"
GOLD="#B98122"; SAND="#EFE7DA"; EMBER_T="#F8E1D5"; SEA_T="#D8EBEC"; GOLD_T="#F4E6C8"; WHITE="#FFFFFF"; INK_T="#E4E1DB"
FONT="Inter, 'Segoe UI', Arial, sans-serif"

class S:
    def __init__(s,w,h,bg=PAPER):
        s.w,s.h=w,h; s.o=[]
        s.o.append(f'<rect width="{w}" height="{h}" fill="{bg}"/>')
    def rect(s,x,y,w,h,fill="none",stroke=INK,sw=1.5,rx=3,dash=None,op=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        o=f' opacity="{op}"' if op else ''
        st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}{d}{o}/>')
    def text(s,x,y,t,size=14,fill=INK,weight=400,anchor="start",italic=False,ls=1.28,family=None,spacing=None):
        lines=str(t).split("\n"); fam=family or FONT
        it=' font-style="italic"' if italic else ''
        sp=f' letter-spacing="{spacing}"' if spacing else ''
        for i,l in enumerate(lines):
            s.o.append(f'<text x="{x}" y="{y+i*size*ls:.1f}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{it}{sp}>{escape(l)}</text>')
    def line(s,x1,y1,x2,y2,stroke=INK,sw=1.5,dash=None,arrow=None):
        d=f' stroke-dasharray="{dash}"' if dash else ''
        m=''
        if arrow in("end","both"): m+=' marker-end="url(#a)"'
        if arrow=="both": m+=' marker-start="url(#as)"'
        s.o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}{m}/>')
    def path(s,d,stroke=INK,sw=1.5,fill="none",dash=None,arrow=None):
        da=f' stroke-dasharray="{dash}"' if dash else ''
        m=' marker-end="url(#a)"' if arrow else ''
        s.o.append(f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"{da}{m} stroke-linejoin="round"/>')
    def poly(s,pts,fill="none",stroke=INK,sw=1.5):
        p=" ".join(f"{x},{y}" for x,y in pts)
        s.o.append(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    def circle(s,x,y,r,fill="none",stroke=INK,sw=1.5):
        s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def box(s,x,y,w,h,title,sub=None,fill=WHITE,stroke=INK,tc=INK,ts=15,ss=12,sw=1.5,rx=4,dash=None,tw=600):
        s.rect(x,y,w,h,fill,stroke,sw,rx,dash)
        n=title.count("\n")+1
        sn=(sub.count("\n")+1) if sub else 0
        tot=n*ts*1.28+(sn*ss*1.3+4 if sub else 0)
        y0=y+(h-tot)/2+ts*0.95
        s.text(x+w/2,y0,title,ts,tc,tw,"middle")
        if sub: s.text(x+w/2,y0+n*ts*1.28+ss*0.35+4,sub,ss,ASH if tc==INK else tc,400,"middle",ls=1.3)
    def pill(s,x,y,w,h,t,fill=EMBER,tc=WHITE,size=12,weight=700):
        s.rect(x,y,w,h,fill,None,0,h/2)
        s.text(x+w/2,y+h/2+size*0.36,t,size,tc,weight,"middle")
    def switch(s,x,y,w=70,h=26,label=None,fill=WHITE,stroke=INK):
        s.rect(x,y,w,h,fill,stroke,1.5,3)
        for i in range(6):
            s.rect(x+8+i*((w-16)/6),y+h-10,7,5,stroke,None,0,1)
        if label: s.text(x+w/2,y+14,label,11,INK,600,"middle")
    def titleblock(s,sheet,title,rev="A",note=""):
        W,H=s.w,s.h; bw,bh=520,74; x=W-bw-24; y=H-bh-20
        s.rect(x,y,bw,bh,PAPER,INK,1.4,0)
        s.line(x,y+30,x+bw,y+30,INK,1); s.line(x+bw-130,y+30,x+bw-130,y+bh,INK,1); s.line(x+bw-210,y+30,x+bw-210,y+bh,INK,1)
        s.text(x+10,y+20,"CINDERSHORE ESPORTS & ENTERTAINMENT  |  NETWORK DESIGN SET",11.5,INK,700,spacing=0.4)
        s.text(x+10,y+51,title,14,INK,700)
        s.text(x+10,y+67,note or "Prepared by: [TEAM NAME]  |  Team ID: [ID]",10.5,ASH)
        s.text(x+bw-200,y+46,"SHEET",9,ASH,600); s.text(x+bw-200,y+64,sheet,16,EMBER,800)
        s.text(x+bw-120,y+46,"REV / SCALE",9,ASH,600); s.text(x+bw-120,y+64,f"{rev} / NTS",14,INK,700)
        # border
        s.rect(10,10,W-20,H-20,"none",INK,1.2,0)
    def save(s,path):
        defs=(f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
              f'<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker>'
              f'<marker id="as" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
              f'<path d="M10,0 L0,5 L10,10 z" fill="context-stroke"/></marker></defs>')
        open(path,"w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}">{defs}{"".join(s.o)}</svg>')

def seq(path,sheet,title,actors,msgs,W=1500,top=150,gap=62,notes_w=0,sub=None,H=None):
    """Sequence diagram. actors: [(name, subtitle, color)]. msgs: dicts:
       {'t':'msg','a':i,'b':j,'text':..,'dash':bool,'ms':'0.3 ms'}  |  {'t':'note','a':i,'b':j,'text':..,'fill':..}
       {'t':'sep','text':..}  (phase band) | {'t':'self','a':i,'text':..}"""
    n=len(actors); left=130; usable=W-left-130; step=usable/(n-1) if n>1 else 0
    xs=[left+i*step for i in range(n)]
    # compute height
    y=top+90; ys=[]
    for m in msgs:
        h={'msg':gap,'self':gap+8,'sep':gap-6,'note':gap+14}[m['t']]
        if m['t']=='note': h=gap+10+14*m['text'].count("\n")
        if m['t']=='msg' and '\n' in m['text']: h=gap+14*m['text'].count("\n")
        ys.append(y); y+=h
    Hh=H or int(y+130)
    s=S(W,Hh)
    s.text(40,52,title,26,INK,800)
    if sub: s.text(40,80,sub,14,ASH)
    s.line(40,96,W-40,96,EMBER,3)
    for (nm,st,col),x in zip(actors,xs):
        s.rect(x-80,top-26,160,56,col,INK,1.4,4)
        s.text(x,top-4,nm,14,WHITE if col in(INK,SEA,EMBER) else INK,700,"middle")
        if st: s.text(x,top+14,st,10.5,WHITE if col in(INK,SEA,EMBER) else ASH,400,"middle")
        s.line(x,top+30,x,Hh-110,RULE,1.4,dash="5 5")
    for m,y in zip(msgs,ys):
        if m['t']=='sep':
            s.rect(40,y-18,W-80,26,INK_T,None,0,3)
            s.text(54,y,m['text'],12.5,INK,700,spacing=0.6)
        elif m['t']=='msg':
            xa,xb=xs[m['a']],xs[m['b']]
            col=m.get('color',INK)
            s.line(xa,y,xb,y,col,1.8,dash="6 4" if m.get('dash') else None,arrow="end")
            mx=(xa+xb)/2
            s.text(mx,y-9-14*m['text'].count("\n")*1.28,m['text'],12.5,INK,500,"middle")
            if m.get('ms'):
                xr=max(xa,xb); 
                s.pill(xr+8 if xr+120<W else xr-90,y-11,78,20,m['ms'],EMBER if m.get('hot') else SEA,WHITE,10.5,700)
        elif m['t']=='self':
            x=xs[m['a']]
            s.path(f"M{x},{y} h34 v26 h-34",INK,1.8,arrow=True)
            s.text(x+44,y+14,m['text'],12.5,INK,500)
        elif m['t']=='note':
            xa,xb=xs[m['a']],xs[m['b']]
            mid=(xa+xb)/2; est=max(len(l) for l in m['text'].split("\n"))*12*0.54+50
            ww=max(abs(xb-xa)+120,est); x0=mid-ww/2
            if x0<30: x0=30
            if x0+ww>W-30: x0=W-30-ww
            hh=18+14*1.3*(m['text'].count("\n")+1)
            s.rect(x0,y-14,ww,hh,m.get('fill',GOLD_T),GOLD,1.2,3)
            s.text(x0+ww/2,y+3,m['text'],12,INK,500,"middle",ls=1.3)
    s.titleblock(sheet,title.split(':')[0])
    s.save(path)
