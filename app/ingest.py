"""Load EcoMind's sources into Cognee. Run once: python -m app.ingest  (add --reset to wipe first)."""
import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from app import memory, telemetry  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "data"


async def main(reset: bool = False):
    if reset:
        await memory.reset()
    docs = [p.read_text() for p in sorted(DATA.glob("0*.md"))]
    print(f"Remembering {len(docs)} documents into 'docs'...")
    await memory.remember(docs, "docs")

    telemetry.load_csv()
    sentences = telemetry.summary_sentences()
    print(f"Remembering {len(sentences)} telemetry summaries into 'telemetry'...")
    await memory.remember("\n".join(sentences), "telemetry")

    checkpoints = sorted(DATA.glob("checkpoint_*.md"))
    if checkpoints:
        print(f"Remembering {len(checkpoints)} Entire checkpoint excerpts into 'checkpoints'...")
        await memory.remember([p.read_text() for p in checkpoints], "checkpoints")
    print("Done. Memory is stored in storage/cognee and survives restarts.")


if __name__ == "__main__":
    asyncio.run(main(reset="--reset" in sys.argv))
