# Design and Deployment Specification

Source material for the **Design & Deployment (50 pts)** block and the four 20-point technical rows. Model numbers are *reference classes* (examples of a product tier); replace each with the exact part you price and cite the datasheet. Numbers here are design targets to be proven by the acceptance tests in section 13.

Design philosophy, one sentence: **break any one thing and the match keeps running.**

---

## 1. Structure per arena

| Layer | Qty | Reference class | Job |
|---|---:|---|---|
| Core | 2 | 25G/100G L3 switch (CX 8360-32Y4C class), VSX active-active | Gateway for every VLAN, VRF routing, 2 x 100G inter-switch link |
| Tournament access | 2 | 48p 1G PoE+, 4 x SFP56 (CX 6300M 48p class) | 64 stations + 12 observer/caster/referee/spare ports |
| Broadcast access | 2 | 24p 1/2.5/5/10G, 4 x SFP56 (CX 6300M 24p SmartRate class) | Studio: cameras, encoders, Dante audio, observers |
| Office/VIP/IoT access | 2 | 48p PoE+ (CX 6200F class) | APs, offices, VIP, IoT/BMS |
| Firewall | 2 | NGFW HA, about 10 Gbps threat throughput (FortiGate 200G class) | Edge, IPS, DDoS limits, SD-WAN |
| Wi-Fi | 10 | Wi-Fi 6E/7 AP (AP-635/735 class) | Café, VIP, offices, studio, spectator zone |
| Match servers | 2 | 1U, 25G NIC | Local game servers, anti-cheat, DHCP/DNS/NTP cache |
| Bonded 5G | 1 | 4-SIM bonding router | Stream backup + out-of-band |
| Test sensors | 4 | synthetic RTT / Wi-Fi sensors | Probe every VLAN, every 5 s |
| UPS | 2 + 2 | 3 kVA + 1.5 kVA online | A/B feeds, about 15 min |

**Port budget per core (32 x 25G + 4 x 100G):** 6 access uplinks + 2 firewall + 2 server + 1 ISL (100G) = 10 of 32 25G ports used. **69% spare** for the doubling.

**Uplinks:** tournament and broadcast access: 2 x 25G (one to each core) = 50 Gbps per switch, 25 Gbps still available after any single failure. Office: 2 x 10G. Firewall to core: 2 x 10G LACP (ISP side is 5G).

## 2. Bandwidth tiers and services

| Tier | VLAN | Service | Guarantee | Cap | Queue |
|---|---|---|---|---|---|
| 1 Tournament Critical | 10, 80 | Match traffic and servers, local | strict priority, up to 30% of any link | none inside building; WAN allowlist only | EF 46 |
| 2 Broadcast Live | 20 | NDI, SRT, audio, Circuit C | 35% internal; Circuit C 1 Gbps dedicated | none | AF41 / EF (Dante) |
| 3 Operations | 40, 70 | Staff, management | 20% (business), 5% (control) | admin 500 Mbps; mgmt 100 Mbps | AF21 / CS6 |
| 4 VIP Premium | 30 | Premium Wi-Fi and wired | 25 Mbps floor per user | 150 Mbps per user | AF21 |
| 5 Public Café | 50 | Guest Wi-Fi | none | 25 Mbps per client; 1 Gbps total (500 Mbps in Event Mode) | CS1 scavenger |
| IoT / BMS | 60 | Building systems | 10 Mbps | 50 Mbps total | default |

Priority queue is **policed**, not unlimited, so a misbehaving flow can't starve the other classes.

## 3. VLAN, VRF and IP plan

Pattern `10.<site>.<vlan>.0/24`. HQ 10.0, Atlanta 10.10, Denver 10.20, Phoenix 10.30, Charlotte 10.40, Sacramento 10.50, Minneapolis 10.60. Pop-up: 10.100.0.0/14. Overlay loopbacks 172.16.0.0/24. Cloud hubs 10.200.0.0/16.

| VLAN | Name | Subnet (Charlotte) | Notes |
|---|---|---|---|
| 10 | Gaming | 10.40.10.0/24 | 802.1X or MAB with certificate; widen to /23 for 128 |
| 20 | Broadcast | 10.40.20.0/24 | IGMP snooping + querier; jumbo frames on |
| 30 | VIP | 10.40.30.0/24 | per-user PSK |
| 40 | Admin | 10.40.40.0/24 | 802.1X |
| 50 | Guest | 10.40.128.0/22 | captive portal, client isolation |
| 60 | IoT/BMS | 10.40.60.0/24 | PPSK or MAB, vendor-cloud allowlist |
| 70 | Management | 10.40.70.0/24 | out-of-band reachable |
| 80 | Servers | 10.40.80.0/24 | match servers |
| 99 | Quarantine | 10.40.99.0/24 | failed posture |

Each VLAN sits in its own VRF on the core; inter-VRF traffic is routed through the firewall and filtered by the policy matrix (`diagrams/04-segmentation`).

**If the café accepts card payments, add VLAN 65 "POS/PCI" in its own VRF** (PCI DSS scope reduction). Mention this; it is a classic follow-up question.

## 4. Layer 2 and Layer 3 behavior

* Core pair runs **VSX** (multi-chassis LAG, in-service upgrades). Access switches use LACP to both cores. **MSTP stays on as a safety net**, with BPDU guard and root guard on edge ports.
* Edge hardening: port security / 802.1X, DHCP snooping, dynamic ARP inspection, IP source guard, storm control (guest VLAN), loop protect.
* Core to firewall: OSPF with BFD per VRF. Firewall to other sites: BGP over IPsec overlay.
* Multicast: IGMPv3 snooping on VLAN 20, querier on the core. Dante PTP kept inside VLAN 20, CS7 marked.
* DSCP trust only on access ports facing managed devices; **re-mark everything on guest and IoT ports** so users can't claim priority.

## 5. Wireless LAN and WLC design (competency 11)

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| On-premises controller per arena | Local control | Another box to fail and patch, 6 of them | rejected |
| Controller at HQ | One place | Hairpins guest traffic, single point of failure | rejected |
| **Cloud-managed controller, local breakout** | One dashboard, APs keep working if cloud is down, guest traffic stays local | Needs a good licence plan | **chosen** |

* **SSIDs:** Guest (open + captive portal, client isolation, 25 Mbps cap); VIP (WPA3 with per-user PSK); Staff (WPA3-Enterprise, 802.1X); IoT (PPSK); Broadcast talent (6 GHz, hidden, 802.1X). No Wi-Fi on the gaming VLAN.
* **AP placement (10):** café 4, VIP 2, offices 2, studio 1, spectator zone 1 (`diagrams/03-floor-plan`).
* **Capacity check:** café + spectator target 250 devices across 5 APs = 50 per AP, inside the 60 to 80 per-radio comfort range for Wi-Fi 6E; add APs, not power, if spectators grow.
* **Channels:** 5 GHz 40 MHz, 6 GHz 80 MHz, 2.4 GHz limited to 1 AP per zone. Predictive RF survey before install, validation survey after.
* WIDS/WIPS on, rogue AP containment off in public areas (legal).

## 6. SD-WAN and VPN (competencies 1, 9)

* Hub-and-spoke IPsec **ADVPN** (AES-256-GCM): HQ hub, two cloud hubs, six arenas as spokes, spoke-to-spoke shortcuts built on demand. BGP over the overlay.
* **Underlays:** Carrier 1 and 2 (5 Gbps each, diverse entrance). Circuit C is *outside* the overlay for the stream. 5G is the third underlay.
* **Steering rules:** match-server control by lowest latency; corporate/SaaS by best quality, load-shared; VIP weighted to the faster ISP; guest local breakout, never over the overlay; stream pinned to Circuit C, falls to 5G if loss exceeds 1%.
* **Health probes:** every 500 ms; BFD 300 ms x 3; fail-back hold-down 5 minutes (no flapping).
* **Remote-site VPN for people:** ZTNA to a jump host (section 8); no flat client VPN.

## 7. Security stack

| Layer | Control |
|---|---|
| Edge | NGFW HA, application control, IPS, sandboxing, geo-blocks for admin ports |
| DDoS | **Layer 1:** carrier DDoS detection + scrubbing add-on and RTBH community. **Layer 2:** firewall DoS policies and rate limits. **Layer 3:** local match servers are not reachable from the internet, so there is no public target to flood; online qualifiers run in cloud with provider DDoS protection. Stream ingest protected by the CDN. |
| IPS tuning | Prevent mode for north-south on admin, guest, VIP, broadcast. **Gaming VLAN is switched inside the building and never crosses the firewall**, so IPS adds zero latency to matches. |
| Identity | 802.1X wired and wireless, SSO + MFA, device certificates |
| Segmentation | VRF per VLAN, deny by default |
| Visibility | all logs to SIEM, admin session recording, break-glass alarm |

## 8. Zero trust and remote support (competencies 4, 10)

| Principle | How the design does it |
|---|---|
| Identity first | SSO + MFA for people; certificates for devices; no access by IP address alone |
| Continuous verification | Posture re-checked every 15 minutes; token revoked on change; session timeouts |
| Micro-segmentation | VRFs, user-role policy on switch ports, firewall between every segment |
| Least privilege | RBAC roles below; just-in-time SSH certificates valid 15 minutes |
| Assume breach | Quarantine VLAN, per-site isolation switch in SD-WAN, SIEM correlation |

Sequence in `diagrams/09-seq-zero-trust-admin`.

### RBAC

| Role | Can | Cannot |
|---|---|---|
| Network Admin | everything; approves changes | (two-person rule on firewall policy) |
| Network Engineer | site-scoped switch and AP config | firewall policy, other sites |
| Security Analyst | firewall policy, logs, IPS | switch port changes |
| NOC Analyst | read all, acknowledge alerts | change config |
| Tournament Operator | toggle Event Mode and QoS profile | anything else |
| Broadcast Engineer | VLAN 20 view, stream stats | other VLANs |
| Site Manager | guest vouchers, site dashboard | config |
| Auditor / Vendor | read-only, or time-boxed with approval | standing access |

## 9. Cloud networking (competency 12)

| Decision | Choice | Reason |
|---|---|---|
| Hubs | Virtual firewall + transit in AWS us-east and Azure central | Two clouds, two regions: no single provider outage isolates the arenas |
| Connectivity | IPsec VPN to start; private interconnect (colocation fabric in New York) when cloud traffic justifies it | Start cheap, upgrade on evidence |
| What runs in cloud | SIEM, identity, online-qualifier game servers, Stream Watchdog, cloud transcoder option, backups | Elastic, off-site, not needed for local matches |
| What stays local | Match servers, DHCP, DNS, NTP, auth cache | Island mode |
| Security model | Same policy engine on hubs; private subnets; no public management ports; logs to SIEM | One policy, six sites plus cloud |

## 10. Monitoring and alert thresholds

| Metric | Source | Warn | Critical | Action |
|---|---|---|---|---|
| RTT, gaming VLAN p99 | sensors, every 5 s | 3 ms | 5 ms | page on-call |
| Loss, any WAN link | SD-WAN probe | 0.5% | 1% | steer, ticket |
| Link failover | BFD | any | n/a | ticket, carrier escalation |
| Circuit C loss | encoder + firewall | 0.5% | 1% | auto-switch to 5G |
| Interface errors | switch telemetry | 10/hour | 100/hour | cable check |
| Core CPU / memory | telemetry | 70% | 85% | review |
| Wi-Fi channel utilization | AP | 60% | 80% | add AP / re-plan |
| Stream playback | Watchdog | stall 5 s | stall 15 s | alert director |
| Config change | cloud audit | any in Event Mode | n/a | block + alert |

Dashboards: event-night wall (latency, loss, stream), site health, security, capacity. Alert path: dashboard to ticket to phone in under 60 seconds.

## 11. Redundancy and failure behavior

| Failure | Behavior | Time |
|---|---|---|
| Core switch | VSX partner keeps forwarding | under 500 ms |
| Firewall | HA standby, session sync | under 1 s |
| Carrier 1 or 2 | SD-WAN reroute (`diagrams/08-seq-isp-failover`) | under 1 s |
| Circuit C | encoder to bonded 5G (`diagrams/10-seq-stream-failover`) | under 3 s |
| Power feed | A/B UPS, ~15 min, generator tie-in | no loss |
| HQ | cloud hubs | automatic |
| Whole WAN | island mode, match continues | none |
| Cloud management down | data plane unaffected; devices keep last config; OOB LTE + jump host for CLI | none |

## 12. Scalability

* **128 stations:** +2 tournament access switches (+$13,600), +64 drops (+$16,640) with 25% spare pairs already pulled, widen VLAN 10 to /23, core ports already spare. About $34k per arena with contingency; about one day of work.
* **More arenas:** copy the site template; next octet 10.70; carriers 90 days out.
* **Pop-up venues:** kit with firewall, 2 switches, 4 APs, 5G, UPS; 32 stations (64 with a second switch). Zero-touch join under 30 minutes (`diagrams/11-seq-popup-venue`).
* **Bandwidth:** access uplinks can go to 50G (SFP56 optics) and core uplinks to 100G without chassis change.

## 13. Deployment and acceptance

Deployment per new arena: survey and design sign-off, structured cabling and certification, rack and power, device staging and ZTP claim, base config from template, wireless survey and install, burn-in 72 hours, acceptance test, handover.

**Retrofit:** build the new network in parallel, move one VLAN at a time overnight, keep old gear for a 2-week rollback window, never cut over inside 7 days of an event.

Acceptance tests (all must pass, with evidence in the handover pack):

1. Cable certification: all 160 drops pass Cat6A test.
2. iperf between any two access switches: at least 24 Gbps on one 25G link.
3. RTT gaming VLAN to match server: p99 under 2 ms over 1 hour with the guest VLAN saturated.
4. Pull core-A power: no dropped match session; traffic recovers in under 500 ms.
5. Pull firewall-A: under 1 s; sessions kept.
6. Cut Carrier 1: under 1 s; confirm game traffic unaffected.
7. Degrade Circuit C (3% loss): stream moves to 5G in under 3 s.
8. Unplug WAN entirely: match continues; local DHCP and DNS work.
9. ZTNA login with failed posture is refused; RBAC test per role.
10. Alert path: forced fault creates ticket and phone page inside 60 s.

## 14. Troubleshooting playbook (competency 6)

"A team says their game lags":

1. Check the Fair Play board for that station: RTT, loss, jitter.
2. If RTT is bad for one station: swap patch cord, then port; check NIC speed/duplex and interface errors.
3. If a whole row: check the access switch uplink, the LAG, port counters.
4. If everyone: check core CPU, match server load, queue drops in class EF.
5. If only during a spike: check scavenger queue policing and Event Mode cap.
6. Document the cause in the ticket; add a probe if the symptom wasn't visible.

## 15. Vendor comparison seed (fill from datasheets and cite)

| Criterion | Aruba CX + Central + FortiGate | Cisco Meraki | Juniper Mist |
|---|---|---|---|
| Cloud management | Central (switch + AP) + FortiManager | One dashboard, simplest | AI-driven, wired + wireless |
| 25G+ core options | Strong at the price | Fewer 25G choices | Strong |
| SD-WAN | FortiGate native | MX appliances | Separate SD-WAN product |
| Cost | Mid | Highest licensing | Mid to high |
| Learning curve | Two consoles | Lowest | Moderate |
| Why we chose or rejected | | | |

Fill the last row with your team's reasons. A judge cares more that you compared than which you picked.
