"""Decision experiment: should telemetry go into Cognee as raw CSV rows or as one summary sentence per server?

Loads the raw CSV into a throwaway dataset, asks the same questions against both datasets, prints the answers,
then deletes the trial dataset. Run with the server stopped: python -m scripts.compare_telemetry_formats
"""
import asyncio
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from app import memory  # noqa: E402,F401  (configures Cognee storage)
import cognee  # noqa: E402

CSV = Path(__file__).resolve().parent.parent / "data" / "server_telemetry_q3_2026.csv"
QUESTIONS = [
    "What was phx-ai-304's average utilization and total IT energy in Q3 2026?",
    "Which DC-01 servers are under 20% utilization, and which row are they in?",
]


async def ask(q: str, dataset: str) -> str:
    res = await cognee.search(q, query_type=cognee.SearchType.GRAPH_COMPLETION, datasets=[dataset])
    return " ".join(str(getattr(r, "search_result", r)) for r in res)[:600]


async def main():
    t = time.time()
    await memory.remember(CSV.read_text(), "trial_raw_csv")
    print(f"raw CSV remembered in {time.time() - t:.0f}s")
    for q in QUESTIONS:
        print(f"\nQ: {q}")
        print(f"  RAW CSV  : {await ask(q, 'trial_raw_csv')}")
        print(f"  SENTENCES: {await ask(q, 'telemetry')}")
    await cognee.forget(dataset="trial_raw_csv")


if __name__ == "__main__":
    asyncio.run(main())
