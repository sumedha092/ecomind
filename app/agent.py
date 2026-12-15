"""EcoMind agent: recalls from Cognee, checks live telemetry, answers, and can act (create tickets)."""
import asyncio
import json
import os
import uuid
from datetime import datetime
from pathlib import Path

import litellm

litellm.drop_params = True

from app import memory, telemetry

TICKETS = Path(__file__).resolve().parent.parent / "storage" / "tickets.json"

SYSTEM = """You are Economos (formerly called EcoMind in older documents), the sustainability memory agent for DataCore's data centers
(DC-01 Phoenix water-cooled AI, DC-02 Oregon air-cooled storage, DC-03 Texas hybrid).
Answer ONLY from the MEMORY (recalled from the Cognee knowledge graph) and the LIVE TELEMETRY below.
If memory does not contain the answer, say you don't remember it. Corrections from engineers override older guidance.
Quote numbers exactly as the SOURCE PASSAGES state them; never round, recompute or invent a number.
Be complete: whenever an improvement was partly weather, ALWAYS give both the raw change (e.g. raw WUE fell X%) and the weather-adjusted estimate; when
recommending an action, give the evidence for the problem (utilization, energy share vs share of work, totals, water)
AND why the obvious alternative was rejected (earlier incidents, related experiments such as EXP-009 and their numbers).
State the tested range of any configuration you recommend. Per-server water comes from the telemetry, not a report.
Quote the key numbers (WUE, kWh, %, dates, temperatures) and owners. Name the source documents you used (e.g. INC-2041, EXP-017, DEC-031, Q3 Energy Report, Q3 Water Report,
Correction from <name>, Ticket ECO-xxx, Entire checkpoint <id>).
Return JSON: {"answer": str (markdown, concise), "sources": [str],
 "recommendation": {"title": str, "action": str, "why": str} or null,
 "create_ticket": bool (true only if the user asks what to do about a concrete problem and an action is clear),
 "evidence": [{"value": str (a number from your answer, e.g. "WUE 1.90 L/kWh"), "source": str (doc id),
               "tag": "measured" | "estimated" | "illustrative"}],
 "unknowns": [str] (what memory says is NOT known or not proven; for untested ranges state the highest tested value,
   e.g. "Configuration B was never tested above 41°C"; include weather confounds),
 "out_of_range": bool (true if the question asks about conditions beyond what was tested, e.g. above 41°C for Configuration B)}
Tagging rules: metered site figures (WUE, site water, kWh, utilization, temperatures) are "measured"; weather-adjusted
or projected savings and "about" figures are "estimated"; any per-server water figure is ALWAYS "illustrative"
(it is IT energy x site WUE, not metered)."""


def _model() -> str:
    provider = os.getenv("LLM_PROVIDER", "openai")
    model = os.getenv("AGENT_MODEL") or os.getenv("LLM_MODEL", "gpt-4o-mini")
    return model if provider == "openai" or "/" in model else f"{provider}/{model}"


def _candidates() -> list[dict]:
    """Primary model, then Gemini siblings, then AIsa (qwen-flash, free credits) if AISA_API_KEY is set."""
    gem_key = os.getenv("LLM_API_KEY")
    out = [{"model": _model(), "api_key": gem_key}]
    for m in os.getenv("AGENT_FALLBACKS", "gemini/gemini-3.1-flash-lite,gemini/gemini-flash-lite-latest").split(","):
        if m:
            out.append({"model": m, "api_key": gem_key})
    if os.getenv("AISA_API_KEY"):
        out.append({"model": "openai/" + os.getenv("AISA_MODEL", "qwen-flash"),
                    "api_key": os.getenv("AISA_API_KEY"), "api_base": "https://api.aisa.one/v1"})
    return out


async def _complete(messages: list[dict]):
    last = None
    for c in _candidates():
        try:
            return await litellm.acompletion(messages=messages, response_format={"type": "json_object"},
                                             num_retries=1, timeout=60, **c)
        except Exception as e:  # 503 "high demand", 429 quota, timeouts: try the next model
            print(f"model {c['model']} failed: {type(e).__name__}")
            last = e
    raise last


def list_tickets() -> list[dict]:
    return json.loads(TICKETS.read_text()) if TICKETS.exists() else []


async def create_ticket(rec: dict, sources: list[str]) -> dict:
    tickets = list_tickets()
    t = {
        "id": f"ECO-{100 + len(tickets) + 1}",
        "title": rec.get("title", "EcoMind recommendation"),
        "action": rec.get("action", ""),
        "why": rec.get("why", ""),
        "sources": sources,
        "created": datetime.now().isoformat(timespec="minutes"),
        "status": "open",
    }
    tickets.append(t)
    TICKETS.parent.mkdir(exist_ok=True)
    TICKETS.write_text(json.dumps(tickets, indent=2))
    # Outcomes go back into memory, so the next session knows the ticket exists.
    # Runs in the background so the answer is not held up by graph building.
    asyncio.create_task(_remember_outcome(t, sources))
    return t


async def _remember_outcome(t: dict, sources: list[str]):
    try:
        await memory.remember(
            f"Ticket {t['id']} was opened by EcoMind on {t['created']}: {t['title']}. Action: {t['action']}. "
            f"Reason: {t['why']}. Based on: {', '.join(sources)}.",
            "outcomes",
        )
    except Exception as e:
        print("could not store ticket outcome:", e)


async def ask(question: str, session_id: str | None = None) -> dict:
    session_id = session_id or str(uuid.uuid4())
    context = await memory.search_context(question)
    recalled = await memory.recall(question, session_id=session_id)
    recall_text = "\n".join(
        str(r.get("text") or r.get("content") or r.get("answer") or "") for r in recalled
    )
    live = {
        "idle_servers_under_25pct": telemetry.idle_servers(),
        "facility_months": telemetry.facility_overview(),
    }
    msg = (
        f"MEMORY (Cognee graph context):\n{context}\n\nMEMORY (Cognee recall):\n{recall_text}\n\n"
        f"LIVE TELEMETRY (SQLite):\n{json.dumps(live)}\n\nQUESTION: {question}"
    )
    resp = await _complete([{"role": "system", "content": SYSTEM}, {"role": "user", "content": msg}])
    raw = resp.choices[0].message.content
    try:
        out = json.loads(raw[raw.find("{"): raw.rfind("}") + 1])
    except Exception:
        out = {"answer": raw, "sources": [], "recommendation": None, "create_ticket": False}
    # Tidy source names: documents start with markdown headings, so the model sometimes copies "# Title".
    clean = lambda x: str(x).lstrip("#").strip()  # noqa: E731
    out["sources"] = [clean(x) for x in out.get("sources", [])]
    for e in out.get("evidence", []) or []:
        if isinstance(e, dict) and "source" in e:
            e["source"] = clean(e["source"])
    ticket = None
    if out.get("create_ticket") and out.get("recommendation"):
        ticket = await create_ticket(out["recommendation"], out.get("sources", []))
    return {
        "session_id": session_id,
        "answer": out.get("answer", ""),
        "sources": out.get("sources", []),
        "recommendation": out.get("recommendation"),
        "ticket": ticket,
        "evidence": out.get("evidence", []),
        "unknowns": out.get("unknowns", []),
        "out_of_range": bool(out.get("out_of_range")),
        "memory": {"graph_context": context[:4000], "recall": recalled[:8]},
    }
