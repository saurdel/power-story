from svg import *
import textwrap
W,H=1800,1100
s=S(W,H)
s.text(40,56,"Broadcast path: studio to viewer, isolated from everything public",27,INK,800)
s.text(40,84,"The stream has its own VLAN, its own firewall zone, its own circuit and its own backup. A café guest can't touch it, and a café download can't slow it.",14.5,ASH)
s.line(40,100,W-40,100,EMBER,3)
# columns
cols=[(60,"1  CAPTURE"),(380,"2  SWITCH"),(700,"3  PRODUCE"),(1020,"4  PROTECT + SEND"),(1340,"5  DELIVER")]
for x,t in cols: s.text(x,142,t,12,ASH,700,spacing=1)
# sources
src=[("4K cameras x4","SDI / NDI, PoE++ pan-tilt"),("Observer PCs x3","game spectate clients"),("Dante audio","mics, mixers, PTP clock"),("Graphics + replay","overlay, instant replay")]
for i,(a,b) in enumerate(src):
    s.box(60,170+i*92,250,70,a,b,fill=SEA_T,stroke=SEA,ts=14,ss=11.5)
    s.line(310,205+i*92,380,330,SEA,1.8)
s.box(380,270,250,120,"BC-A + BC-B","24p 10G SmartRate\nVLAN 20, IGMP snooping\nDSCP AF41 video, EF audio",fill=WHITE,stroke=SEA,ts=15,sw=2.4,ss=11.5)
s.text(505,418,"8 NDI sources x ~130 Mbps = about 1 Gbps\non 10G ports, so under 10% loaded",11.5,SEA,600,"middle")
s.line(630,330,700,330,SEA,2.4,arrow="end")
s.box(700,190,250,100,"Production switcher","vMix / hardware switcher\nprogram + clean feeds",fill=WHITE,stroke=INK,ts=14,ss=11.5)
s.box(700,320,250,100,"Encoders x2","4K60 HEVC ~35 Mbps primary\n1080p60 H.264 ~8 Mbps backup",fill=WHITE,stroke=INK,ts=14,ss=11.5)
s.line(825,290,825,320,INK,1.8,arrow="end")
s.line(950,370,1020,300,SEA,2.4,arrow="end"); s.line(950,370,1020,470,GOLD,2.4,dash="7 4",arrow="end")
s.text(962,336,"SRT",11,SEA,800)
# firewall zone
s.rect(1020,190,260,160,EMBER_T,EMBER,2,4)
s.text(1034,212,"FIREWALL ZONE: BCAST",11,EMBER,800,spacing=0.5)
s.text(1034,236,"allow SRT / RTMPS to CDN ingest\nallow NTP, DNS to listed hosts\ndeny everything else, both ways\nIPS on, no TLS decrypt (latency)",12,INK,500)
s.box(1020,400,260,100,"Bonded 5G, 4 SIMs","hot standby, ~100 Mbps\nauto-engages on loss",fill=GOLD_T,stroke=GOLD,ts=14,ss=11.5)
s.line(1280,262,1340,226,SEA,3); s.line(1280,450,1340,430,GOLD,3,dash="7 4")
s.box(1340,190,300,70,"Circuit C: 1 Gbps DIA","dedicated, own carrier, own handoff",fill=SEA_T,stroke=SEA,ts=14,ss=11.5)
s.box(1340,400,300,70,"Backup carrier path","via bonded 5G, different tower",fill=GOLD_T,stroke=GOLD,ts=14,ss=11.5)
s.line(1640,225,1690,225,SEA,3); s.line(1640,435,1690,435,GOLD,3,dash="7 4")
s.line(1690,225,1690,330,SEA,3); s.line(1690,435,1690,330,GOLD,3,dash="7 4"); s.line(1690,330,1700,330,INK,0)
# CDN
s.box(1340,560,420,80,"CDN ingest: two regions","primary + backup ingest URLs, e.g. Twitch / YouTube / Akamai",fill=WHITE,stroke=INK,ts=15,ss=11.5,sw=2)
s.path("M1690,330 V560",INK,2.6,arrow=True)
s.box(1340,700,420,64,"Viewers","adaptive bitrate ladder from the CDN",fill=INK_T,stroke=INK,ts=15,ss=11.5)
s.line(1550,640,1550,700,INK,2.6,arrow="end")
# watchdog
s.box(700,560,250,90,"Stream Watchdog","synthetic viewers in 3 cloud regions\nalert if playback stalls > 5 s",fill=EMBER_T,stroke=EMBER,ts=14,ss=11.5)
s.line(950,605,1340,605,EMBER,1.8,dash="5 4",arrow="end")
s.line(825,420,825,560,EMBER,1.4,dash="3 4")
# public isolation
s.rect(60,720,880,200,WHITE,RULE,1,4)
s.text(78,746,"WHAT STAYS OUT",12,ASH,700,spacing=1)
s.box(78,764,200,70,"Cafe Wi-Fi (VLAN 50)","guests, best effort",fill=SEA_T,stroke=ASH,ts=13,ss=11.5)
s.box(78,846,200,60,"VIP lounge (VLAN 30)","premium, not broadcast",fill=GOLD_T,stroke=GOLD,ts=13,ss=11.5)
s.line(278,799,400,799,ASH,2); s.text(340,790,"x",24,EMBER,800,"middle")
s.box(400,764,250,142,"Circuit A / B","guest, VIP and office traffic leaves here.\nPolicy routing makes it impossible\nfor those VLANs to use Circuit C.",fill=WHITE,stroke=INK,ts=14,ss=11.5)
s.line(278,876,400,876,ASH,2)
s.text(670,790,"Peak stream egress, budgeted:",12.5,INK,700)
for j,l in enumerate(["4K primary 35 + backup 35 + 1080p 8 + 8",
                      "= 86 Mbps, plus 25% SRT overhead",
                      "= about 110 Mbps on a 1,000 Mbps circuit",
                      "(11% used; room for remote guests,",
                      " resends and a 4-camera upgrade)"]):
    s.text(670,812+j*20,l,12,INK,500)
s.rect(60,950,1100,70,GOLD_T,GOLD,1.2,3)
s.text(76,974,"CDN NOTE FOR THE JUDGES",10.5,GOLD,800,spacing=0.5)
s.text(76,994,"We send the CDN two ingest feeds from two paths and let the platform's own transcoder build the viewer ladder. That keeps our upstream\nsmall and means one contribution failure never takes the broadcast down. Bitrates follow the platforms' published guidance; cite it.",11.8,INK,500)
s.titleblock("N-06","Broadcast and streaming path")
s.save("../diagrams/06-broadcast-path.svg")
