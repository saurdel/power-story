from svg import *
W,H=1800,1100
s=S(W,H)
s.text(40,56,"Six arenas, one network: SD-WAN overlay, HQ hub, cloud hubs",27,INK,800)
s.text(40,84,"Every site builds encrypted tunnels over both of its ISPs. Traffic picks the path by measured latency, jitter and loss, not by habit.",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
# faint grid as 'map' background
for gx in range(60,1260,120): s.line(gx,130,gx,980,"#EDE7DC",1)
for gy in range(130,990,120): s.line(60,gy,1260,gy,"#EDE7DC",1)
pos={"HQ":(1020,260),"MSP":(640,230),"DEN":(470,470),"SAC":(160,420),"PHX":(310,730),"CLT":(960,560),"ATL":(850,760)}
names={"HQ":("New York HQ","SD-WAN hub + NOC",INK),"MSP":("Minneapolis","new 2027",SEA),"DEN":("Denver","retrofit",EMBER),
       "SAC":("Sacramento","new 2027",SEA),"PHX":("Phoenix","retrofit",EMBER),"CLT":("Charlotte","new 2027",SEA),"ATL":("Atlanta","retrofit",EMBER)}
cloud=(1160,420)
# spoke-to-spoke shortcuts
for a,b in (("DEN","PHX"),("DEN","MSP"),("CLT","ATL"),("SAC","DEN"),("MSP","CLT"),("DEN","ATL")):
    s.line(*pos[a],*pos[b],SEA,1.6,dash="5 5")
# hub links
for k,(x,y) in pos.items():
    if k!="HQ":
        s.line(x,y,*pos["HQ"],EMBER,2.6)
        s.line(x,y,*cloud,"#B9B2A6",1.4,dash="2 4")
# hq - cloud
s.line(*pos["HQ"],*cloud,EMBER,2.6)
for k,(x,y) in pos.items():
    n,sb,c=names[k]; w=170 if k=="HQ" else 150
    s.box(x-w/2,y-30,w,60,n,sb,fill=WHITE,stroke=c,ts=14,ss=11.5,sw=2.4)
    if k!="HQ":
        s.rect(x-w/2,y+34,w/2-2,16,SEA_T,SEA,1,2); s.text(x-w/4-1,y+46,"ISP 1",10,SEA,700,"middle")
        s.rect(x+2,y+34,w/2-2,16,SEA_T,SEA,1,2); s.text(x+w/4+1,y+46,"ISP 2",10,SEA,700,"middle")
s.box(cloud[0]-85,cloud[1]-34,170,68,"Cloud hubs","AWS us-east + Azure central\nvirtual firewalls, transit",fill=GOLD_T,stroke=GOLD,ts=14,ss=11)
# popup
s.box(1010,820,230,70,"Pop-up venue kit","ship, plug in, zero-touch join",fill=EMBER_T,stroke=EMBER,ts=14)
s.line(1125,820,cloud[0],cloud[1]+34,EMBER,2,dash="8 5")
s.text(1135,790,"5G + local ISP",11,EMBER,700)
# legend
s.rect(60,1000,720,50,WHITE,RULE,1,3)
s.line(80,1025,130,1025,EMBER,2.6); s.text(140,1030,"hub tunnels (IPsec, BGP)",12)
s.line(330,1025,380,1025,SEA,1.6,dash="5 5"); s.text(390,1030,"spoke-to-spoke shortcuts on demand",12)
s.line(620,1025,660,1025,"#B9B2A6",1.4,dash="2 4"); s.text(670,1030,"cloud backup",12)
# right panel
rx=1330
s.text(rx,150,"SD-WAN STEERING RULES",12,ASH,700,spacing=1)
rules=[("Game + match-server control","Lowest-latency path. Re-test every 500 ms.",EMBER),
       ("Broadcast stream","Pinned to Circuit C. Falls to bonded 5G if loss > 1%.",SEA),
       ("Corporate + SaaS","Best-quality of ISP 1 or 2. Load-shared when both are healthy.",INK),
       ("VIP","Weighted to the faster ISP. Per-user cap 150 Mbps.",GOLD),
       ("Guest Wi-Fi","Local breakout to the Internet. Never crosses the overlay.",ASH)]
y=172
for t,d,c in rules:
    s.rect(rx,y,6,64,c,None,0,0)
    s.text(rx+18,y+22,t,13.5,INK,700)
    import textwrap
    for j,l in enumerate(textwrap.wrap(d,48)): s.text(rx+18,y+42+j*16,l,12,INK,500)
    y+=78
y+=10
s.text(rx,y,"TARGETS (DESIGN GOALS, TESTED AT COMMISSIONING)",11.5,ASH,700,spacing=0.8); y+=26
for a,b in [("Link failover","under 1 second (BFD 300 ms x 3)"),("Firewall HA failover","under 1 second, sessions kept"),
            ("Core failover","under 500 ms (VSX)"),("New pop-up venue online","under 30 minutes from power-on"),
            ("Overlay encryption","IPsec AES-256-GCM")]:
    s.text(rx,y,a,12.5,INK,700); s.text(rx+190,y,b,12.5,INK,500); y+=24
s.rect(rx,y+14,430,76,GOLD_T,GOLD,1.2,3)
s.text(rx+14,y+36,"WHY HQ + CLOUD, NOT HQ ONLY",10.5,GOLD,800,spacing=0.5)
s.text(rx+14,y+56,"If New York has a bad day, the two cloud hubs\nkeep every arena talking to each other.",12,INK,500)
s.titleblock("N-05","WAN and SD-WAN overlay")
s.save("../diagrams/05-wan-sdwan.svg")
