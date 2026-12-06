import json
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE
from PIL import Image
import os
m=json.load(open("model.json"))
C=lambda h:RGBColor.from_string(h.lstrip("#"))
PAPER,INK,EMBER,SEA,ASH,RULE="FBF8F3","1F2326","D9531E","1F7A80","6B7176","CFC8BD"
SAND,EMBER_T,SEA_T,GOLD,GOLD_T,INK_T,WHITE="EFE7DA","F8E1D5","D8EBEC","B98122","F4E6C8","E4E1DB","FFFFFF"
HF,BF="Georgia","Calibri"
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
blank=prs.slide_layouts[6]
TEAM="[TEAM NAME]  |  [TEAM ID]"
os.makedirs("crops",exist_ok=True)
def crop(name,top=112,bottom=None):
    src=f"../diagrams/{name}.png"; dst=f"crops/{name}.png"
    im=Image.open(src); b=im.height if bottom is None else bottom*2
    im.crop((0,top*2,im.width,b)).save(dst); return dst
def rect(sl,x,y,w,h,fill=None,line=None,lw=1,shape=MSO_SHAPE.RECTANGLE):
    s=sl.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    if fill: s.fill.solid(); s.fill.fore_color.rgb=C(fill)
    else: s.fill.background()
    if line: s.line.color.rgb=C(line); s.line.width=Pt(lw)
    else: s.line.fill.background()
    s.shadow.inherit=False
    return s
def text(sl,x,y,w,h,t,size=14,bold=False,color=INK,font=BF,align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,italic=False,ls=None):
    tb=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True
    tf.margin_left=tf.margin_right=Inches(0.04); tf.margin_top=tf.margin_bottom=Inches(0.02); tf.vertical_anchor=anchor
    paras=t if isinstance(t,list) else [t]
    for i,p in enumerate(paras):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        runs=p if isinstance(p,list) else [(p,{})]
        for r in runs:
            rt,ro=(r if isinstance(r,tuple) else (r,{}))
            run=para.add_run(); run.text=rt; f=run.font
            f.size=Pt(ro.get("size",size)); f.bold=ro.get("bold",bold); f.italic=ro.get("italic",italic)
            f.color.rgb=C(ro.get("color",color)); f.name=ro.get("font",font)
        para.alignment=align
        if ls: para.line_spacing=ls
    return tb
def base(title,kicker,n,dark=False,notes=""):
    sl=prs.slides.add_slide(blank)
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb=C(INK if dark else PAPER)
    if not dark:
        rect(sl,0,0,0.18,7.5,EMBER)
        text(sl,0.55,0.32,9,0.3,kicker.upper(),11,True,EMBER)
        text(sl,0.55,0.58,12.2,1.0,title,29,True,INK,HF,ls=0.95)
        text(sl,0.55,7.12,8,0.25,"Cindershore network design  |  "+TEAM,9,False,ASH)
        text(sl,12.1,7.12,0.7,0.25,str(n),9,True,ASH,align=PP_ALIGN.RIGHT)
    if notes: sl.notes_slide.notes_text_frame.text=notes
    return sl
def img(sl,path,x,y,w,h):
    im=Image.open(path); ar=im.width/im.height
    if w/h>ar: nw,nh=h*ar,h
    else: nw,nh=w,w/ar
    sl.shapes.add_picture(path,Inches(x+(w-nw)/2),Inches(y+(h-nh)/2),Inches(nw),Inches(nh))
def table(sl,x,y,w,rows,colw,rowh=0.36,size=11.5,head=INK,zebra=True,bold_first=True):
    nr,nc=len(rows),len(rows[0])
    gs=sl.shapes.add_table(nr,nc,Inches(x),Inches(y),Inches(w),Inches(rowh*nr)); t=gs.table
    tblPr=gs._element.graphic.graphicData.tbl.tblPr
    for a in ("bandRow","firstRow"): tblPr.set(a,"0")
    for j,cw in enumerate(colw): t.columns[j].width=Inches(cw)
    for i,r in enumerate(rows):
        t.rows[i].height=Inches(rowh)
        for j,v in enumerate(r):
            c=t.cell(i,j); c.margin_left=c.margin_right=Inches(0.08); c.margin_top=c.margin_bottom=Inches(0.03)
            c.vertical_anchor=MSO_ANCHOR.MIDDLE
            tf=c.text_frame; tf.word_wrap=True; tf.text=""; p=tf.paragraphs[0]; run=p.add_run(); run.text=str(v)
            run.font.size=Pt(size); run.font.name=BF
            c.fill.solid()
            if i==0: c.fill.fore_color.rgb=C(head); run.font.color.rgb=C(WHITE); run.font.bold=True
            else:
                c.fill.fore_color.rgb=C(WHITE if (i%2==1 or not zebra) else "F6F1E8"); run.font.color.rgb=C(INK)
                run.font.bold=(j==0 and bold_first)
    return t
def money(v): return f"${v/1e6:.2f}M" if abs(v)>=1e6 else f"${v/1e3:,.0f}k"
SP=lambda who,secs,body:f"SPEAKER: {who}   |   TIME: {secs}\n\n{body}"

# ---------- 1 title ----------
sl=base("", "",1,dark=True,notes=SP("Lead (Speaker 1)","0:15","Introduce the team by name and role in one sentence each. Then: 'Cindershore doesn't have a speed problem. It has a night-of-the-final problem. We designed for that night.' Start the clock only after setup is done."))
rect(sl,0,0,0.35,7.5,EMBER)
text(sl,0.9,1.0,9,0.4,"BUSINESS PROFESSIONALS OF AMERICA  |  325 NETWORK DESIGN TEAM",12,True,"C9C6BF")
text(sl,0.9,2.0,11.2,2.4,["Built for the final,","not the average night."],54,True,WHITE,HF,ls=0.95)
text(sl,0.9,4.45,10.5,1.0,"A six-arena network for Cindershore Esports & Entertainment: under 5 ms on the floor, one dashboard for every site, and a stream that never goes dark.",20,False,"E4E1DB")
rect(sl,0.9,5.85,1.4,0.05,EMBER)
text(sl,0.9,6.05,10,0.4,TEAM+"   |   Presentation to the Cindershore leadership team",13,False,"C9C6BF")
# ---------- 2 customer ----------
sl=base("Cindershore is growing faster than its network can follow.","Customer profile",2,notes=SP("Lead","0:40","New York HQ, three live arenas, three more in 2027. Today each site runs ISP routers, unmanaged switches and consumer Wi-Fi. Four symptoms: latency in tournaments, uneven streams, outages at peak, and nobody can see across sites. 'Nobody can see' is the root cause: you can't fix what you can't measure.\n\nIf asked: the 2027 arenas are about 8,000 sq ft each, 64 stations, studio, VIP lounge, offices, café."))
text(sl,0.55,1.75,3.6,1.3,"6",110,True,EMBER,HF)
text(sl,2.15,2.35,2.3,0.9,["arenas by 2027,","0 shared dashboards today"],15,True,INK)
text(sl,0.55,3.55,4.4,0.3,"WHO THEY ARE",11,True,ASH)
text(sl,0.55,3.85,4.3,2.9,[ "Headquartered in New York.","Live arenas: Atlanta, Denver, Phoenix.","New in 2027: Charlotte, Sacramento, Minneapolis.","Each new site: ~8,000 sq ft, 64 gaming stations, broadcast studio, VIP lounge, offices, public café."],13.5,False,INK,ls=1.1)
rect(sl,5.3,1.75,7.5,0.04,INK)
text(sl,5.3,1.9,7,0.3,"WHAT IS BREAKING TODAY",11,True,ASH)
pains=[("High latency during tournaments","Consumer gear has no priority lanes, so a café download can sit in front of a match."),
("Streams that wobble","One shared ISP link carries the broadcast and everything else."),
("Outages at peak events","Single routers, single links, no failover. Peak night is the failure night."),
("No central view or control","Every site is a separate island. Fixing a problem means a truck roll.")]
y=2.3
for i,(a,b) in enumerate(pains):
    text(sl,5.3,y,0.6,0.6,str(i+1),26,True,EMBER,HF)
    text(sl,5.95,y+0.02,6.8,0.35,a,16,True,INK)
    text(sl,5.95,y+0.38,6.8,0.6,b,12.5,False,ASH)
    y+=1.05
rect(sl,5.3,6.55,7.5,0.42,EMBER_T)
text(sl,5.4,6.58,7.3,0.4,"What they need: reliability on event night, fair play, a clean stream, and room to grow.",13,True,EMBER,anchor=MSO_ANCHOR.MIDDLE)
# ---------- 3 objectives ----------
sl=base("Seven objectives, each one measured on commissioning day.","Objectives",3,notes=SP("Lead","0:40","Read the target column, not the whole table. 'Under 5 ms' comes from the brief; we aim for under 2 ms at the 99th percentile so there is headroom. 25 gig is per building. Every row has a test, so none of these is a promise we can't prove.\n\nNumbers to remember: 5 ms, 25 Gbps, 99.95%, 1 second, 3 seconds, 60 seconds, 30 minutes."))
rows=[["Objective","Target","How we prove it"],
["Local round-trip latency","under 5 ms (design: p99 under 2 ms)","Test sensors probe every VLAN every 5 s"],
["In-building backbone","25 Gbps or more, 2 x 25G per access switch","iperf at acceptance, port counters live"],
["Arena network availability","99.95% a year, zero match-stopping outages","Dashboard uptime report per site"],
["WAN failover","under 1 second, sessions kept","Forced fiber-cut test at each site"],
["Broadcast uptime","99.9%, backup path in under 3 seconds","Stream Watchdog from 3 cloud regions"],
["Visibility and control","One dashboard, alert to ticket in under 60 s","Synthetic fault drill each quarter"],
["Growth","128 stations or a pop-up venue, no redesign","Pop-up live in under 30 min from power-on"]]
table(sl,0.55,1.8,12.25,rows,[3.0,4.9,4.35],rowh=0.62,size=13.5)
# ---------- 4 architecture ----------
sl=base("Two of everything that matters, with a 25G spine under the floor.","Network architecture",4,notes=SP("Architect (Speaker 2)","1:00","Walk top to bottom. ISPs: two 5-gig business circuits on different paths, plus a third dedicated to the broadcast and a 5G bonder as the last resort. Firewalls in a pair. Two core switches that act as one and back each other up. Every access switch connects to both cores at 25 gig, so one cable or switch can die and nothing notices. Match servers sit inside the building, which is why the tournament doesn't depend on the internet.\n\nIf asked why 5 gig and not 10: the 25 gig requirement is inside the building; the ISP only carries guests, office and the stream, which budget to under 1 Gbps."))
img(sl,crop("02-site-topology",bottom=885),0.45,1.6,12.5,5.4)
# ---------- 5 segmentation + QoS ----------
sl=base("Nine segments, deny by default, and one lane that always wins.","Segmentation and quality of service",5,notes=SP("Architect","0:50","Left: nine VLANs, each its own routing instance on the core. The default is no. Gaming can only talk to match servers, and only on the game's ports. Right: six traffic classes. Match traffic is marked EF and gets a strict-priority queue, so even a full café can't add a microsecond to a game packet.\n\nLatency story: four switch hops cost about 0.1 ms in total. Typical round trip is 0.6 ms against a 5 ms ceiling (appendix: sequence diagram)."))
vl=[("10","Tournament gaming",EMBER),("20","Broadcast",SEA),("30","VIP lounge",GOLD),("40","Admin offices",INK),("50","Public café Wi-Fi",ASH),("60","Building / IoT",ASH),("70","Management",INK),("80","Match servers",EMBER),("99","Quarantine",ASH)]
y=1.75
for v,n,c in vl:
    r=rect(sl,0.55,y,0.62,0.44,c); text(sl,0.55,y+0.02,0.62,0.4,v,15,True,WHITE,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
    rect(sl,1.17,y,3.0,0.44,WHITE,RULE,0.75); text(sl,1.27,y+0.02,2.9,0.4,n,13.5,True,INK,anchor=MSO_ANCHOR.MIDDLE)
    y+=0.5
text(sl,0.55,6.3,3.7,0.7,"Pattern 10.<site>.<vlan>.0/24. Charlotte is 10.40.x.x. Guest Wi-Fi gets a /22 and client isolation.",11,False,ASH)
rows=[["Class","DSCP","Carries","Treatment"],
["Real-time game","EF 46","match traffic, Dante audio","strict priority, policed at 30%"],
["Broadcast video","AF41","NDI, SRT","35% guaranteed"],
["Network control","CS6","routing, management","5% reserved"],
["Business","AF21","admin, VIP","20% weighted"],
["Default","0","everything else","10% remainder"],
["Scavenger","CS1","café guests","capped, yields to all"]]
table(sl,4.7,1.75,8.1,rows,[1.7,0.9,2.7,2.8],rowh=0.46,size=12.5)
rect(sl,4.7,5.15,8.1,1.7,EMBER_T)
text(sl,4.9,5.22,7.8,0.3,"THE LATENCY BUDGET",11,True,EMBER)
text(sl,4.9,5.52,7.8,1.3,[[("0.6 ms",{"size":30,"bold":True,"color":EMBER,"font":HF}),("  typical round trip on the floor",{"size":14,"bold":True})],"NIC and OS 0.30  |  four switch hops 0.10  |  server queue 0.20. Ceiling 5 ms. Amber at 3 ms, red at 5 ms, on-call paged."],13,False,INK)
# ---------- 6 WAN ----------
sl=base("Six arenas, one network, one screen in New York.","Centralized management and SD-WAN",6,notes=SP("Architect","0:45","Every site builds encrypted tunnels over both ISPs back to New York and to two cloud hubs, so if New York has a bad day the arenas still reach each other. Traffic is steered by what it needs: games take the lowest latency path, the stream is pinned to its own circuit, guests break out locally and never touch the overlay.\n\nManagement: one cloud dashboard for switches and APs, one firewall manager, one SIEM. Alert to ticket in under 60 seconds. A pop-up venue joins the same fabric with zero-touch provisioning."))
img(sl,crop("05-wan-sdwan"),0.5,1.55,8.6,5.5)
text(sl,9.35,1.65,3.6,0.3,"ONE PANE OF GLASS",11,True,ASH)
items=[("Cloud-managed switches + APs","live dashboards, config templates, firmware windows"),("SD-WAN controller","per-app steering, 500 ms probes, failover under 1 s"),("Firewall manager + analyzer","one policy, six sites, full logs"),("SIEM + paging","alert, ticket and phone call inside 60 s"),("Event Mode","one switch freezes changes and tightens alerts before a final")]
y=2.0
for a,b in items:
    rect(sl,9.35,y+0.05,0.07,0.7,EMBER)
    text(sl,9.55,y,3.4,0.3,a,13.5,True,INK); text(sl,9.55,y+0.3,3.4,0.55,b,11.5,False,ASH); y+=0.96
# ---------- 7 security ----------
sl=base("Nobody gets in because of where they are. Everyone is checked, every time.","Security, zero trust and remote support",7,notes=SP("Security (Speaker 3)","0:45","Five layers. Edge: next-gen firewall pair with IPS, plus DDoS scrubbing from the ISP and rate limits on the box. Identity: 802.1X on the wire and Wi-Fi, SSO with MFA for people. Network: micro-segmentation, deny by default. Remote: zero-trust access to a jump host, no flat VPN. Visibility: everything to the SIEM, admin sessions recorded.\n\nRBAC: eight roles; a tournament operator can flip Event Mode and nothing else. Break-glass account is sealed and alarmed.\n\nIf asked about IPS vs latency: IPS is on at the edge for north-south traffic; gaming traffic is switched inside the building and never crosses the firewall."))
layers=[("EDGE","Firewall HA pair, IPS, ISP DDoS scrubbing, local rate limits"),("IDENTITY","802.1X wired + Wi-Fi, SSO + MFA, device certificates"),("NETWORK","VRF micro-segmentation, deny by default, DHCP snooping, DAI"),("REMOTE","ZTNA to a jump host, 15-minute SSH certs, no flat VPN"),("VISIBILITY","SIEM, session recording, break-glass alarm")]
y=1.75
for i,(a,b) in enumerate(layers):
    rect(sl,0.55,y,1.5,0.82,INK if i%2==0 else "3A4045")
    text(sl,0.55,y,1.5,0.82,a,12,True,WHITE,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
    rect(sl,2.05,y,4.2,0.82,WHITE,RULE,0.75); text(sl,2.17,y,4.0,0.82,b,12.5,False,INK,anchor=MSO_ANCHOR.MIDDLE)
    y+=0.92
rows=[["Role","Can do","Cannot do"],
["Network Admin","everything, approves changes","(two-person rule on firewall policy)"],
["Network Engineer","site-scoped switch + AP config","firewall policy, other sites"],
["Security Analyst","firewall policy, logs, IPS","switch port changes"],
["NOC Analyst","read all, acknowledge alerts","change config"],
["Tournament Operator","toggle Event Mode, QoS profile","anything else"],
["Broadcast Engineer","VLAN 20 view, stream stats","other VLANs"],
["Site Manager","guest vouchers, site dashboard","config"],
["Auditor / Vendor","read-only, or time-boxed with approval","standing access"]]
text(sl,6.65,1.45,6,0.3,"ROLE-BASED ACCESS CONTROL",11,True,ASH)
table(sl,6.65,1.75,6.15,rows,[1.65,2.5,2.0],rowh=0.55,size=11)
# ---------- 8 resilience & scale ----------
sl=base("Break any one thing and the match keeps running.","Redundancy and scalability",8,notes=SP("Security / Cloud (Speaker 3)","0:45","Left is 'what if': core, firewall, carrier, power, broadcast circuit, even New York. Each has an answer measured in seconds. Matches don't depend on the WAN at all, because game servers and local DHCP, DNS and NTP live in the building.\n\nRight is growth: doubling to 128 stations is two more access switches, a wider VLAN and cable we already pulled with 25% spare. About $34k per arena. Pop-up venues join through a pre-staged kit in under 30 minutes."))
rows=[["If this fails","What happens","Recovery"],
["Core switch","Partner takes over, VSX keeps both active","under 500 ms"],
["Firewall","Standby takes over, sessions synced","under 1 s"],
["Carrier 1 or 2","SD-WAN moves flows, BFD detects","under 1 s"],
["Power feed","Dual UPS, ~15 min, generator tie-in","none seen"],
["Circuit C (stream)","Auto-switch to bonded 5G backup","under 3 s"],
["New York HQ","Cloud hubs keep arenas connected","automatic"],
["Whole WAN","Island mode: local servers, DHCP, DNS","matches go on"]]
table(sl,0.55,1.75,7.4,rows,[1.75,3.9,1.75],rowh=0.58,size=12.5)
rect(sl,8.3,1.75,4.5,4.64,SAND)
text(sl,8.5,1.85,4.1,0.3,"GROWTH PATH",11,True,EMBER)
text(sl,8.5,2.2,4.1,0.7,[[("64 to 128",{"size":34,"bold":True,"color":INK,"font":HF}),(" stations",{"size":14,"bold":True})]],14)
text(sl,8.5,3.0,4.1,2.0,["+2 access switches, +64 drops","Widen VLAN 10 from /24 to /23","Spare 25G core ports already cabled","About $34k per arena, about 1 day on site"],12.5,False,INK,ls=1.15)
rect(sl,8.5,4.55,4.1,0.03,INK)
text(sl,8.5,4.65,4.1,0.3,"POP-UP VENUES",11,True,EMBER)
text(sl,8.5,4.95,4.1,1.4,["Road-case kit: firewall, 2 switches, 4 APs, 5G, UPS.","Plug in, zero-touch join, self-test.","32 stations per kit, 64 with a second switch."],12.5,False,INK,ls=1.15)
# ---------- 9 broadcast ----------
sl=base("The stream has its own VLAN, circuit, firewall zone and backup.","Broadcast and streaming",9,notes=SP("Broadcast and Finance (Speaker 4)","0:45","Left to right: four 4K cameras, observer PCs, audio and graphics into two 10-gig switches. NDI inside the studio is about 1 Gbps on 10-gig ports. Two encoders: 4K at 35 Mbps and a 1080p backup. They leave through their own firewall zone onto Circuit C, a dedicated 1 Gbps line from a different carrier. If loss passes 1%, the encoder flips to bonded 5G and a different CDN ingest in under three seconds. Viewers see a resolution change, not a black screen.\n\nPublic traffic can't reach Circuit C: policy routing. Peak egress budgeted at about 110 Mbps, 11% of the circuit."))
img(sl,crop("06-broadcast-path"),0.5,1.55,12.4,5.5)
# ---------- 10 value added ----------
sl=base("Five extras that turn a network into something sponsors can see.","Value-added services",10,notes=SP("Broadcast and Finance","0:30","Quick pass. Fair Play latency board: players, referees and sponsors see live latency per station, which is a trust feature. Event Mode: one switch before a final. Stream Watchdog: we find out the stream stalled before the chat does. Pop-up kit: new revenue. VIP premium lane: a product the sales team can sell."))
vas=[("Fair Play latency board","Live per-station latency on the referee screen and a post-match report for sponsors.",EMBER),
("Event Mode","One switch before a final: change freeze, tighter alerts, tournament QoS profile, guest cap.",SEA),
("Stream Watchdog","Synthetic viewers in three cloud regions. We hear about a stall before the chat does.",GOLD),
("Pop-up venue kit","Ship a case, plug in, live in 30 minutes. A new revenue line, same security.",INK),
("VIP premium lane","Per-user speed floor and priority Wi-Fi 6E SSID, sold as a package.",EMBER)]
pos=[(0.55,1.75,6.0,1.5),(6.8,1.75,6.0,1.5),(0.55,3.45,4.0,1.9),(4.75,3.45,4.0,1.9),(8.95,3.45,3.85,1.9)]
for (a,b,c),(x,y,w,h) in zip(vas,pos):
    rect(sl,x,y,w,h,WHITE,RULE,0.75); rect(sl,x,y,0.09,h,c)
    text(sl,x+0.25,y+0.12,w-0.4,0.4,a,17,True,INK,HF); text(sl,x+0.25,y+0.62,w-0.4,h-0.7,b,13,False,ASH)
rect(sl,0.55,5.65,12.25,0.8,EMBER_T)
text(sl,0.75,5.65,11.9,0.8,"Each one rides on what the design already has: telemetry, templates and the SD-WAN fabric. None needs new hardware.",14,True,EMBER,anchor=MSO_ANCHOR.MIDDLE)
# ---------- 11 options ----------
sl=base("Three packages, matched to how much risk Cindershore will carry.","Options and risk tolerance",11,notes=SP("Broadcast and Finance","0:55","We recommend B. A is cheaper but a core failure costs about 30 minutes while someone swaps a spare; for a sponsored final, that's the risk Cindershore shouldn't carry. C is for a flagship that needs on-site staff and 100-gig; it can be bought later as an upgrade of B.\n\nNote: A and C prices are scaled from B by the differences listed; itemize in the written proposal."))
cols=[("A  ESSENTIAL",money(m["pkgA"]),"Lowest cost, accepts more risk",["One core + stacked access switches","Single firewall + warm spare","2 ISPs; stream shares link with 5G backup","No pop-up kits"],"Core failure = about 30 min to swap. Choose if budget is the hard limit.",ASH),
("B  RECOMMENDED",money(m["capex_total"]),"Balanced. Every requirement met",["VSX core pair, dual-homed access","Firewall HA pair, SD-WAN, IPS","3 carriers + bonded 5G","2 pop-up kits, NOC dashboards"],"No single failure stops a match or the stream. Payback about 2.6 years.",EMBER),
("C  PREMIUM",money(m["pkgC"]),"Flagship arena standard",["100G core, 2.5G gaming stations","3 diverse ISPs at every arena","On-site spares and an on-site engineer on event days","24x7 managed NOC"],"Lowest risk. Choose for national-broadcast events.",SEA)]
x=0.55
for t,p,sub,bul,foot,c in cols:
    hh=5.0; rec=(t.startswith("B"))
    rect(sl,x,1.75+(0 if rec else 0.25),3.95,hh-(0 if rec else 0.25),WHITE,c,2.5 if rec else 1)
    rect(sl,x,1.75+(0 if rec else 0.25),3.95,0.5,c)
    text(sl,x+0.15,1.75+(0 if rec else 0.25),3.7,0.5,t,13,True,WHITE,anchor=MSO_ANCHOR.MIDDLE)
    y0=1.75+(0 if rec else 0.25)
    text(sl,x+0.15,y0+0.6,3.7,0.7,p,34,True,INK,HF)
    text(sl,x+0.15,y0+1.25,3.7,0.4,sub,12.5,True,c if c!=ASH else INK)
    text(sl,x+0.15,y0+1.75,3.7,1.8,["•  "+b for b in bul],12.5,False,INK,ls=1.15)
    rect(sl,x+0.15,y0+3.5,3.65,0.02,RULE)
    text(sl,x+0.15,y0+3.58,3.7,1.1,foot,12,False,ASH,italic=True)
    x+=4.15
text(sl,0.55,6.8,12,0.3,"Upfront capital cost, all six arenas + HQ + pop-up kits. Planning estimates; vendor and carrier quotes in the written proposal.",10.5,False,ASH)
# ---------- 12 ROI ----------
sl=base(f"{money(m['capex_total'])} up front. About 2.6 years to pay it back.","Cost estimate and ROI",12,notes=SP("Broadcast and Finance","0:40","Capital: $1.84M across six arenas, HQ and pop-up kits; $1.63M after we subtract the consumer gear Cindershore would have bought anyway. Running cost $1.04M a year gross, $0.76M net of what they pay today. Benefits at full ramp: $1.71M a year, mostly avoided outage cost, sponsor retention, stream revenue, VIP and café.\n\nBe upfront: these benefit numbers are our assumptions, listed in the proposal, for Cindershore to replace with their incident logs. Break-even is about 68% of the base benefits. Below that it doesn't pay back in five years."))
rows=[["Capital (one-time)","Cost"]]+[[k,money(v)] for k,v in m["capex"].items()]+[["Total capital",money(m["capex_total"])]]
table(sl,0.55,1.75,4.6,rows,[3.2,1.4],rowh=0.42,size=12)
rows=[["Yearly running cost","Cost"],["Carriers, DDoS, licences, support (6 sites)",money(6*m["site_opex_total"])],["Central tools + cloud hubs",money(sum(v for k,v in m["central_opex"].items() if not k.startswith(("Network eng","Security eng","Managed","Training"))))],["People: 2 engineers, NOC, training",money(sum(v for k,v in m["central_opex"].items() if k.startswith(("Network eng","Security eng","Managed","Training"))))],["Gross",money(m["gross_opex"])],["Net of today's spend",money(m["net_opex"])]]
table(sl,0.55,4.4,4.6,rows,[3.2,1.4],rowh=0.4,size=12)
cd=CategoryChartData(); cd.categories=["Start","Y1","Y2","Y3","Y4","Y5"]
for k,lab in (("Optimistic (130%)","Optimistic"),("Base","Base"),("Conservative (70% of benefits)","Conservative 70%")):
    cd.add_series(lab,[round(v/1e6,2) for v in m["scenarios"][k]["cum"]])
gf=sl.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS,Inches(5.5),Inches(1.7),Inches(7.3),Inches(4.1),cd); ch=gf.chart
ch.has_legend=True; ch.legend.position=XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout=False; ch.legend.font.size=Pt(11)
ch.has_title=True; ch.chart_title.text_frame.text="Cumulative net cash, $ millions"; ch.chart_title.text_frame.paragraphs[0].runs[0].font.size=Pt(12); ch.chart_title.text_frame.paragraphs[0].runs[0].font.bold=True
for s_,col,wd in zip(ch.plots[0].series,(SEA,EMBER,ASH),(2.25,3.5,2.25)):
    s_.format.line.color.rgb=C(col); s_.format.line.width=Pt(wd); s_.smooth=False
    s_.marker.style=XL_MARKER_STYLE.CIRCLE; s_.marker.size=7; s_.marker.format.fill.solid(); s_.marker.format.fill.fore_color.rgb=C(col); s_.marker.format.line.color.rgb=C(col)
ch.value_axis.tick_labels.font.size=Pt(10); ch.category_axis.tick_labels.font.size=Pt(10)
ch.value_axis.major_gridlines.format.line.color.rgb=C("E7E1D6")
from pptx.enum.chart import XL_TICK_LABEL_POSITION
ch.category_axis.tick_label_position=XL_TICK_LABEL_POSITION.LOW
b=m["scenarios"]["Base"]
stats=[("2.6 yr","payback, base case"),(f"+${b['npv']/1e6:.2f}M","5-year NPV at 8%"),("68%","of benefits needed to break even")]
x=5.5
for a,c in stats:
    rect(sl,x,5.95,2.35,0.9,SAND); text(sl,x+0.1,5.97,2.2,0.5,a,22,True,EMBER,HF); text(sl,x+0.1,6.45,2.2,0.4,c,11,False,INK); x+=2.47
# ---------- R1 twist ----------
sl=base("TWIST SLIDE: fill in during the 30-minute prep (delete if unused)","Revision for the added element",13,notes="PREP-ROOM SCRIPT (30 min)\n0-3 min: read the twist aloud, Lead restates it in one sentence.\n3-10: each member answers 'what does this change in my area?' on a sticky note.\n10-20: Architect + Security decide the design change; Finance prices the delta using the model sheet.\n20-26: fill this slide. Cut slide 10 to buy 45 seconds. Compress slide 5 to the QoS table only.\n26-30: one full run-through with a timer.\nThe 4 boxes below are the whole answer: What changed / What it touches / What we change / What it costs and risks.")
rect(sl,0.55,1.7,12.25,0.08,EMBER)
bx=[("1  WHAT CHANGED","[one sentence, in the judge's words]"),("2  WHAT IT TOUCHES","[slides and diagrams affected: topology, WAN, QoS, BOM...]"),("3  WHAT WE CHANGE","[specific devices, VLANs, circuits, settings]"),("4  COST, RISK, TIME","[capex delta, opex delta, schedule, new risk and its fix]")]
for i,(a,b) in enumerate(bx):
    x=0.55+(i%2)*6.2; y=2.0+(i//2)*2.4
    rect(sl,x,y,6.05,2.2,WHITE,EMBER,1.5,); text(sl,x+0.2,y+0.15,5.6,0.35,a,13,True,EMBER); text(sl,x+0.2,y+0.65,5.6,1.4,b,15,False,ASH,italic=True)
# ---------- 14 roadmap & close ----------
sl=base("Start with one pilot arena, then roll the pattern out.","Implementation, short- and long-range goals",14,notes=SP("Lead","0:40","Phase 1: HQ hub and cloud hubs, then Atlanta as the pilot, because it is a live site where we learn the most. Phase 2: Denver and Phoenix in their off-season. Phase 3: the three new arenas are built to spec as they open, so they never see the patchwork. Phase 4: pop-up kits.\n\nShort-range goals are in the next 12 months. Long-range: 128 stations, 10 or more pop-ups a year, Wi-Fi 7 and 100G refresh in year five.\n\nClose: ask for approval of Package B and the Atlanta pilot. 'Thank you. We'd love your questions.' Stop. Let judges talk."))
phases=[("1","HQ hub + cloud hubs, Atlanta pilot","Q1 to Q2 2027"),("2","Denver and Phoenix retrofits","off-season, Q2 to Q3"),("3","Charlotte, Sacramento, Minneapolis built to spec","as each opens, 2027"),("4","Pop-up kits, Event Mode, latency board","Q4 2027")]
x=0.55
for n,a,b in phases:
    rect(sl,x,1.8,2.95,1.55,WHITE,RULE,0.75,MSO_SHAPE.PENTAGON if False else MSO_SHAPE.RECTANGLE)
    text(sl,x+0.12,1.82,0.6,0.6,n,30,True,EMBER,HF); text(sl,x+0.7,1.95,2.2,0.9,a,12.5,True,INK); text(sl,x+0.12,2.95,2.7,0.35,b,11,False,ASH)
    x+=3.1
rect(sl,0.55,3.6,5.95,2.6,SAND); rect(sl,6.85,3.6,5.95,2.6,SAND)
text(sl,0.75,3.68,5.5,0.3,"SHORT-RANGE (NEXT 12 MONTHS)",11,True,EMBER)
text(sl,0.75,4.0,5.6,2.2,["•  All six arenas on one dashboard and one policy","•  Every live arena through a forced-failure test","•  New arenas meet every target on opening night","•  Baseline data: latency, uptime, stream health"],13,False,INK,ls=1.15)
text(sl,7.05,3.68,5.5,0.3,"LONG-RANGE (1 TO 5 YEARS)",11,True,EMBER)
text(sl,7.05,4.0,5.6,2.2,["•  128-station capacity, no redesign","•  10 or more pop-up events a year","•  Publish a Fair Play latency certificate for sponsors","•  Year-5 refresh: Wi-Fi 7, 100G core, 2.5G stations"],13,False,INK,ls=1.15)
rect(sl,0.55,6.4,12.25,0.55,INK)
text(sl,0.75,6.4,11.9,0.55,"Our ask: approve Package B and the Atlanta pilot.  Thank you. We would love your questions.",15,True,WHITE,anchor=MSO_ANCHOR.MIDDLE)
# ---------- appendix ----------
sl=base("", "",15,dark=True,notes="APPENDIX. Use these to answer questions. Do not present them.")
rect(sl,0,0,0.35,7.5,EMBER)
text(sl,0.9,2.8,10,1.2,"Appendix",54,True,WHITE,HF); text(sl,0.9,4.1,10,0.6,"Floor plan, policy matrix, sequence diagrams, bill of materials, assumptions",18,False,"C9C6BF")
ap=[("Floor plan and cable routes","03-floor-plan","Q: how do you cable it? 160 drops, 3 tray routes, worst run about 30 m."),
("VLAN plan and policy matrix","04-segmentation","Q: who can talk to whom? Matrix and addressing."),
("Sequence: one game packet","07-seq-match-packet","Q: how do you hit 5 ms? Budget about 0.6 ms."),
("Sequence: ISP failure","08-seq-isp-failover","Q: what happens when a carrier dies?"),
("Sequence: zero-trust remote admin","09-seq-zero-trust-admin","Q: how does remote support stay safe?"),
("Sequence: stream failover","10-seq-stream-failover","Q: what if the stream link degrades?"),
("Sequence: pop-up venue","11-seq-popup-venue","Q: how fast can we add a venue?"),
("Work plan","12-work-plan","Q: how will the team deliver this?")]
for i,(t,f,nt) in enumerate(ap):
    sl=base(t,"Appendix A"+str(i+1),16+i,notes=nt)
    img(sl,crop(f),0.5,1.5,12.4,5.55)
# BOM slide
sl=base("Bill of materials for one new arena, by category.","Appendix: cost detail",24,notes="Per-arena BOM. Retrofit arenas use the same list with 40% less cabling and $12k migration. Contingency 10%.")
cat={}
for it,ref,q,p,c,e in m["bom"]: cat.setdefault(c,[]).append((it,ref,q,p,e))
rows=[["Category","Representative items (reference class)","Subtotal"]]
for c,lst in cat.items():
    rows.append([c,"; ".join(f"{q}x {it.split(',')[0]}" if q>1 else it.split(',')[0] for it,ref,q,p,e in lst[:3])+("..." if len(lst)>3 else ""),money(sum(e for *_,e in lst))])
sub=sum(e for *_,e in [x for l in cat.values() for x in l])
rows.append(["Contingency 10%","",money(sub*0.1)]); rows.append(["Total, one new arena","",money(m["new_site"])])
table(sl,0.55,1.7,12.25,rows,[2.2,8.2,1.85],rowh=0.5,size=12.5)
text(sl,0.55,6.45,12.2,0.6,"All prices are planning estimates from list-price ranges, not quotes. Reference classes are examples (Aruba CX, FortiGate, Aruba APs); the written proposal lists the exact model numbers and cites each source.",11,False,ASH,italic=True)
prs.save("../presentation/Cindershore_Network_Design_Deck.pptx"); print("saved",len(prs.slides._sldIdLst))
