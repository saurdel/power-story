from svg import *
W,H=1800,1210
s=S(W,H)
s.text(40,56,"325 Network Design Team: the whole event on one page",28,INK,800)
s.text(40,84,"From registration to results. 440 points are on the table: 340 from the pre-submitted PDF, 100 from the live presentation.",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
lanes=[("1","GET IN","read rules, clear gates",118,222),
       ("2","BUILD THE PDF","one combined file, four required parts",350,214),
       ("3","TECHNICAL JUDGING","340 points, scored from the PDF alone",576,238),
       ("4","EVENT DAY","100 points: setup, prep room, pitch, Q&A",826,300)]
for n,t,sub,y,h in lanes:
    s.rect(40,y,W-80,h,"#FFFFFF" if int(n)%2 else "#F7F2EA",RULE,1,0)
    s.rect(40,y,150,h,INK,None,0,0)
    s.text(115,y+54,n,40,EMBER,800,"middle")
    s.text(115,y+86,t,13,WHITE,700,"middle",spacing=0.5)
    s.text(115,y+108,sub.replace(", ",",\n",1),10.5,"#C9C6BF",400,"middle")
# lane 1
y=164
s.box(230,y,270,110,"Register the team","2 to 4 members. Must register before\nthe submission deadline. Each state\nsends 3 entries.",fill=SEA_T,stroke=SEA,ts=16)
s.box(550,y,270,110,"Get the topic","Cindershore Esports & Entertainment:\n3 live arenas to fix, 3 new ones to\nbuild, 7 required proposal areas.",fill=SEA_T,stroke=SEA,ts=16)
s.line(500,y+55,550,y+55,INK,2,arrow="end")
# gate diamond
cx,cy=1020,y+55
s.poly([(cx,y-6),(cx+190,cy),(cx,y+116),(cx-190,cy)],"#FFFFFF",EMBER,2)
s.text(cx,cy-18,"Pass all 3 gates?",16,INK,700,"middle")
s.text(cx,cy+2,"On topic  |  Copyright & Fair Use",12,INK,400,"middle")
s.text(cx,cy+20,"AI policy: Level 2, cite every use",12,INK,400,"middle")
s.line(820,y+55,830,y+55,INK,2); s.line(820,y+55,830,y+55,INK,2,arrow="end")
s.box(1320,y+4,250,102,"Any NO = score of 0","Disqualified from both parts",fill=EMBER_T,stroke=EMBER,tc=EMBER,ts=16)
s.line(1210,cy,1320,cy,EMBER,2,dash="6 4",arrow="end"); s.text(1265,cy-8,"NO",12,EMBER,800,"middle")
s.text(cx+22,y+150,"YES",12,SEA,800,"middle")
s.box(1610,y+4,140,102,"Kickoff","roles + rubric\nmap",fill=INK_T,stroke=INK,ts=15)
s.path(f"M{cx},{y+116} V{y+160} H1695 V{y+110}",SEA,2,arrow=True)
# lane 2
y=396
items=[("Written proposal","9 scored sections + design\nand deployment specs\n(biggest single block: 50 pts)",EMBER_T,EMBER),
       ("Works Cited","every source, in-text\ncitations, BPA manual format",SEA_T,SEA),
       ("BPA Release Forms","signed by anyone whose\nimage or work appears",SEA_T,SEA),
       ("AI Usage &\nDocumentation Form","what tool, what prompt,\nwhat we kept or changed",SEA_T,SEA)]
for i,(t,sb,f,st) in enumerate(items):
    x=230+i*250
    s.box(x,y,232,128,t,sb,fill=f,stroke=st,ts=15)
    s.line(x+116,y+128,x+116,y+158,INK,1.6)
s.path(f"M{230+116},{y+158} H1355 V{y+130}",INK,1.6,arrow=True)
s.box(1240,y,230,128,"ONE combined PDF","Saved as NDT-TeamID.pdf\nOrder: Proposal, Works Cited,\nRelease Forms, AI Form",fill=GOLD_T,stroke=GOLD,ts=15)
s.box(1510,y,260,128,"Upload to upload.bpa.org","National deadline:\nApril 1, 2027, 11:59 pm ET\n(state dates are earlier)",fill=INK,stroke=INK,tc=WHITE,ts=15)
s.line(1470,y+64,1510,y+64,INK,2,arrow="end")
s.line(1640,y+128,1640,578-y+y,INK,2,arrow="end")
s.text(230,y+200,"Rule that bites: only team-made graphics are allowed in the design. Originality and effectiveness get extra weight.",12.5,INK,600)
# lane 3 chips
y=612
chips=[("Format: one PDF, all 4 parts","10",INK_T),
("Customer profile","20",WHITE),("Objectives","20",WHITE),("Abstract of implementation","20",WHITE),
("Products / services","20",WHITE),("Clarity of message","20",WHITE),("Short & long-range goals","20",WHITE),("Financial analysis","20",WHITE),
("Supporting documentation","20",WHITE),("Writing accuracy","20",WHITE),("Creativity: innovation","20",WHITE),
("DESIGN & DEPLOYMENT SPECS","50",EMBER_T),("Network structure & setup","20",WHITE),("Bandwidth tiers & services","20",WHITE),
("Scalability & QoS","20",WHITE),("Value-added services","20",WHITE)]
cw,chh=186,58
for i,(t,p,f) in enumerate(chips):
    r,c=divmod(i,8); x=205+c*(cw+6); yy=y+r*(chh+14)
    hot=p=="50"
    s.rect(x,yy,cw,chh,f,EMBER if hot else INK,2 if hot else 1.2,3)
    s.text(x+9,yy+24,t.replace("DESIGN & DEPLOYMENT SPECS","Design & deployment specs"),11.5,INK,700 if hot else 500)
    s.text(x+cw-10,yy+48,p+" pts",15,EMBER if hot else SEA,800,"end")
s.text(205,y+168,"Total 340. Judges score as Below / Meets / Above Expectations. 'Above' is the top third of every row, so every section has to be specific, measured and defended.",12.5,INK,500)
s.text(205,y+188,"Same gate applies here: if the topic, copyright or AI rule is broken, the whole entry scores 0.",12.5,EMBER,700)
# lane 4
y=872
steps=[("Setup","max 3 min","One laptop, notebook or tablet.\nNo projector, no phone,\nno smart watch.",WHITE),
("Prep room","max 30 min","Judges hand you a twist.\nRevise the pitch. No advisor\ncontact, no phones.",EMBER_T),
("Present","max 10 min","Stopped at 10:00 sharp.\nAt least 2 original\nteam members present.",WHITE),
("Judges' Q&A","max 10 min","Detailed, insightful answers\nscore 8 to 10 of 10.",WHITE),
("Scored out of 100","","Delivery 15  |  Structure 15\nContent 45  |  Q&A 10\nMembers 5  |  Timing 10",GOLD_T)]
for i,(t,tm,sb,f) in enumerate(steps):
    x=230+i*306
    s.box(x,y,270,138,t,sb,fill=f,stroke=EMBER if f==EMBER_T else INK,ts=17)
    if tm: s.pill(x+85,y-12,100,24,tm,EMBER if f==EMBER_T else INK,WHITE,11.5)
    if i<4: s.line(x+270,y+69,x+306,y+69,INK,2,arrow="end")
s.text(230,y+176,"State and national only: the twist is a new element added to the scenario, and it is not carried over from earlier rounds.",12.5,INK,600)
s.text(230,y+196,"Plan for it: keep 2 blank revision slides in the deck and rehearse the 30-minute drill until the swap takes under 20.",12.5,EMBER,700)
# vertical connectors between lanes
s.titleblock("N-01","Event roadmap and scoring map")
s.save("../diagrams/01-event-roadmap.svg")
