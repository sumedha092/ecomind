"""Rebuild demo memory from scratch: wipe Cognee, reload docs + telemetry + Entire checkpoints, clear tickets.
Use before a demo run so the 'memory that learns' step starts clean (forgetting one dataset can leave derived
graph nodes behind). Stop the server first. Takes ~5 minutes: python -m scripts.reset_demo"""
import asyncio
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from app import ingest  # noqa: E402

if __name__ == "__main__":
    (Path(__file__).resolve().parent.parent / "storage" / "tickets.json").unlink(missing_ok=True)
    asyncio.run(ingest.main(reset=True))
