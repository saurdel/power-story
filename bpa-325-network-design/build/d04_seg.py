from svg import *
W,H=1800,1120
s=S(W,H)
s.text(40,56,"Segmentation: nine VLANs, deny by default, one policy matrix",27,INK,800)
s.text(40,84,"Each segment is its own VRF on the core. Traffic between them only moves if a firewall rule says so. Example addressing is Charlotte (site octet 40).",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
# left: VLAN table
vl=[("10","Tournament gaming","10.40.10.0/24","64 stations, room for 128",EMBER),
    ("20","Broadcast / streaming","10.40.20.0/24","cameras, encoders, audio, observers",SEA),
    ("30","VIP lounge","10.40.30.0/24","premium Wi-Fi + wired",GOLD),
    ("40","Administrative offices","10.40.40.0/24","staff PCs, phones, printers",INK),
    ("50","Public cafe Wi-Fi","10.40.128.0/22","1,022 guest clients, isolated",ASH),
    ("60","Building mgmt / IoT","10.40.60.0/24","HVAC, doors, cameras, signage",ASH),
    ("70","Network management","10.40.70.0/24","switch, AP, firewall mgmt only",INK),
    ("80","Match / tournament servers","10.40.80.0/24","game servers, anti-cheat, NTP",EMBER),
    ("99","Quarantine / onboarding","10.40.99.0/24","failed posture, unknown devices",ASH)]
x0,y0=60,140
s.text(x0,y0,"VLAN PLAN",12,ASH,700,spacing=1)
s.text(x0+60,y0+28,"NAME",10.5,ASH,700); s.text(x0+290,y0+28,"SUBNET",10.5,ASH,700); s.text(x0+440,y0+28,"WHO IS IN IT",10.5,ASH,700)
for i,(v,n,sub,who,c) in enumerate(vl):
    y=y0+44+i*50
    s.rect(x0,y,52,38,c,None,0,3); s.text(x0+26,y+25,v,17,WHITE,800,"middle")
    s.rect(x0+52,y,720,38,WHITE,RULE,1,0)
    s.text(x0+64,y+24,n,14,INK,700); s.text(x0+290,y+24,sub,13.5,INK,500,family="'DejaVu Sans Mono', monospace"); s.text(x0+440,y+24,who,12.5,ASH,500)
y=y0+44+9*50+10
s.text(x0,y+14,"ADDRESS PLAN",12,ASH,700,spacing=1)
for j,l in enumerate(["Pattern: 10.<site>.<vlan>.0/24.  HQ 10.0  |  Atlanta 10.10  |  Denver 10.20  |  Phoenix 10.30  |  Charlotte 10.40  |  Sacramento 10.50  |  Minneapolis 10.60",
                      "Pop-up venues: 10.100.0.0/14 (four /16 blocks, one per kit).  Overlay loopbacks: 172.16.0.0/24.  Cloud hubs: 10.200.0.0/16.",
                      "Doubling to 128 stations: widen VLAN 10 from /24 to /23 (10.40.10.0/23). No renumbering of anything else."]):
    s.text(x0,y+38+j*20,l,12,INK,500)
# right: matrix
mx,my=930,150
cols=["10","20","30","40","50","60","70","80","Internet"]
rows_=["10 Gaming","20 Broadcast","30 VIP","40 Admin","50 Guest","60 IoT / BMS","70 Mgmt","80 Servers"]
M={ (0,7):"L",(0,8):"L",(1,7):"L",(1,8):"L",(2,8):"A",(3,8):"A",(3,7):"L",(4,8):"A",(5,8):"L",
    (6,0):"L",(6,1):"L",(6,2):"L",(6,3):"L",(6,4):"L",(6,5):"L",(6,7):"L",(7,8):"L",(3,1):"L"}
cw,chh=78,52
s.text(mx,my-14,"WHO MAY START A CONNECTION TO WHOM",12,ASH,700,spacing=1)
for j,c in enumerate(cols):
    s.text(mx+130+j*cw+cw/2,my+24,c,12.5,INK,700,"middle")
s.text(mx,my+24,"FROM  \\  TO",10.5,ASH,700)
for i,r in enumerate(rows_):
    y=my+36+i*chh
    s.text(mx,y+chh/2+4,r,13,INK,700)
    for j in range(9):
        x=mx+130+j*cw
        v=M.get((i,j),"D")
        if i==j: v="S"
        if v=="A": s.rect(x+2,y+2,cw-4,chh-4,SEA_T,SEA,1.4,3); s.text(x+cw/2,y+chh/2+5,"allow",12,SEA,800,"middle")
        elif v=="L": s.rect(x+2,y+2,cw-4,chh-4,GOLD_T,GOLD,1.4,3); s.text(x+cw/2,y+chh/2+5,"limited",12,GOLD,800,"middle")
        elif v=="S": s.rect(x+2,y+2,cw-4,chh-4,INK_T,None,0,3); s.text(x+cw/2,y+chh/2+5,"same",11,ASH,600,"middle")
        else: s.rect(x+2,y+2,cw-4,chh-4,PAPER,RULE,1,3); s.text(x+cw/2,y+chh/2+6,"x",15,"#B6B0A6",500,"middle")
ly=my+36+8*chh+16
s.text(mx,ly,"WHAT 'LIMITED' MEANS",12,ASH,700,spacing=1)
notes=[("Gaming to servers","only the game's own UDP/TCP ports + anti-cheat; no Internet, no other VLAN"),
       ("Gaming to Internet","only an allowlist for game launcher, license and anti-cheat update hosts"),
       ("Broadcast to servers","spectate ports for observer PCs; stream leaves on Circuit C only"),
       ("Admin to servers","tournament operators only, by role, with a logged session"),
       ("IoT to Internet","vendor cloud hostnames only; nothing can start a connection back in"),
       ("Mgmt to everything","SSH / HTTPS / SNMPv3 / API from the jump host only, MFA required"),
       ("Servers to Internet","patches, keys and anti-cheat updates on a schedule")]
for k,(a,b) in enumerate(notes):
    s.text(mx,ly+26+k*24,a,12.5,INK,700); s.text(mx+190,ly+26+k*24,b,12,INK,500)
s.rect(mx,ly+26+7*24+8,770,52,EMBER_T,EMBER,1.2,3)
s.text(mx+14,ly+26+7*24+30,"Wi-Fi guests can reach the Internet and nothing else. Client isolation is on, so one guest phone can't see another.\nAnything that fails 802.1X or posture checks lands in VLAN 99 and sees only the remediation portal.",11.5,INK,500)
s.titleblock("N-04","VLAN plan and policy matrix")
s.save("../diagrams/04-segmentation.svg")
