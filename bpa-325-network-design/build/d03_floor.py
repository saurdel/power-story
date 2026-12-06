from svg import *
W,H=1800,1110
s=S(W,H)
s.text(40,56,"New arena floor plan: 8,000 sq ft, cable routes and rack locations",27,INK,800)
s.text(40,84,"100 ft x 80 ft footprint. Every drop home-runs to the MDF or one of two IDFs. Worst-case run is about 30 m, far inside the 90 m channel limit.",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
P=9; ox,oy=70,150
def R(x,y,w,h): return (ox+x*P,oy+y*P,w*P,h*P)
def zone(x,y,w,h,name,sub,fill,stroke=INK):
    X,Y,Ww,Hh=R(x,y,w,h); s.rect(X,Y,Ww,Hh,fill,stroke,2.2,0)
    s.text(X+10,Y+20,name,13,INK,800); s.text(X+10,Y+36,sub,10.5,ASH,500)
zone(0,0,40,80,"TOURNAMENT FLOOR","3,200 sq ft  |  VLAN 10",EMBER_T,EMBER)
zone(40,0,20,50,"BROADCAST STUDIO","1,000 sq ft  |  VLAN 20",SEA_T,SEA)
zone(60,0,40,22.5,"VIP LOUNGE","900 sq ft  |  VLAN 30",GOLD_T,GOLD)
zone(60,22.5,40,22.5,"ADMIN OFFICES","900 sq ft  |  VLAN 40",INK_T,INK)
zone(60,45,40,35,"PUBLIC CAFE","1,400 sq ft  |  VLAN 50 guest Wi-Fi",SAND,ASH)
zone(40,50,10,25,"MDF","250 sq ft",WHITE,INK)
zone(50,50,10,30,"","",PAPER,RULE); s.text(ox+50*P+8,oy+50*P+22,"RESTROOMS /\nSTORAGE",10,ASH,600)
s.rect(*R(40,75,10,5),PAPER,RULE,1.5,0)
# stage
X,Y,Ww,Hh=R(3,9,34,6); s.rect(X,Y,Ww,Hh,WHITE,EMBER,1.5,2); s.text(X+Ww/2,Y+Hh/2+4,"main stage + caster desk (VLAN 20 ports)",10.5,INK,600,"middle")
# gaming pods
for px in (3,23):
    for r in range(8):
        for c in range(4):
            x=px+c*3.5; y=19+r*5.6
            X,Y,_,_=R(x,y,0,0); s.rect(X,Y,22,16,WHITE,EMBER,1.2,2)
s.text(*(ox+3*P,oy+18*P-4),"Pod A: 32 stations",11,EMBER,800); s.text(ox+23*P,oy+18*P-4,"Pod B: 32 stations",11,EMBER,800)
s.text(ox+18.5*P,oy+63*P,"spectator aisle",10,ASH,500,"middle")
# APs
aps=[(31,71,"floor"),(48,12,"studio"),(70,8,"VIP"),(90,8,"VIP"),(75,30,"adm"),(86,38,"adm"),(66,58,"cafe"),(78,67,"cafe"),(90,58,"cafe"),(88,73,"cafe")]
for x,y,_ in aps:
    X,Y,_,_=R(x,y,0,0); s.circle(X,Y,9,SEA,WHITE,2); s.text(X,Y+4,"A",10,WHITE,800,"middle")
# racks
X,Y,_,_=R(41.2,59,0,0); s.rect(X,Y,38,50,INK,None,0,2); s.text(X+19,Y+30,"MDF",11,WHITE,800,"middle")
X,Y,_,_=R(41,6,0,0); s.rect(X,Y,34,30,INK,None,0,2); s.text(X+17,Y+19,"IDF-1",9,WHITE,800,"middle")
X,Y,_,_=R(93,24,0,0); s.rect(X,Y,34,30,INK,None,0,2); s.text(X+17,Y+19,"IDF-2",9,WHITE,800,"middle")
# cable tray routes (overhead ladder rack)
def tray(pts,col=EMBER):
    s.path("M"+" L".join(f"{ox+x*P},{oy+y*P}" for x,y in pts),col,3.2,dash="10 5")
tray([(44,60),(44,66),(18.5,66),(18.5,19)])
tray([(44,60),(44,40),(42,40),(42,12)],SEA)
tray([(46,60),(58,60),(58,10),(90,10)],INK)
tray([(58,30),(93,30)],INK)
tray([(58,51),(94,51)],INK)
s.text(ox+20*P,oy+78*P-2,"",10)
# entrance
X,Y,_,_=R(75,80,0,0); s.rect(X,Y-3,90,8,PAPER,INK,1.5,0); s.text(X+45,Y+22,"main entrance",11,INK,700,"middle")
# scale bar
sx=ox; sy=oy+80*P+34
s.line(sx,sy,sx+10*P*5,sy,INK,2); 
for i in range(6): s.line(sx+i*10*P,sy-5,sx+i*10*P,sy+5,INK,1.5)
s.text(sx,sy+22,"0",10); s.text(sx+50*P,sy+22,"50 ft",10,INK,500,"end")
# right panel
rx=1060
s.text(rx,150,"CABLE PLAN",12,ASH,700,spacing=1)
rows=[("Gaming stations (Cat6A, 2.5G capable)","64"),("Observer, caster, referee ports","12"),("Broadcast studio (cameras, audio, desks)","24"),
      ("VIP lounge","8"),("Admin offices (PCs, phones, printers)","20"),("IoT / BMS / door / camera","22"),("Wi-Fi access points (PoE++)","10")]
y=172
for a,b in rows:
    s.line(rx,y+10,W-60,y+10,RULE,1); s.text(rx,y,a,13,INK,500); s.text(W-60,y,b,14,INK,800,"end"); y+=30
s.line(rx,y+4,W-60,y+4,INK,1.6); s.text(rx,y+24,"Total Cat6A drops",14,INK,800); s.text(W-60,y+24,"160",16,EMBER,800,"end")
y+=62
s.text(rx,y,"BACKBONE",12,ASH,700,spacing=1); y+=24
for a in ["OM4 multimode, 12 strand, MDF to each IDF (25G SR optics, room for 100G)",
          "Overhead ladder rack on 3 routes: floor, studio, east spine. Power and data kept 12 in. apart.",
          "Tournament drops terminate in the MDF, never run through a ceiling cavity shared with power.",
          "Spare pairs: 25% extra pull in every bundle for the 128-station upgrade."]:
    s.circle(rx+5,y-4,3,EMBER,None); 
    lines=[a[i:i+64] for i in range(0,len(a),64)]
    import textwrap
    for j,l in enumerate(textwrap.wrap(a,66)):
        s.text(rx+18,y+j*17,l,12.5,INK,500)
    y+=17*len(textwrap.wrap(a,66))+10
y+=14
s.text(rx,y,"LEGEND",12,ASH,700,spacing=1); y+=26
s.circle(rx+9,y-4,9,SEA,WHITE,2); s.text(rx+9,y,"A",10,WHITE,800,"middle"); s.text(rx+30,y,"Wi-Fi 6E/7 access point (10)",12.5); 
s.rect(rx+300,y-14,34,18,INK,None,0,2); s.text(rx+344,y,"rack / cabinet",12.5); y+=26
s.line(rx,y-4,rx+36,y-4,EMBER,3.2,dash="10 5"); s.text(rx+46,y,"overhead cable tray to the floor",12.5)
s.line(rx+300,y-4,rx+336,y-4,SEA,3.2,dash="10 5"); s.text(rx+346,y,"to studio IDF",12.5); y+=24
s.line(rx,y-4,rx+36,y-4,INK,3.2,dash="10 5"); s.text(rx+46,y,"east spine to offices, VIP, cafe",12.5)
s.rect(rx+0,y+22,80,16,WHITE,EMBER,1.2,2); s.text(rx+92,y+35,"gaming station",12.5)
# honest note
s.rect(rx,y+62,700,70,GOLD_T,GOLD,1.2,3)
s.text(rx+14,y+84,"ASSUMPTION TO CONFIRM:",11,GOLD,800,spacing=0.5)
s.text(rx+14,y+104,"Zone sizes are our planning layout of the 8,000 sq ft brief. Replace with the architect's drawings if Cindershore\nprovides them, and re-check AP count with a predictive RF survey.",12,INK,500)
s.titleblock("N-03","Floor plan and cable routes")
s.save("../diagrams/03-floor-plan.svg")
