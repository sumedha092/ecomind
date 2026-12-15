# EcoMind: 3-minute demo script

**Setup before you walk on stage**
- Load all five docs, the telemetry summary and the ontology into Cognee earlier in the day. Then fully quit the app.
- Open: the EcoMind app (fresh, no chat history), the graph view (`cognee-cli -ui` or your own panel), a terminal in the repo for Entire.
- Have the correction sentence (step 4) ready to paste.
- Record a backup video of the full run once it works.

| Time | What you say | What you show | Requirement it proves |
|---|---|---|---|
| 0:00 to 0:20 | "DataCore runs three data centers. Every summer its Phoenix site burns through water, and every summer engineers dig through incident reports, energy reports and Slack to remember what they tried last time. EcoMind remembers for them." | Title slide or app home | Real-world impact |
| 0:20 to 0:40 | "We gave EcoMind five sources: an incident report, energy and water reports, a cooling experiment and an engineering chat. Cognee turned them into one graph, grounded in our data-center ontology." | Graph view: DC-01 → Phoenix → high water stress, INC-2041 → Row C → phx-ai-304 | Two+ sources, ontology bonus, visible memory bonus |
| 0:40 to 1:10 | "We loaded that this morning and restarted the app. Brand new session." Ask: **"Why did DC-01's water use jump in July, and is it fixed?"** | Answer cites INC-2041 (heat wave, WUE 1.90), the water report (Sept 1.28) and EXP-017 (about 20% of that is real, the rest was cooler weather). Sources panel lists 3 docs. | Memory across a fresh start, runtime recall |
| 1:10 to 1:45 | Ask: **"Which servers are wasting energy, and what should we do about them?"** | Answer: phx-ai-304 and 305, 15% utilization, 22.6% of DC-01 energy in July. Recommends moving work to Row D, not Row C, because Row C alarmed in INC-2041 and EXP-009 showed consolidation can create hot spots. Agent **creates a ticket** with these sources attached. Show the ticket. | Load-bearing memory (needs 4 docs + CSV), agent actions bonus |
| 1:45 to 2:25 | Ask: **"What's our cooling plan for next July's heat wave?"** Agent says Configuration B, flags it was never tested above 41°C. You correct it: *"Update from Maya Chen: Configuration B is only approved below 40°C outdoor temperature. Above 40°C, switch DC-01 back to Configuration A."* Agent stores the correction (improve). Start a new session and ask the same question. | Second answer now includes the 40°C switch rule and names Maya as the source. Graph shows the new edge on Configuration B. | Memory that learns bonus, fresh-start recall again |
| 2:25 to 2:50 | "We built this with Claude Code tracked by Entire. Here's a real decision we made." Run `entire checkpoint explain <id>`. Say what you tried, what you learned, what changed. Stretch: ask EcoMind **"Why does EcoMind summarize telemetry before storing it?"** and it answers from the checkpoint. | Terminal with checkpoint, then the app answer citing the checkpoint ID | Entire decision checkpoint, stretch bonus |
| 2:50 to 3:00 | "Take Cognee out and EcoMind is a dashboard. With it, DataCore stops relearning the same lessons every summer." | Back to graph | Close |

## Notes for the Entire segment
Use a decision you actually make today. A likely one: loading raw CSV rows into Cognee versus turning each server's quarter into a short sentence first ("phx-ai-304, Row C, 17% utilization, 7,534 kWh in Q3"). Try both, keep the checkpoint ID for whichever change you commit, and write down why. Save the `entire checkpoint explain` excerpt to `data/checkpoint_<id>.md` with the ID on the first line, then reload, for the stretch question.

## If a judge asks "is memory really load-bearing?"
Every demo question needs facts from at least three sources, and the step-4 answer changes only because of something learned during the demo. Without Cognee, the agent has nothing to answer from.

## Check these answers during rehearsal
- July WUE 1.90, Sept 1.28, target 1.4, weather-adjusted saving about 20%.
- phx-ai-304 17% and phx-ai-305 12% utilization, 14,698 kWh in Q3, about 24,000 L allocated water.
- Workload goes to phx-ai-303 and phx-ai-306 (Row D), power-down by 2026-11-15, owner Raj Patel.
