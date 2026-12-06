# Presentation, Twist Drill and Q&A Playbook

Deck: `presentation/Cindershore_Network_Design_Deck.pptx`. Native, editable PowerPoint shapes, tables and a chart; speaker notes on every slide. **Rebuild the visual styling in your own look before you present** (colors, fonts, your team name), and replace the diagram images with your redrawn versions.

Rules to keep in your head: one laptop, notebook or tablet. No projector or external display is provided or permitted. No phones or smart watches. Setup 3 minutes. Presentation stops at **10:00**. Judges' questions up to 10 minutes. At least two original team members must be present.

Because there is **no projector**, judges look at your screen. **Make text larger than feels right** and keep diagrams on their own slides. The dense originals are in the appendix; present the simplified slides.

---

## 1. Timing and speaker split (target 9:10, leaves buffer)

| # | Slide | Speaker | Time | Say it in one sentence |
|---|---|---|---:|---|
| 1 | Title | Lead | 0:15 | "Cindershore doesn't have a speed problem, it has a final-night problem." |
| 2 | Customer | Lead | 0:40 | "Six arenas by 2027, no shared view, and every symptom hits on peak night." |
| 3 | Objectives | Lead | 0:40 | "Seven targets, each with a test we run on commissioning day." |
| 4 | Architecture | Architect | 1:00 | "Two of everything that matters, a 25G spine, and game servers inside the building." |
| 5 | Segmentation + QoS | Architect | 0:50 | "Nine segments, deny by default, and one lane that always wins." |
| 6 | SD-WAN + management | Architect | 0:45 | "Six sites, one screen, traffic steered by what it needs." |
| 7 | Security | Security | 0:45 | "Nobody gets in because of where they are." |
| 8 | Redundancy + growth | Security | 0:45 | "Break any one thing and the match keeps running." |
| 9 | Broadcast | Finance | 0:45 | "The stream has its own circuit, zone and backup." |
| 10 | Value-added | Finance | 0:30 | "Five extras that sponsors can see." |
| 11 | Packages | Finance | 0:55 | "We recommend B; here is when you'd pick A or C." |
| 12 | ROI | Finance | 0:40 | "About 2.6 years to pay back; here is the downside." |
| 13 | Twist (only if given) | Lead + owner | 0:45 | see section 3 |
| 14 | Roadmap + ask | Lead | 0:40 | "Approve Package B and the Atlanta pilot." |
| | **Total** | | **9:10** | (+0:45 when the twist slide is used: cut slide 10, shorten slide 5) |

**Hand-off lines (say them, don't just stop talking):**
* Lead to Architect: "Now Maya will show you how the arena actually works, from the floor up."
* Architect to Security: "That's the network; Sam will explain why it's safe and why it doesn't break."
* Security to Finance: "Now what you'll be streaming, and what it costs."
* Finance to Lead: "To finish, here is how we'd roll this out and what we're asking for."
Use your own names and your own phrasing. Rehearse until the hand-offs are automatic.

## 2. Delivery rules

* Face the judges, not the screen. Glance at the slide, then talk to a person.
* Never read a bullet. The slide says what; you say why.
* Every number gets a unit and a meaning ("0.6 milliseconds, one-eighth of the 5-millisecond limit").
* Pace: about 130 words a minute. If you're late, drop slide 10, never the ask.
* Gestures with purpose: point at the diagram layer you're describing.
* Stand so every member is visible; the speaker steps forward, the others stay engaged.
* **Setup routine (3 minutes):** laptop open, deck in slideshow mode, clicker or key owner chosen, backup PDF of the deck on the same laptop, hotspot connected only if you need internet, notes on paper (non-electronic references are allowed), water, nothing else.

## 3. The 30-minute twist drill

State and national: you receive an additional element in a prep room, **no advisor contact, no phones**, then revise your presentation.

**Minute plan**

| Minutes | Do |
|---|---|
| 0 to 3 | Lead reads the twist aloud and restates it in one sentence |
| 3 to 10 | Everyone writes "what does this change in my area?" on a sticky note |
| 10 to 20 | Architect + Security decide the change; Finance prices the delta with the model sheet |
| 20 to 26 | Fill the pre-built twist slide (4 boxes: what changed / what it touches / what we change / cost, risk, time) |
| 26 to 30 | One timed run-through |

**How to keep time:** cut slide 10, shorten slide 5 to the QoS table, move the twist slide before the roadmap.

**Twist cards (practice one a week).** For each: first move, and a number to quote.

| Twist | First move | Number to have ready |
|---|---|---|
| Budget cut 20% (about $367k) | Defer pop-up kits (-$36k); build the 3 retrofits as Package A single-core (-$254k); extend carrier terms to 36 months for a discount; keep the Event Mode and security. State the risk accepted. | -$290k, about 16%, plus carrier discount |
| Sponsor demands 8K or multi-camera ISO streams | Circuit C to 2 to 5 Gbps; broadcast uplinks to 25G; second encoder pair; check CDN ingest limits | circuit +$1,500 to $3,000/mo (get a quote) |
| Ransomware at one arena | Isolate the site in SD-WAN, move affected devices to quarantine, confirm segmentation held, restore configs from backup, run tabletop | containment minutes, not hours; no cross-VLAN spread |
| Seventh arena opens in 3 months | Copy site template, octet 10.70, order circuits now, use a pop-up kit as interim | $287k per new arena; carrier lead time 60 to 90 days |
| Café starts taking card payments | Add VLAN 65 POS/PCI in its own VRF, firewall rules, logging, quarterly scans | small config + PCI assessment cost |
| Convention-center pop-up, no wired ISP | Bonded 5G plus venue Wi-Fi uplink; local servers keep latency <5 ms | kit already budgeted |
| Cheating allegation | Gaming VLAN locked, 802.1X certificates, no player devices on network, USB allowlist, referee span capture, server-side logs | n/a |
| Power fails during a final | UPS 15 min, graceful shutdown of servers, island mode, generator tie-in | 15 min runtime |
| Cloud platform outage | Data plane unaffected, devices keep last config, OOB LTE and jump host for CLI | no impact on matches |
| 800 spectators in the café | More APs, 6 GHz, per-client cap, Event Mode cap, queue test | +1 AP per 50 devices, about $1,150 each |
| Carrier cannot supply a diverse path in Minneapolis | Fixed wireless or microwave as second carrier; bonded 5G as third | cost quote needed |
| A team complains about lag | Fair Play board: per-station data; cable, port, NIC; uplink counters | data in 2 minutes |

## 4. Q&A bank (answer in three beats: answer, reason, trade-off)

**Design**
1. *Why 25 Gbps when 64 gamers use almost nothing?* The brief requires it; also the studio's NDI traffic (about 1 Gbps) and future 2.5G stations need it. Headroom is cheap now and expensive later. Trade-off: optics cost about $6,500 per arena.
2. *How do you get under 5 ms?* Everything for a match is inside the building: four switch hops cost about 0.1 ms, typical round trip is 0.6 ms. The WAN isn't in the path. We watch p99 every 5 seconds.
3. *What if the core fails during a final?* VSX partner keeps forwarding in under 500 ms; sessions stay up.
4. *Why local game servers?* So internet loss can't end a match. Trade-off: two servers per arena to maintain.
5. *Why 5 Gbps circuits, not 10?* Guest, VIP, office and uplinks budget to well under 5 Gbps; the stream has its own circuit. We can upgrade the circuit without changing equipment.
6. *Why two clouds?* One provider outage shouldn't isolate arenas. Trade-off: slightly more to manage; templates keep it identical.
7. *Why not one big VLAN?* Blast radius and policy. A guest phone must never see a camera or a match server.
8. *How do you stop priority abuse?* DSCP is re-marked at guest and IoT ports; the priority queue is policed at 30%.
9. *How would you support 128 stations?* Two more access switches, 64 drops (pre-pulled spare pairs), VLAN to /23: about $34k and one day.
10. *Where does IPS sit and doesn't it add latency?* At the edge for north-south traffic. Gaming traffic stays inside the building and never crosses the firewall, so it adds none.

**Security**
11. *How does remote support stay safe?* ZTNA with MFA, posture check, single-app tunnel to a jump host, 15-minute SSH certificates, session recording, role limits.
12. *DDoS plan?* Three layers: carrier scrubbing, firewall rate limits, and no public target for match traffic. Online qualifiers run in cloud with provider protection.
13. *What if a vendor's cloud console is down?* Data plane keeps running on last config; OOB LTE reaches a jump host for CLI.
14. *Who can change what?* Eight RBAC roles; firewall policy changes need two people.
15. *Guest privacy?* Captive portal opt-in, isolation, minimal logging, retention limit.

**Wireless and broadcast**
16. *Why cloud-managed WLC?* One view, APs survive cloud loss, guest traffic breaks out locally. On-prem controllers add six more boxes to fail.
17. *How many APs and why?* Ten per arena, about 50 devices per AP in café areas. Predictive survey before install, validation after.
18. *What bitrate and why that circuit size?* 4K60 HEVC about 35 Mbps plus backups: about 110 Mbps peak against 1,000 Mbps. Headroom for guests and resends.
19. *What if the stream circuit degrades?* Encoder flips to 1080p over bonded 5G in under 3 seconds; viewers see a resolution change, not a black screen.

**Money and risk**
20. *Where do the benefits come from?* Avoided outage cost (110 events, 7-point drop in outage rate, $18k each), sponsor retention, stream lift, VIP, café, and pop-up margin. They are our assumptions; Cindershore's incident logs should replace them.
21. *What if benefits are lower?* Break-even is about 68% of the base. At 70% payback is 4.7 years.
22. *Why Package B?* It removes every single point of failure without paying for flagship extras. Package A accepts about 30 minutes of core-failure risk; C adds on-site staff and 100G.
23. *What's the riskiest assumption?* Carrier lead time and the outage cost figure.
24. *What would you cut first?* Pop-up kits, then Wi-Fi 7 for 6E, never redundancy.
25. *Operating cost?* $1.04M gross, $0.76M net of what they pay today; two engineers and a managed after-hours NOC are the biggest part.
26. *What did you rely on AI for?* Say exactly what is on your AI form, and what you changed and verified yourselves.

## 5. Mock judging protocol

Do at least **three** mock sessions with outside adults (teacher, working IT person, a business person). Give them the rubric. Run exactly like the event: 3-minute setup, 10-minute pitch, 10 minutes of questions, then silent scoring. Collect comments; fix the top 3 weaknesses before the next mock.

Self-score after every run:

| Item | Score now | Target |
|---|---:|---:|
| Delivery and engagement (15) | | 13+ |
| Organization and structure (15) | | 13+ |
| Content knowledge (45) | | 38+ |
| Judges' questions (10) | | 8+ |
| Timing (10) | | 10 |

## 6. Day-of checklist

* [ ] Laptop charged, charger and extension cord packed, backup PDF of the deck on the laptop
* [ ] Two original team members confirmed present
* [ ] No phones, smart watches or smart glasses in the room
* [ ] Printed one-page cheat sheet of key numbers (non-electronic references are allowed)
* [ ] Twist slide and appendix reachable by slide number
* [ ] Sip of water before the first word; slow down on slide 4
