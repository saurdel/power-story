# BPA 325 Network Design Team: Cindershore package

Everything for the Cindershore Esports & Entertainment scenario: strategy, written-proposal blueprint, technical spec, drawings, a financial model and a presentation deck.

**Start with `docs/01-GAME-PLAN.md`.**

| Folder | What is in it |
|---|---|
| `docs/01-GAME-PLAN.md` | Rules that can zero you, rubric-to-evidence matrix, roles, timeline, authenticity checklist |
| `docs/02-PROPOSAL-BLUEPRINT.md` | Section-by-section skeleton for the written PDF, with the numbers |
| `docs/03-DESIGN-SPEC.md` | The 50-point block: structure, VLAN/IP, QoS, wireless, SD-WAN, security, zero trust, tests |
| `docs/04-PRESENTATION-AND-QA.md` | Timing, speaker split, 30-minute twist drill, 26 Q&A answers |
| `docs/Cindershore_Financial_Model.xlsx` | BOM, opex, benefits and ROI with live formulas (change yellow cells) |
| `diagrams/` | N-01 event flowchart, N-02 topology, N-03 floor plan, N-04 VLAN matrix, N-05 SD-WAN, N-06 broadcast, N-07 to N-11 sequence diagrams, N-12 work plan, N-13 ROI (SVG + PNG) |
| `presentation/Cindershore_Network_Design_Deck.pptx` | 14 slides + twist slide + 9 appendix slides, notes on every slide |
| `build/` | Scripts that generate the diagrams, model and deck |

## Important

* **These are drafts to make your own.** The event requires team-prepared graphics and an honest AI Usage form. Redraw the diagrams, restyle the deck, and list what AI did on the form.
* **All prices are planning estimates.** Replace them with quotes and cite them.
* Items marked CONFIRM (state deadline, Style & Reference Manual format) weren't in the pasted event text.

## Rebuild

```bash
cd build
python3 model.py && python3 xlsx_model.py
for f in d0*.py; do python3 $f; done
node render.js ../diagrams
python3 deck.py
```
(The sequence diagrams are `d07_seq.py`; the work plan is `d08_timeline.py`.)
