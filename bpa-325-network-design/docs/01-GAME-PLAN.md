# 325 Network Design Team: Game Plan

Topic: **Cindershore Esports & Entertainment**, six arenas, one network.
Everything in this folder was built from the event description you pasted (BPA Workplace Skills Assessment Program, release v1.0). Where the plan depends on something that wasn't in the paste (state deadline, the Style & Reference Manual, your team size), it says **CONFIRM**.

![Event roadmap](../diagrams/01-event-roadmap.png)

---

## 0. Read this before anything else

Three things can zero your score before a judge reads a word:

| Gate | What the rules say | What you do |
|---|---|---|
| Follow the topic | Off-topic entries are disqualified | Every section of the proposal answers one of the 7 bullets in the brief. Use the matrix in section 2. |
| Copyright and Fair Use | Violations disqualify | Only team-made graphics. No stock photos, no vendor logos lifted from websites, no pasted manufacturer diagrams. Cite every fact and price. |
| AI Usage and Citation Policy | **Level 2: permitted with citation** | You may use AI. You **must** list it on the AI Usage and Documentation Form and cite it. Hiding AI use is the one thing that can actually sink you. |

**About "make sure it doesn't look AI-based."** The honest way to get there is to make the work genuinely yours, not to hide where help came from:

* The rules say *"Only team-prepared graphics may be used in the design. Originality and effectiveness will be given greater consideration."* The diagrams in this folder are **drafts and reference sources**. Redraw every one in draw.io, Visio or PowerPoint, in your own style, with your own team name in the title block. The `diagrams/*.svg` files are editable.
* Declare on the AI form exactly what AI did (for example: "drafted first-pass diagrams, a financial model, a slide deck and study notes; we verified, changed and own the final versions").
* Judges ask follow-up questions for ten minutes. A design you rebuilt yourself is a design you can defend. That is what makes it read as human, and it is what scores in "Content Knowledge" (45 points).

Checklist for sounding like a team and not a template: section 6.

---

## 1. Where the points are (440 total)

| Part | Points | Share |
|---|---:|---:|
| Technical, from the PDF | 340 | 77% |
| Presentation, live | 100 | 23% |

The PDF is three quarters of your score and it is graded before you ever walk in. **Finish the PDF first, then build the pitch from it.**

Biggest single lines: **Design & Deployment Specifications (50)**, **Content Knowledge (45)**. Every other proposal row is 20.

## 2. Rubric to evidence matrix

"Above Expectations" is the top third of each row. Here is what that looks like for this scenario and where the evidence lives.

### Technical (340)

| Rubric row | Pts | What "Above" looks like here | Proposal section | Slide / diagram |
|---|---:|---|---|---|
| Submission and format | 10 | One PDF, named `NDT-TeamID.pdf`, four parts in order. All or nothing. | Assembly step | n/a |
| Customer profile | 20 | Who Cindershore is, six sites, today's patchwork, four symptoms, what each stakeholder cares about (players, sponsors, viewers, staff) | Sec. 1 | S2 |
| Objectives | 20 | Seven measurable targets with a test for each (5 ms, 25 Gbps, 99.95%, <1 s, ...) | Sec. 2 | S3 |
| Abstract of implementation | 20 | One page: 4 phases, order of sites, why Atlanta pilots first, cutover method | Sec. 3 | S14, N-12 |
| Products / services | 20 | Every product named with the job it does and why chosen over an alternative | Sec. 4 + spec | S4, N-02 |
| Clarity of message | 20 | Plain words, one idea per paragraph, numbers beside every claim | whole doc | all |
| Short- and long-range goals | 20 | 12-month goals and 1 to 5 year goals, both measurable | Sec. 5 | S14 |
| Financial analysis | 20 | Itemized BOM, capex, opex, benefits with stated assumptions, 3 scenarios, payback, NPV, break-even | Sec. 6 | S11, S12, N-13 |
| Supporting documentation | 20 | Diagrams, VLAN/IP plan, acceptance test plan, RBAC table, vendor comparison | Sec. 7 + appendices | N-01 to N-13 |
| Writing accuracy | 20 | No errors. Read aloud, then have a teacher proof it. | whole doc | n/a |
| Creativity: innovation | 20 | Island mode, Event Mode, Fair Play latency board, Stream Watchdog, pop-up kit | Sec. 8 | S10 |
| **Design & deployment specs** | **50** | Exact devices, ports, VLAN IDs, subnets, QoS classes, failover timers, cable counts, power, rack layout, test plan | Sec. 9 (see `03-DESIGN-SPEC.md`) | N-02 to N-06 |
| Network structure and setup | 20 | Core/access hierarchy, redundancy, floor plan with cable routes | Sec. 9 | S4, N-02, N-03 |
| Bandwidth tiers and services | 20 | Per-VLAN service tiers with caps and guarantees (table in the spec) | Sec. 9 | S5 |
| Scalability and QoS | 20 | 64 to 128 stations, pop-ups, 6-class QoS model | Sec. 9 | S5, S8 |
| Value-added services | 20 | Five extras, each tied to revenue or trust | Sec. 8 | S10 |

### Presentation (100)

| Row | Pts | What wins it |
|---|---:|---|
| Delivery and engagement | 15 | Eye contact with judges, no reading from the screen, a hand-off line between every speaker |
| Organization, design, structure | 15 | Each member owns visible slides. Transitions are rehearsed sentences. |
| Content knowledge | 45 | Every number on a slide can be explained in one sentence. Appendix ready. |
| Judges' questions | 10 | Answer in 3 parts: the answer, the reason, the trade-off. Section 4 of `04-PRESENTATION-AND-QA.md`. |
| Team members | 5 | At least two original members present. Confirm none are replaced. |
| Timing | 10 | Setup under 3:00. Present under 10:00. The clock stops you at 10. Aim for 9:15. |

## 3. The five things that make this entry win

1. **It answers the actual requirement list, in the judges' order.** The seven bullets in the brief map to seven proposal sections. A judge never has to hunt.
2. **Numbers with tests.** "Under 5 ms" is in the brief; yours says *how you measure it, how often, and what happens at 3 ms*.
3. **A design philosophy a judge can repeat.** "Break any one thing and the match keeps running." Game servers live in the building (island mode), so the WAN can fail and the tournament can't.
4. **Honest finance.** Base case pays back in 2.6 years. At 70% of benefits it takes 4.7. Break-even is 68% of the base benefits. Saying the downside out loud earns trust and scores in "accurate and insightful."
5. **It shows risk tolerance, not just one answer.** Three packages (Essential / Recommended / Premium) with a clear rule for choosing. This hits competency 7 directly.

Competency coverage (the event lists 12): routing and VPN (1), cable topology and diagrams (2), requirements and scalability (3), redundancy and secure remote access (4), team structure and support (5), troubleshooting (6), risk tolerance and options (7), business report (8), SD-WAN (9), zero trust (10), WLC design (11), cloud networking (12). The spec file has a section for each.

## 4. Team roles (2 to 4 people)

| Role | Owns in the PDF | Owns in the pitch | Owns in Q&A |
|---|---|---|---|
| **Lead** (customer + business) | Customer profile, objectives, goals, abstract, final assembly | Slides 1, 2, 3, 14 | scope, schedule, risk tolerance |
| **Network architect** | Network structure, VLAN/IP/QoS spec, redundancy, diagrams N-02/03/04 | Slides 4, 5, 6 | switching, routing, QoS, SD-WAN, wireless |
| **Security and cloud** | Security, zero trust, RBAC, remote access, cloud hubs, WLC | Slides 7, 8 | firewalls, IPS, DDoS, RBAC, cloud |
| **Broadcast and finance** | Streaming design, BOM, ROI, works cited, release + AI forms | Slides 9, 10, 11, 12 | stream, costs, assumptions |

With **3** people: merge security/cloud with architect for the proposal, keep two speakers per big block. With **2**: split halves, one owns slides 1-7, one 8-14, both answer anything. Whatever the size, **every person can explain every slide**.

## 5. Timeline

![Work plan](../diagrams/12-work-plan.png)

Weekly rhythm: 60-minute team call, a written to-do list with owners, and a 10-minute "what could a judge poke?" review at the end of each call. Keep a decision log (one line per decision: what, why, who). It becomes your Works Cited and your Q&A memory.

Checkpoints:

| Date | Done means |
|---|---|
| Dec 20 | Roles set, rules read, requirements matrix complete, state deadline confirmed |
| Jan 17 | Architecture frozen, BOM priced with real quotes, ROI model reviewed by a teacher |
| Jan 31 | Full proposal draft, all diagrams redrawn by the team |
| Feb 14 | Proofread twice, outside review applied, forms signed |
| State deadline | PDF submitted (**CONFIRM date**) |
| Mar 25 | National PDF uploaded, a week before the Apr 1 deadline |
| Apr to May | Mock judging with outside adults at least twice; six 30-minute twist drills |

## 6. Make it unmistakably yours

* **Add local facts only your team can find.** The carriers actually serving the Charlotte, Sacramento and Minneapolis arena districts, real business-fiber quotes, real utility power quality for each city, the climate each closet must survive. Cite each one.
* **Use your own words.** Write the first draft out loud. Cut any sentence you wouldn't say to a judge.
* **Show a trade-off you chose and one you rejected.** "We picked 5 Gbps circuits over 10 because the 25 Gbps requirement is inside the building; here is the traffic budget." Humans show reasoning, templates show lists.
* **Redraw every graphic.** Same facts, your layout, your colors, your team name in the title block.
* **Own the limitations.** Every assumption flagged. Every price labelled estimate.
* **Avoid the tells:** unexplained jargon strings, three-bullet lists of identical length, "seamless", "robust", "leverage", "cutting-edge", emoji, decorative gradients, icon grids with no content.
* **Rehearse until you can present with the slides off.**

## 7. Open items to CONFIRM

| Item | Why it matters | Who |
|---|---|---|
| Style & Reference Manual: report format, page limits, citation style, Works Cited format | The proposal must follow it; format errors cost points and the "Submission" 10 | Lead |
| Your state's PDF deadline and conference dates | The plan assumes mid-February | Lead + advisor |
| BPA Graphic Standards and logo rules | Required on materials | Finance |
| Release forms for every person whose image or work appears | Missing form = problem | Finance |
| Exact team ID for the filename `NDT-TeamID.pdf` | Filename is checked | Lead |
| Real quotes for switches, firewalls, APs, carriers | Prices in this folder are planning estimates | Finance + architect |
| Whether your state gives the twist element (state and national do) | Prep-room plan | Lead |
