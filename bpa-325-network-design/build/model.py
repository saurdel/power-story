"""Cindershore financial model. Every figure is a PLANNING ESTIMATE - replace with vendor/carrier quotes
and cite them on the Works Cited page before submission."""
import json

# ---------- per-arena bill of materials: (item, reference class, qty, unit price, category) ----------
BOM = [
 ("Core switch, 25G/100G L3, VSX pair",            "Aruba CX 8360-32Y4C class",      2, 22000, "Switching"),
 ("Tournament-floor access, 48p 1G PoE+, 4x SFP56","Aruba CX 6300M 48p class",       2,  6800, "Switching"),
 ("Broadcast access, 24p 1/2.5/5/10G, 4x SFP56",   "Aruba CX 6300M 24p SmartRate",   2,  7900, "Switching"),
 ("Office / VIP / IoT access, 48p PoE+",           "Aruba CX 6200F 48p class",       2,  4200, "Switching"),
 ("SFP28 / SFP+ optics and DAC cables (lot)",      "25G SR, 10G SR, DAC",            1,  6500, "Switching"),
 ("Next-gen firewall, HA pair (SD-WAN, IPS)",      "FortiGate 200G class",           2,  8500, "Security / WAN"),
 ("Bonded 5G router for stream backup",            "Peplink-class 5G bonding",       1,  3200, "Security / WAN"),
 ("Out-of-band console + LTE management",         "Opengear-class",                 1,  1200, "Security / WAN"),
 ("Wi-Fi 6E/7 access points",                      "Aruba AP-635 / 735 class",      10,  1150, "Wireless"),
 ("Synthetic test sensors (latency / Wi-Fi)",      "Aruba UXI class",                4,   300, "Wireless"),
 ("Tournament match servers, 25G NIC",             "1U rack server",                 2,  7500, "Compute"),
 ("Cat6A drops, installed and certified",          "160 drops @ $260",             160,   260, "Cabling"),
 ("OM4 fiber backbone, terminations (lot)",        "12-strand OM4",                  1,  7500, "Cabling"),
 ("Patch panels, cords, labeling (lot)",           "Cat6A + LC",                     1,  6000, "Cabling"),
 ("42U enclosed MDF rack",                         "",                               1,  2400, "Racks / power"),
 ("12U wall-mount IDF racks",                      "studio + cafe/office",           2,  1000, "Racks / power"),
 ("Metered PDUs",                                  "",                               4,   550, "Racks / power"),
 ("Online rack UPS 3 kVA (MDF)",                   "",                               2,  3000, "Racks / power"),
 ("Online rack UPS 1.5 kVA (IDF)",                 "",                               2,  1400, "Racks / power"),
 ("Cable management, labels, misc",                "",                               1,  1500, "Racks / power"),
 ("Install, configure, commission, acceptance test","",                              1, 30000, "Services"),
 ("RF survey (predictive + post-install)",         "",                               1,  4500, "Services"),
 ("Project management",                            "",                               1,  8000, "Services"),
 ("Spares kit (switch, 2 APs, optics)",            "",                               1,  9000, "Services"),
]
CONTINGENCY = 0.10

def site_capex(retrofit=False):
    rows=[]
    for it,ref,q,p,cat in BOM:
        ext=q*p
        if retrofit and cat=="Cabling" and it.startswith("Cat6A"): ext=round(ext*0.6)   # reuse part of plant
        rows.append((it,cat,ext))
    sub=sum(r[2] for r in rows)
    if retrofit: sub+=12000                                                              # cutover / migration
    return sub, round(sub*CONTINGENCY)

new_sub,new_cont = site_capex(False)
ret_sub,ret_cont = site_capex(True)
HQ_CAPEX = {"HQ hub firewall HA pair (SD-WAN hub)":56000,"HQ edge switches (pair)":18000,"NOC displays + workstations":12000}
POPUP    = {"Pop-up kit x2 (70G-class FW, 2 switches, 4 APs, 5G, road case, UPS)":2*16500}
hq_sub=sum(HQ_CAPEX.values()); pop_sub=sum(POPUP.values())

capex = {
 "New arenas (CLT, SAC, MSP) x3": 3*(new_sub+new_cont),
 "Retrofit arenas (ATL, DEN, PHX) x3": 3*(ret_sub+ret_cont),
 "HQ hub + NOC": round(hq_sub*1.1),
 "Pop-up venue kits x2": round(pop_sub*1.1),
}
capex_total=sum(capex.values())

# ---------- annual operating costs ----------
hw_active = sum(q*p for it,ref,q,p,cat in BOM if cat in("Switching","Security / WAN","Wireless","Compute"))
site_opex = {
 "ISP circuits (5G DIA + 5G DIA + 1G broadcast DIA + 5G SIMs)": 12*(2200+2000+1100+400),
 "ISP DDoS mitigation add-on": 6000,
 "Cloud-managed switch/AP subscriptions": 8*280+10*170,
 "Firewall security + SD-WAN subscription (HA pair)": 2*3800,
 "Hardware support (12% of active hardware)": round(hw_active*0.12),
 "Sensors, spares top-up, misc": 1500,
}
site_opex_total=sum(site_opex.values())
central_opex = {
 "Identity, NAC and ZTNA licensing": 36000,
 "SIEM / log retention": 28000,
 "Central firewall manager + analyzer": 14000,
 "Cloud SD-WAN hubs (2 regions) + transit": 19200,
 "Managed NOC (after-hours alert triage)": 48000,
 "Network engineer, 1 FTE loaded": 125000,
 "Security engineer, 1 FTE loaded": 135000,
 "Training + certification": 12000,
}
central_total=sum(central_opex.values())
gross_opex = 6*site_opex_total+central_total
# what Cindershore already pays today for the patchwork (avoided)
baseline_opex_offset = 6*(12*2400 + 18000)       # consumer ISP service + emergency callouts per site
net_opex = gross_opex-baseline_opex_offset
baseline_capex_offset = 6*35000                   # consumer routers/APs they would otherwise buy or replace

# ---------- benefits (per arena per year, base case) ----------
BEN = {
 "Avoided outage cost (refunds, make-goods, overtime)": 110*(0.08-0.01)*18000,   # events * (outage rate drop) * cost
 "Stream audience and ad/sponsor revenue lift (+10%)":   40000,
 "Sponsor retention (3% of $1.2M)":                      36000,
 "VIP premium-connectivity packages":                    25000,
 "Cafe dwell time and spend":                            20000,
}
ben_site=sum(BEN.values())
POPUP_BEN = 10*15000          # 10 pop-up events/yr x $15k net margin
base_annual = 6*ben_site+POPUP_BEN
RAMP=[0.60,0.90,1.0,1.0,1.0]; GROW=[1,1,1.03,1.0609,1.0927]
def flows(scale):
    cum=-(capex_total-baseline_capex_offset); out=[cum]; rows=[]
    for y in range(5):
        b=base_annual*scale*RAMP[y]*GROW[y]
        net=b-net_opex
        cum+=net; out.append(cum); rows.append((y+1,b,net_opex,net,cum))
    return rows,out
def payback(cum):
    for i in range(1,len(cum)):
        if cum[i]>=0 and cum[i-1]<0: return (i-1)+(-cum[i-1])/(cum[i]-cum[i-1])
    return None
def npv(rows,rate=0.08,initial=None):
    initial = initial if initial is not None else capex_total-baseline_capex_offset
    return -initial+sum(r[3]/(1+rate)**r[0] for r in rows)
res={}
for name,s in (("Conservative (70% of benefits)",0.7),("Base",1.0),("Optimistic (130%)",1.3)):
    rows,cum=flows(s); res[name]=dict(rows=rows,cum=cum,payback=payback(cum),npv=npv(rows),
        roi5=(cum[-1])/(capex_total-baseline_capex_offset))
# ---------- design packages (risk-tolerance options) ----------
net_capex=capex_total-baseline_capex_offset
pkgA = round(capex_total*0.70); pkgC=round(capex_total*1.28)
out=dict(new_site=new_sub+new_cont, retro_site=ret_sub+ret_cont, capex=capex, capex_total=capex_total,
  baseline_capex_offset=baseline_capex_offset, net_capex=net_capex,
  site_opex=site_opex, site_opex_total=site_opex_total, central_opex=central_opex, central_total=central_total,
  gross_opex=gross_opex, baseline_opex_offset=baseline_opex_offset, net_opex=net_opex,
  ben=BEN, ben_site=ben_site, popup_ben=POPUP_BEN, base_annual=base_annual,
  scenarios={k:dict(payback=v["payback"],npv=v["npv"],roi5=v["roi5"],cum=v["cum"],rows=v["rows"]) for k,v in res.items()},
  pkgA=pkgA, pkgC=pkgC,
  bom=[(it,ref,q,p,cat,q*p) for it,ref,q,p,cat in BOM])
json.dump(out,open("model.json","w"),indent=1)
if __name__=="__main__":
    for k in ("new_site","retro_site","capex_total","net_capex","site_opex_total","central_total","gross_opex","net_opex","ben_site","base_annual","pkgA","pkgC"): print(k,round(out[k]))
    for k,v in res.items(): print(k,"payback",v["payback"],"npv",round(v["npv"]),"roi5",round(v["roi5"],2),[round(c) for c in v["cum"]])
