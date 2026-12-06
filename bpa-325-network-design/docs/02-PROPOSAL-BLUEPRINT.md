# Written Proposal Blueprint

The proposal is worth 340 of 440 points. It follows the **report format in the BPA Style & Reference Manual (CONFIRM format, page limits and citation style)**. This file gives the skeleton and the content each section must carry. It is a study sheet, not finished prose: write the sentences yourselves, in your own voice, and cite every outside fact.

PDF assembly order (one file, `NDT-TeamID.pdf`): **1 Written Proposal, 2 Works Cited, 3 BPA Release Form(s), 4 AI Usage and Documentation Form.**

---

## Sec. 0  Cover, contents, executive summary (half a page)

Give a judge the whole answer in five lines:

* Six arenas, one managed network, built around a 25G core pair per arena.
* Under 5 ms on the floor (about 0.6 ms typical), game servers local, so matches don't depend on the internet.
* One dashboard, one policy, zero-trust access for every site.
* The stream has its own circuit, zone and backup.
* **$1.84M up front, $0.76M a year net running cost, payback in about 2.6 years (base case).** We recommend Package B.

## Sec. 1  Customer profile (20)

Must include: who Cindershore is; the six sites and their status (3 live, 3 new in 2027, about 8,000 sq ft, 64 stations, studio, VIP lounge, offices, café); today's patchwork; the four symptoms; **a stakeholder table** (players want fairness and low latency; sponsors want a clean stream and no apologies; viewers want no buffering; staff want one place to look; finance wants predictable cost).

Add one thing the brief doesn't say: *what a bad night costs*. Use the assumption of 8% of events hit by an outage at about $18,000 each (refunds, make-goods, overtime), and label it an assumption for Cindershore to replace with real incident logs.

## Sec. 2  Objectives (20)

Use the seven-row table: objective, target, how it is measured.

| Objective | Target | Test |
|---|---|---|
| Local round-trip latency | under 5 ms, design p99 under 2 ms | probes every 5 s per VLAN |
| In-building backbone | 25 Gbps or more | 2 x 25G per access switch; iperf at acceptance |
| Availability | 99.95% a year (about 4.4 h), zero match-stopping outages | uptime report |
| WAN failover | under 1 s, sessions kept | forced fiber-cut test |
| Broadcast uptime | 99.9%, backup in under 3 s | Stream Watchdog |
| Visibility | one dashboard, alert to ticket under 60 s | quarterly drill |
| Growth | 128 stations or a pop-up venue with no redesign; pop-up live in 30 min | pop-up rehearsal |

## Sec. 3  Abstract of implementation (20)

One page. Four phases:

1. **Foundation (Q1 to Q2 2027):** HQ hub, two cloud hubs, management platform, identity and NAC. Atlanta pilot (live site, most to learn).
2. **Retrofit (Q2 to Q3):** Denver and Phoenix, scheduled between events. Cutover method: build parallel network, move one VLAN at a time overnight, keep the old gear for a 2-week rollback window.
3. **New builds (as each opens in 2027):** Charlotte, Sacramento, Minneapolis built to the spec from day one. Order circuits 90 days ahead; carriers are the longest lead time.
4. **Extras (Q4):** pop-up kits, Event Mode, Fair Play latency board.

Include the Gantt for the program (adapt `diagrams/12-work-plan.svg` into a project timeline for Cindershore, not your own homework schedule).

## Sec. 4  Explanation of products and services (20)

For every component: **what it is, what job it does here, why this one, what we rejected.** Table with columns Component | Reference model | Job | Why | Alternative considered.

Components: core switch pair, tournament access, broadcast access, office access, NGFW pair, wireless APs, cloud management, SD-WAN, NAC/ZTNA, SIEM, bonded 5G, UPS, structured cabling.

**Include a vendor comparison** (Aruba + Fortinet vs Cisco Meraki vs Juniper Mist). Use criteria: cloud management, wired 25G options, SD-WAN, price, support, learning curve. Fill it from real datasheets and cite them. Choosing one with reasons is stronger than pretending there is only one.

## Sec. 5  Short- and long-range goals (20)

* **12 months:** all six arenas on one dashboard; every live arena passes a forced-failure test; new arenas meet every target on opening night; baseline data collected.
* **1 to 3 years:** 128-station capacity; 10+ pop-up events a year; Fair Play latency certificate published to sponsors.
* **Year 5:** refresh to Wi-Fi 7, 100G core, 2.5G stations. Money for this is not in the payback model: say so.

## Sec. 6  Financial analysis (20)

Include, in this order:

1. **Bill of materials** for one new arena (table by category, in `docs/Cindershore_Financial_Model.xlsx`, sheet *BOM per arena*), then the retrofit variant.
2. **Capital summary:**

| Item | Cost |
|---|---:|
| 3 new arenas ($286,990 each) | $860,970 |
| 3 retrofit arenas ($281,886 each) | $845,658 |
| HQ hub + NOC | $94,600 |
| 2 pop-up kits | $36,300 |
| **Total capital** | **$1,837,528** |
| Less consumer gear no longer needed | -$210,000 |
| **Net capital** | **$1,627,528** |

3. **Running cost:** per arena $103,928 a year (carriers $68,400, DDoS $6,000, subscriptions $11,540, support $16,488, misc $1,500); central $417,200 (tools, cloud, 2 engineers, managed NOC, training). Gross $1,040,768; **net of today's spend $759,968**.
4. **Benefits** per arena per year, base case: avoided outage cost $138,600 (110 events x 7-point drop x $18,000), stream lift $40,000, sponsor retention $36,000, VIP packages $25,000, café $20,000 = $259,600; plus pop-up program $150,000. Full-ramp total **$1.71M/yr**.
5. **Scenarios** (graph `13-roi-scenarios`): conservative 70% pays back in 4.7 years (NPV -$0.28M); base 2.6 years (NPV +$1.60M); optimistic 130% in 1.9 years (NPV +$3.48M). **Break-even is about 68% of base benefits.**
6. **Sensitivity sentence:** "Every assumption is a yellow cell in the model. The sponsor-retention and outage figures matter most; Cindershore's incident logs should replace ours."
7. **Package comparison** (Essential / Recommended / Premium) with the rule for choosing.

> **Honesty rule:** every price is a planning estimate until you replace it with a quote. Say so in the document and cite the quote or list-price source for each line.

## Sec. 7  Supporting documentation (20)

Appendices, each referenced from the body: site topology (N-02), floor plan with cable routes (N-03), VLAN/IP plan and policy matrix (N-04), WAN/SD-WAN (N-05), broadcast path (N-06), five sequence diagrams (N-07 to N-11), acceptance test plan, RBAC table, vendor comparison, glossary. Number every figure and reference it in the text.

## Sec. 8  Creativity and value-added (20 + 20)

Five extras, each with the problem it solves, how it works on equipment already in the design, and what it earns:

1. **Island mode:** local match servers, DHCP, DNS, NTP. WAN loss never stops a match.
2. **Fair Play latency board:** live per-station latency on the referee screen, post-match report for sponsors.
3. **Event Mode:** one switch freezes changes, tightens alerts, applies the tournament QoS profile, caps guest Wi-Fi.
4. **Stream Watchdog:** synthetic viewers in three cloud regions alert before chat notices.
5. **Pop-up kit:** road-case kit, zero-touch join in under 30 minutes, new revenue line.
6. (Optional) **VIP premium lane:** per-user floor and priority SSID, sold as a package.

## Sec. 9  Design and deployment specifications (50, plus 20 + 20 + 20)

This is the largest single score block. Use `03-DESIGN-SPEC.md` as the source and put these in the proposal body (not just the appendix): network structure and setup, IP and VLAN plan, bandwidth tiers table, QoS model, routing and SD-WAN, wireless/WLC, security and zero trust, RBAC, redundancy and failover table, scalability plan, monitoring and alert thresholds, deployment procedure per site, acceptance tests.

## Sec. 10  Risks, assumptions, support model (supports competencies 5 and 7)

Risk register (top 8): carrier lead time; construction delays at a new arena; cutover during an event week; vendor supply delay; staff turnover; assumption error in benefits; cloud platform outage; insider misuse. Each with likelihood, impact, mitigation, owner.

Support model: who is on call, response times, escalation path, quarterly drills, spares strategy.

## Works Cited and forms

* Cite in-text and in the Works Cited page, in the format the manual requires. Every datasheet, price, standard, statistic and AI tool used.
* **AI Usage and Documentation Form:** list each tool, date, what you asked, what it produced, what you changed. Be specific and honest; this protects you.
* **Release forms:** anyone whose image or work appears, including team members.
