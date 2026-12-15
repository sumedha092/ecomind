# Economos

A data-center memory agent for DataCore (fictional): DC-01 Phoenix (water-cooled AI), DC-02 Oregon (air-cooled storage), DC-03 Texas (hybrid). Economos remembers incidents, reports, experiments, engineering decisions and corrections in a **Cognee** knowledge graph grounded in a DataCore ontology, combines them with live server telemetry, answers with evidence, and acts (opens tickets). Built with Claude Code, tracked by **Entire**.

## How it works
- `data/` five small sources (incident INC-2041, Q3 energy and water reports, experiment EXP-017, decision chat DEC-031) plus server telemetry CSV, all sample data.
- `ontology/datacore_ecomind.owl` grounds the graph in real entities (Facility, Server, Row, CoolingConfiguration, Incident...).
- `app/telemetry.py` SQLite store for the numbers; one summary sentence per server goes into Cognee (see `DECISIONS.md`).
- `app/memory.py` Cognee remember / recall / improve / forget, datasets `docs`, `telemetry`, `feedback`, `outcomes`, `checkpoints`. State lives in `storage/cognee`, so memory survives restarts.
- `app/agent.py` recalls from Cognee at runtime, checks telemetry, answers with sources, evidence tags (measured / estimated / illustrative) and "what we don't know", and opens tickets that are written back into memory.
- `static/index.html` chat, teach-a-correction box, recommendation card, evidence panel, live knowledge graph.

## Run
```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
# .env: LLM_PROVIDER=gemini, LLM_MODEL=gemini/gemini-3.5-flash-lite, LLM_API_KEY=<gemini key>,
#       EMBEDDING_PROVIDER=fastembed, EMBEDDING_MODEL=BAAI/bge-small-en-v1.5, EMBEDDING_DIMENSIONS=384
#       optional AISA_API_KEY=<key> as a fallback LLM
.venv/bin/python -m app.ingest --reset      # build memory (about 5 min)
./demo_reset.sh                              # restore the clean snapshot and start http://localhost:8000
```

## Entire
Decision checkpoint `01M9XKR6FK324TMW9FKKEPK59M`: raw CSV rows vs one sentence per server (`DECISIONS.md`). Its excerpt is loaded into Cognee, so Economos can answer "Why does Economos summarize telemetry before storing it?".

Security: see `SECURITY.md` (Snyk).
