# Economos

**A data-center memory agent that remembers why things happened, so engineers stop relearning the same lessons every summer.**

![Economos: chat, recommendation card and live Cognee knowledge graph](docs/economos-home.jpg)

## The problem
DataCore (a fictional company) runs three data centers: DC-01 Phoenix (water-cooled, AI workloads), DC-02 Oregon (air-cooled storage) and DC-03 Texas (hybrid). Every summer the Phoenix site burns through water, and every summer engineers dig through incident reports, energy and water reports, experiments and Slack threads to remember what was tried last time and why. Dashboards show the numbers. Nobody remembers the reasons.

Economos remembers them. It answers questions like "Why did DC-01's water use jump in July, and is it fixed?" with the facts, the sources, what is still unproven, and a recommended action. It opens tickets, and it learns from engineers' corrections.

## How it works

```mermaid
flowchart LR
    subgraph Sources["Sources (sample data)"]
        D1[Incident INC-2041]
        D2[Q3 energy report]
        D3[Q3 water report]
        D4[Experiment EXP-017]
        D5[Decision chat DEC-031]
        T[Server telemetry CSV]
        CK[Entire checkpoint excerpt]
    end
    O[DataCore OWL ontology]
    T --> DB[(SQLite telemetry)]
    T -- one sentence per server --> C
    D1 & D2 & D3 & D4 & D5 & CK --> C[(Cognee knowledge graph + vectors)]
    O -. grounds entities .-> C
    U[Engineer] --> UI[Economos UI]
    UI --> A[Agent]
    A -- recall at runtime --> C
    A -- live numbers --> DB
    A --> UI
    A -- opens --> TK[Tickets]
    TK -- outcome remembered --> C
    UI -- correction --> F[Teach] -- remember + improve --> C
```

### How memory is used at runtime
Every question goes through Cognee while the app runs. Nothing is pre-computed.
1. **Recall:** the agent runs a graph-completion search plus a source-passage search over the Cognee graph, so it can quote numbers exactly as the documents state them.
2. **Combine:** it adds live telemetry from SQLite (idle servers, facility totals).
3. **Answer:** it replies with the sources it used, an evidence panel tagging every number as measured, estimated or illustrative, and a "What we don't know" box that flags questions beyond what was tested.
4. **Act:** for "what should we do" questions it opens a ticket, and writes the ticket back into memory so later sessions know it exists.
5. **Learn:** an engineer's correction (for example "Configuration B is only approved below 40°C") is remembered and Cognee's `improve` runs on it. A brand-new session then answers with the new rule and credits the engineer.

Memory lives in `storage/cognee`, so it survives restarts. A fresh session starts with an empty chat; everything Economos knows comes from Cognee.

### The 5 Cognee datasets
| Dataset | What it holds |
|---|---|
| `docs` | The five source documents: incident, energy report, water report, experiment, decision chat |
| `telemetry` | One plain-English sentence per server for the quarter (see the decision below) |
| `feedback` | Corrections taught by engineers during use |
| `outcomes` | Tickets Economos opened, with their reasons and sources |
| `checkpoints` | Entire checkpoint excerpts, so Economos can explain how it was built |

All of it is grounded in `ontology/datacore_ecomind.owl` (facilities, servers, rows, clusters, cooling configurations, incidents, experiments, people), so the graph uses DataCore's real entities and relations.

## Built with Claude Code, tracked by Entire
`entire enable` was run before the first code change. Linked commits carry `Entire-Checkpoint` trailers, the checkpoints are pushed with the code, and the repo is mirrored on Entire.

**Decision checkpoint `01M9XKR6FK324TMW9FKKEPK59M`:** should telemetry go into Cognee as raw CSV rows or as one sentence per server? We ran both. Raw rows lost the quarter's energy total and missed one of the two idle servers. Sentences got both right, so the numbers stay in SQLite and only the summaries go into Cognee. Full write-up: [DECISIONS.md](DECISIONS.md).

```
entire checkpoint explain 01M9XKR6FK324TMW9FKKEPK59M
git show 2822c42 --stat
```

The checkpoint excerpt is also loaded into Cognee, so you can ask Economos: **"Why does Economos summarize telemetry before storing it?"** It answers from the checkpoint and cites its ID.

## Bonus criteria implemented
- **Explains its own development:** Entire checkpoint loaded into Cognee and answerable in the app.
- **Memory that learns:** teach a correction, Cognee `improve` runs, and the next session's answer changes.
- **Ontology grounding:** DataCore OWL ontology passed to `cognee.remember`.
- **Agent actions:** opens tickets with sources attached and remembers them as outcomes.
- **Visible memory:** live knowledge graph coloured by ontology class, plus the recalled context behind each answer.
- **Secured with Snyk:** dependency scan, fixable issue fixed, the rest documented in [SECURITY.md](SECURITY.md).
- **Honest answers:** evidence tags (measured, estimated, illustrative) and a "What we don't know" box.

## Run it
```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```
Create `.env`:
```
LLM_PROVIDER=gemini
LLM_MODEL=gemini/gemini-3.5-flash-lite
LLM_API_KEY=<your Gemini key>
EMBEDDING_PROVIDER=fastembed
EMBEDDING_MODEL=BAAI/bge-small-en-v1.5
EMBEDDING_DIMENSIONS=384
# optional fallback LLM
AISA_API_KEY=<your AIsa key>
```
Build memory once (about 5 minutes), then start the app:
```
.venv/bin/python -m app.ingest --reset
./demo_reset.sh          # restores the clean memory snapshot and starts http://localhost:8000
```
Run `./demo_reset.sh` before each demo so the "teach a correction" step starts from clean memory. Embeddings run locally; the LLM falls back across Gemini models, then AIsa, when the free tier is busy.

## Project layout
- `data/` sample sources and telemetry CSV, plus the Entire checkpoint excerpt
- `ontology/` DataCore OWL ontology and a readable summary
- `app/memory.py` Cognee remember, recall, improve, forget and the graph view
- `app/agent.py` recall, telemetry, answer with evidence, tickets
- `app/telemetry.py` SQLite store and per-server summaries
- `static/index.html` the UI
- `scripts/` decision experiment, demo reset, checkpoint loader

## What's next
- Connect real telemetry (DCIM, BMS, metered water) in place of the sample CSV.
- Expose memory through the Cognee MCP server so other agents (capacity planning, on-call) share the same graph, with isolation per site.
- Write tickets into a real tracker such as Jira or ServiceNow.
- Proactive alerts: warn before a forecast heat wave when a site is configured outside its tested range.
- Feed every Entire checkpoint into Cognee automatically, so Economos can answer any "why is it built this way?" question.
