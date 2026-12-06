from svg import *
from datetime import date
W,H=1800,1060
s=S(W,H)
s.text(40,56,"Work plan: December 6, 2026 to the National Leadership Conference",27,INK,800)
s.text(40,84,"Work backwards from the national upload (April 1, 2027, 11:59 pm ET). State and regional deadlines are earlier. The orange diamond dates are assumptions until your advisor confirms them.",14)
s.line(40,100,W-40,100,EMBER,3)
d0=date(2026,12,6); d1=date(2027,5,31); L,R=330,1740
X=lambda d:L+(d-d0).days/(d1-d0).days*(R-L)
# month header
months=[date(2026,12,6),date(2027,1,1),date(2027,2,1),date(2027,3,1),date(2027,4,1),date(2027,5,1)]
names=["DEC","JAN","FEB","MAR","APR","MAY"]
for i,m in enumerate(months):
    x0=X(m); x1=X(months[i+1]) if i<5 else R
    s.rect(x0,130,x1-x0,26,INK if i%2==0 else "#3A4045",None,0,0); s.text((x0+x1)/2,148,names[i]+(" 2026" if i==0 else " 2027" if i==1 else ""),11.5,WHITE,700,"middle")
tasks=[("A  FOUNDATIONS",None,None,None),
("Kickoff, roles, read rules + Style Manual",date(2026,12,6),date(2026,12,13),"all"),
("Requirements matrix + rubric map",date(2026,12,10),date(2026,12,20),"lead"),
("B  DESIGN",None,None,None),
("Architecture decisions, vendor shortlist",date(2026,12,14),date(2027,1,3),"architect"),
("Redraw diagrams in our own style",date(2026,12,28),date(2027,1,24),"all"),
("BOM + ROI model, price quotes",date(2026,12,21),date(2027,1,17),"finance"),
("C  WRITE",None,None,None),
("Written proposal first draft",date(2027,1,4),date(2027,1,31),"all"),
("Review 1: teacher + working IT pro",date(2027,1,31),date(2027,2,7),"lead"),
("Revise + proofread (read aloud)",date(2027,2,7),date(2027,2,14),"all"),
("D  PACKAGE",None,None,None),
("Works Cited, release forms, AI form",date(2027,2,1),date(2027,2,15),"finance"),
("Assemble ONE PDF, name check, upload test",date(2027,2,13),date(2027,2,19),"lead"),
("E  PRESENT",None,None,None),
("Deck build + speaker split",date(2027,1,25),date(2027,2,20),"all"),
("Rehearsals + 30-min twist drills (x6)",date(2027,2,15),date(2027,5,10),"all"),
("F  STATE TO NATIONAL",None,None,None),
("Apply judge feedback, revise proposal",date(2027,3,1),date(2027,3,24),"all"),
("Final proof + National upload (target Mar 25)",date(2027,3,20),date(2027,3,25),"lead"),
("G  NLC PREP",None,None,None),
("Mock judging with outside panel",date(2027,4,5),date(2027,5,3),"all")]
y=172; rowh=34
cols={"all":SEA,"lead":EMBER,"architect":INK,"finance":GOLD}
for t,a,b,o in tasks:
    if a is None:
        s.rect(40,y-2,R-40+10,rowh-6,SAND,None,0,2); s.text(50,y+16,t,11.5,INK,800,spacing=0.5)
    else:
        s.text(60,y+17,t,12.5,INK,500)
        s.line(L,y+rowh-8,R,y+rowh-8,"#EAE4D9",1)
        s.rect(X(a),y+4,X(b)-X(a),18,cols[o],None,0,3)
    y+=rowh
top,bot=160,y
# milestones
def ms(d,label,fill,col,dy=0,anchor="start"):
    x=X(d); s.line(x,top,x,bot,col,1.4,dash="4 4")
    s.poly([(x,bot+4),(x+10,bot+14),(x,bot+24),(x-10,bot+14)],fill,col,2)
    s.text(x+(14 if anchor=="start" else -14),bot+19+dy,label,11.5,col,700,anchor)
ms(date(2027,2,19),"State PDF due: ASSUMED, confirm",WHITE,EMBER,-0,"end")
ms(date(2027,3,25),"National upload target",EMBER,EMBER,0,"end")
ms(date(2027,4,1),"Deadline Apr 1, 11:59 pm ET",INK,INK,0,"start")
ms(date(2027,5,15),"NLC (dates TBD)",WHITE,SEA,0,"end")
# legend
ly=bot+60
s.text(60,ly,"OWNER",11,ASH,700,spacing=1)
for i,(k,l) in enumerate([("all","whole team"),("lead","project lead"),("architect","network architect"),("finance","finance + documentation")]):
    s.rect(130+i*220,ly-12,22,14,cols[k],None,0,2); s.text(160+i*220,ly,l,12.5)
s.titleblock("N-12","Work plan and milestones")
s.save("../diagrams/12-work-plan.svg")
