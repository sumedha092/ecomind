"""Cognee memory layer for EcoMind.

Datasets:
  docs        - incident, energy, water, experiment and decision documents
  telemetry   - one summary sentence per server per quarter (from the SQLite store)
  feedback    - corrections from engineers (the "memory that learns" loop)
  outcomes    - actions EcoMind took (tickets), so later answers know about them
  checkpoints - Entire checkpoint excerpts (EcoMind can explain its own development)

All Cognee state lives in ./storage/cognee so it survives an app restart.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORAGE = ROOT / "storage" / "cognee"
ONTOLOGY = ROOT / "ontology" / "datacore_ecomind.owl"

# Single-user demo: keep Cognee's multi-user auth out of the way. Must be set before import.
os.environ.setdefault("ENABLE_BACKEND_ACCESS_CONTROL", "false")
os.environ.setdefault("ONTOLOGY_FILE_PATH", str(ONTOLOGY))

import cognee  # noqa: E402
from cognee.modules.ontology.rdf_xml.RDFLibOntologyResolver import RDFLibOntologyResolver  # noqa: E402

cognee.config.system_root_directory(str(STORAGE / "system"))
cognee.config.data_root_directory(str(STORAGE / "data"))

DATASETS = ["docs", "telemetry", "feedback", "outcomes", "checkpoints"]


def _ontology_config() -> dict:
    return {"ontology_config": {"ontology_resolver": RDFLibOntologyResolver(ontology_file=str(ONTOLOGY))}}


async def remember(texts: list[str] | str, dataset: str, session_id: str | None = None):
    """Store text in Cognee and build/extend the graph, grounded in the DataCore ontology."""
    return await cognee.remember(
        texts, dataset_name=dataset, config=_ontology_config(), self_improvement=False, session_id=session_id
    )


async def recall(question: str, session_id: str | None = None, top_k: int = 12) -> list[dict]:
    """Runtime recall from the Cognee graph. Returns plain dicts for the UI and the agent."""
    results = await cognee.recall(
        question,
        datasets=None,  # search every dataset the user has
        top_k=top_k,
        session_id=session_id,
        include_references=True,
    )
    out = []
    for r in results or []:
        d = r.model_dump() if hasattr(r, "model_dump") else {"text": str(r)}
        out.append(d)
    return out


async def search_context(question: str) -> str:
    """Graph-completion context only (no LLM answer): the raw memory the agent reasons over."""
    res = await cognee.search(
        question, query_type=cognee.SearchType.GRAPH_COMPLETION, only_context=True, top_k=12
    )
    # Also pull the original passages (CHUNKS) so numbers are quoted exactly as the documents state them.
    try:
        chunks = await cognee.search(question, query_type=cognee.SearchType.CHUNKS, top_k=12)
    except Exception:
        chunks = []
    parts = []
    for r in chunks or []:
        sr = getattr(r, "search_result", r)
        items = sr if isinstance(sr, list) else [sr]
        for it in items:
            txt = it.get("text") if isinstance(it, dict) else str(it)
            if txt:
                parts.append("SOURCE PASSAGE: " + txt)
    for r in res or []:
        sr = getattr(r, "search_result", r)
        parts.append(sr if isinstance(sr, str) else str(sr))
    return "\n".join(parts)


async def learn_correction(text: str, author: str = "engineer"):
    """Feedback loop: store a correction, then let Cognee improve the graph with it."""
    await remember(f"Correction from {author} (supersedes earlier guidance where they conflict): {text}", "feedback")
    import asyncio

    async def _improve():
        try:
            await cognee.improve(dataset="feedback")
        except Exception as e:  # improve is a bonus; the correction is already stored
            print("improve failed:", e)

    asyncio.create_task(_improve())


async def graph_snapshot(max_nodes: int = 250) -> dict:
    """Nodes and edges for the UI graph view."""
    from cognee.infrastructure.databases.graph import get_graph_engine

    engine = await get_graph_engine()
    nodes, edges = await engine.get_graph_data()
    keep = {}
    for node_id, props in nodes:
        t = props.get("type", "")
        if t in ("DocumentChunk", "TextDocument", "TextSummary", "NodeSet") or not props.get("name"):
            continue
        keep[str(node_id)] = {"id": str(node_id), "label": props.get("name"), "type": t,
                              "ontology_valid": props.get("ontology_valid", False)}
        if len(keep) >= max_nodes:
            break
    # Fold "is_a" edges into a node's kind (Facility, Server, Incident...) so the UI can colour by ontology class.
    out_edges = []
    for s, t, rel, _ in edges:
        s, t = str(s), str(t)
        if s not in keep or t not in keep:
            continue
        if rel == "is_a" and keep[t]["type"] == "EntityType":
            keep[s]["kind"] = keep[t]["label"]
            continue
        out_edges.append({"from": s, "to": t, "label": rel})
    nodes = [n for n in keep.values() if n["type"] != "EntityType"]
    return {"nodes": nodes, "edges": out_edges}


async def reset():
    await cognee.forget(everything=True)
