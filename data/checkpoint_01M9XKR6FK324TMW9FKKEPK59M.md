Entire checkpoint 01M9XKR6FK324TMW9FKKEPK59M

This is an excerpt of `entire checkpoint explain 01M9XKR6FK324TMW9FKKEPK59M` for the EcoMind repository, the decision checkpoint for how EcoMind stores telemetry in Cognee.

● Checkpoint 01M9XKR6FK324TMW9FKKEPK59M
  session  bf25f483-5b3c-44b7-a100-b6b4adeb642c
  created  2026-12-15 19:44:28
  commits  2822c42 Decision: summarize telemetry into sentences before Cognee (raw CSV vs sentences experiment)

Experiment run in this session (scripts/compare_telemetry_formats.py output):
raw CSV remembered in 47s
Q: What was phx-ai-304's average utilization and total IT energy in Q3 2026?
  RAW CSV  : - Average utilization: 17%
  SENTENCES: Based on the provided context, phx-ai-304's average utilization in Q3 2026 was 17% (with an IT energy consumption of 7,534 kWh).
Q: Which DC-01 servers are under 20% utilization, and which row are they in?
  RAW CSV  : - phx-ai-304 (Row C)
  SENTENCES: Based on the provided context, the DC-01 servers under 20% utilization are **phx-ai-304** and **phx-ai-305**, and they are both located in **Row C**.

## D1: Summarize telemetry into one sentence per server before storing it in Cognee

**Question.** Should the server telemetry go into Cognee as raw CSV rows (36 rows: 12 servers x 3 months) or as one plain-English sentence per server for the quarter?

**What we tried.** `scripts/compare_telemetry_formats.py` loads the raw CSV into a throwaway dataset and asks the same questions against both versions (graph completion, Gemini 3.5 Flash Lite):

| Question | Raw CSV rows | Summary sentences |
|---|---|---|
| phx-ai-304's Q3 utilization and total IT energy? | "Average utilization: 17%" (no energy total) | "17%, 7,534 kWh" |
| Which DC-01 servers are under 20% utilization, which row? | "phx-ai-304 (Row C)" (missed phx-ai-305) | "phx-ai-304 and phx-ai-305, both Row C" |

**What we learned.** Cognee's graph extraction is built for prose. With raw rows it makes entities out of individual cells and monthly rows, so quarter totals have to be summed by the LLM at answer time and it drops servers. Sentences give one clean entity per server with its row, cluster, utilization, energy and water, which links straight to the same server named in the incident, energy and decision docs.

**Decision.** Keep the numbers in SQLite (`app/telemetry.py`) for live lookups, and store one summary sentence per server in the Cognee `telemetry` dataset (`telemetry.summary_sentences()`). The raw-CSV trial dataset is deleted after the experiment.

**How it changed the project.** Telemetry became a second, cleanly linked source in the graph, so answers like "which servers are wasting energy" can join the energy report, the incident and DEC-031 to the right servers with correct totals.
