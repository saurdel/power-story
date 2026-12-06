from svg import *
import json
m=json.load(open("model.json"))
W,H=1500,1010
s=S(W,H)
s.text(40,56,"Return on investment: cumulative net cash over five years",27,INK,800)
s.text(40,84,f"Upfront spend ${m['net_capex']/1e6:.2f}M net of the consumer gear Cindershore no longer has to buy. Annual running cost ${m['net_opex']/1e6:.2f}M net of what it pays today.",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
L,R,T,B=130,1180,160,740
sc=m["scenarios"]
allv=[v for k in sc for v in sc[k]["cum"]]
lo,hi=-2.5e6,5.5e6
Y=lambda v:B-(v-lo)/(hi-lo)*(B-T); X=lambda i:L+i*(R-L)/5
for v in range(-2,6):
    y=Y(v*1e6); s.line(L,y,R,y,"#E7E1D6" if v else INK,1 if v else 1.8)
    s.text(L-12,y+4,f"{'-' if v<0 else ''}${abs(v)}M",12,ASH,500,"end")
for i in range(6):
    s.text(X(i),B+60-2,"Start" if i==0 else f"Year {i}",12.5,INK,600,"middle")
style={"Conservative (70% of benefits)":(ASH,"6 5","Conservative: 70% of benefits"),"Base":(EMBER,None,"Base case"),"Optimistic (130%)":(SEA,None,"Optimistic: 130%")}
for k,(c,d,lab) in style.items():
    cum=sc[k]["cum"]
    pts=" L".join(f"{X(i)},{Y(v)}" for i,v in enumerate(cum))
    s.path("M"+pts,c,3.4 if k=="Base" else 2.4,dash=d)
    for i,v in enumerate(cum): s.circle(X(i),Y(v),4.5,c,PAPER,2)
    pb=sc[k]["payback"]
    s.text(R+16,Y(cum[-1])+4,lab,13,INK,700)
    s.text(R+16,Y(cum[-1])+22,(f"payback {pb:.1f} yr, NPV {'-' if sc[k]['npv']<0 else '+'}${abs(sc[k]['npv'])/1e6:.2f}M" if pb else "no payback in 5 yr"),12,ASH,500)
    if pb:
        i=int(pb); frac=pb-i
        xv=X(i+frac); s.circle(xv,Y(0),8,PAPER,c,3)
s.text(L,B+92,"Open circles mark break-even. Benefits ramp 60% in year 1, 90% in year 2, full from year 3 (+3% a year after). NPV at 8%.",12,ASH)
s.rect(L,B+112,940,34,EMBER_T,EMBER,1.2,3)
s.text(L+14,B+134,"Break-even sits near 68% of the base benefits. Below that, the project doesn't pay back inside five years. We say so on purpose.",12.5,INK,700)
s.titleblock("N-13","ROI scenarios")
s.save("../diagrams/13-roi-scenarios.svg")
