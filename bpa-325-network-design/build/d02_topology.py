from svg import *
W,H=1800,1180
s=S(W,H)
s.text(40,56,"New arena: physical network topology (Charlotte, Sacramento, Minneapolis)",27,INK,800)
s.text(40,84,"Every box that matters exists twice. Any one device, link or power feed can fail and the tournament keeps running.",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
# ISP row
isp=[("Carrier 1: 5 Gbps DIA","primary, tournament + corporate",200),("Carrier 2: 5 Gbps DIA","diverse entrance, active-active",520),
     ("Carrier 3: 1 Gbps DIA","broadcast only, own firewall zone",840),("5G bonding (4 SIMs)","stream backup + out-of-band",1160)]
for t,sb,x in isp:
    s.box(x,130,270,64,t,sb,fill=SEA_T,stroke=SEA,ts=15)
s.text(180,170,"WAN",12,ASH,700,"end",spacing=1)
# firewalls
s.rect(330,250,600,130,"none",EMBER,1.6,6,dash="7 5")
s.box(360,284,240,70,"FW-A","IPS, DDoS limits, SD-WAN",fill=EMBER_T,stroke=EMBER,ts=16)
s.box(650,284,240,70,"FW-B","hot standby, <1 s failover",fill=EMBER_T,stroke=EMBER,ts=16)
s.line(600,319,650,319,EMBER,3); s.text(625,308,"HA",10.5,EMBER,800,"middle")
for x,xc in ((335,495),(655,495),(975,495)):
    pass
# isp -> fw
s.line(335,194,430,284,SEA,2.2); s.line(335,194,720,284,SEA,2.2,dash="6 4")
s.line(655,194,480,284,SEA,2.2,dash="6 4"); s.line(655,194,760,284,SEA,2.2)
s.line(975,194,860,284,SEA,2.2)
s.path("M1295,194 V228 H872 V284",SEA,2,dash="3 4")
s.box(1000,284,250,70,"Overlay to HQ + cloud","IPsec ADVPN, BGP, ZTNA",fill=WHITE,stroke=INK,ts=14)
s.line(892,319,998,319,INK,1.6,arrow="end")
# core
s.rect(330,430,600,128,"none",INK,1.6,6,dash="7 5")
s.box(360,464,240,70,"CORE-A","gateway for every VLAN, VRFs",fill=INK,stroke=INK,tc=WHITE,ts=16)
s.box(650,464,240,70,"CORE-B","dual PSU, ISSU upgrades",fill=INK,stroke=INK,tc=WHITE,ts=16)
s.line(600,499,650,499,EMBER,5); s.text(625,488,"2x100G",10.5,EMBER,800,"middle")
for fx in (480,770):
    for cx_ in (480,770):
        s.line(fx,354,cx_,464,SEA if fx==cx_ else INK,2 if fx==cx_ else 1.4,dash=None if fx==cx_ else "5 4")
s.text(925,408,"FW to core: 2 x 10G LACP",11,ASH,500)
# servers
s.box(1000,464,250,70,"Match servers x2","VLAN 80, dual-homed 25G",fill=GOLD_T,stroke=GOLD,ts=14)
s.line(892,499,998,499,GOLD,2.4,arrow="both")
s.box(1330,284,250,70,"OOB console + LTE","management survives a core outage",fill=WHITE,stroke=INK,ts=14)
s.box(1330,464,250,70,"Cloud management","switch + AP dashboard, alerts",fill=WHITE,stroke=INK,ts=14)
s.line(1250,319,1330,319,INK,1.2,dash="4 4"); s.line(1250,499,1330,499,INK,1.2,dash="4 4")
# access
acc=[("TRN-A","48p 1G PoE+","VLAN 10, 32 stations",90,EMBER_T,EMBER,"2x25G"),("TRN-B","48p 1G PoE+","VLAN 10, 32 stations",380,EMBER_T,EMBER,"2x25G"),
     ("BC-A","24p 10G SmartRate","VLAN 20 studio",670,SEA_T,SEA,"2x25G"),("BC-B","24p 10G SmartRate","VLAN 20 studio",960,SEA_T,SEA,"2x25G"),
     ("OFC-A","48p PoE+","VLAN 30/40/50/60 APs",1250,INK_T,INK,"2x10G"),("OFC-B","48p PoE+","VLAN 30/40/50/60 APs",1540,INK_T,INK,"2x10G")]
for n,t,sb,x,f,st,lk in acc:
    xc=x+110
    s.box(x,660,220,76,n,t+"\n"+sb,fill=f,stroke=st,ts=15,ss=11.5,sw=2)
    for cx_ in (480,770):
        s.line(xc,660,cx_,534,st,3.2 if lk=="2x25G" else 2,dash=None if cx_==480 else "6 3")
    s.pill(xc-26,628,52,20,lk,st,WHITE,10.5)
s.text(40,700,"ACCESS",11,ASH,700)
s.text(40,500,"CORE\n2 x 25G/100G\nL3, VSX",11,ASH,700); s.text(40,300,"EDGE\nNGFW HA pair\nactive-passive",11,ASH,700)
# endpoints
ends=[(90,"32 gaming PCs\n+ 6 observer / ref ports",EMBER),(380,"32 gaming PCs\n+ 6 caster / spare ports",EMBER),
      (670,"4K cameras, switcher,\nencoders, Dante audio",SEA),(960,"graphics + replay PCs,\nobserver PCs, talent",SEA),
      (1250,"10 Wi-Fi 6E/7 APs, VIP\nlounge, admin offices",INK),(1540,"cafe, IoT / BMS,\ndoor + camera systems",INK)]
for x,t,c in ends:
    s.line(x+110,736,x+110,790,c,1.6)
    s.box(x,790,220,70,t.split("\n")[0],t.split("\n")[1],fill=WHITE,stroke=c,ts=13,ss=12)
s.text(18,830,"ENDPOINTS",9.5,ASH,700)
# power
s.rect(90,900,1670,70,"#FFFFFF",RULE,1,4)
s.text(110,926,"POWER AND SPARES",11,ASH,700,spacing=1)
s.text(110,950,"Two 3 kVA online UPS in the MDF (A/B feeds, ~15 min at full load), two 1.5 kVA in the IDFs, metered PDUs, one spare access switch + 2 APs on a shelf in the closet. Building generator tie-in recommended for event days.",12.5,INK,500)
# legend
lx=90; ly=1010
s.rect(lx,ly,900,86,"#FFFFFF",RULE,1,4)
s.text(lx+16,ly+22,"HOW TO READ IT",11,ASH,700,spacing=1)
s.line(lx+16,ly+42,lx+80,ly+42,EMBER,4); s.text(lx+90,ly+46,"25G tournament + broadcast links (one to each core)",12.5)
s.line(lx+16,ly+62,lx+80,ly+62,INK,2,dash="6 3"); s.text(lx+90,ly+66,"second path to the other core, always carrying traffic",12.5)
s.line(lx+500,ly+42,lx+564,ly+42,SEA,2.2); s.text(lx+574,ly+46,"ISP circuits (diverse paths)",12.5)
s.line(lx+500,ly+62,lx+564,ly+62,SEA,2,dash="3 4"); s.text(lx+574,ly+66,"management / overlay paths",12.5)
s.titleblock("N-02","Site topology: new arena")
s.save("../diagrams/02-site-topology.svg")
