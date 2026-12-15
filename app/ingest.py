"""Load EcoMind's sources into Cognee. Run once: python -m app.ingest  (add --reset to wipe first)."""
import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from app import memory, telemetry  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "data"


async def _remember_with_retry(texts, dataset: str, attempts: int = 4):
    """Gemini's free tier returns 503 'high demand' at times; Cognee's loading is incremental, so just retry."""
    for i in range(attempts):
        try:
            return await memory.remember(texts, dataset)
        except Exception as e:
            print(f"  {dataset}: attempt {i + 1} failed ({type(e).__name__}), retrying in 20s", flush=True)
            await asyncio.sleep(20)
    raise RuntimeError(f"could not load {dataset}")


async def main(reset: bool = False):
    if reset:
        await memory.reset()
    docs = [p.read_text() for p in sorted(DATA.glob("0*.md"))]
    print(flush=True); print(f"Remembering {len(docs)} documents into 'docs'...")
    await _remember_with_retry(docs, "docs")

    telemetry.load_csv()
    sentences = telemetry.summary_sentences()
    print(flush=True); print(f"Remembering {len(sentences)} telemetry summaries into 'telemetry'...")
    await _remember_with_retry("\n".join(sentences), "telemetry")

    checkpoints = sorted(DATA.glob("checkpoint_*.md"))
    if checkpoints:
        print(flush=True); print(f"Remembering {len(checkpoints)} Entire checkpoint excerpts into 'checkpoints'...")
        await _remember_with_retry([p.read_text() for p in checkpoints], "checkpoints")
    print("Done. Memory is stored in storage/cognee and survives restarts.")


if __name__ == "__main__":
    asyncio.run(main(reset="--reset" in sys.argv))
