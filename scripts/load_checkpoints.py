"""Load Entire checkpoint excerpts (data/checkpoint_*.md) into Cognee so EcoMind can explain its own development."""
import asyncio
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from app import memory  # noqa: E402


async def main():
    files = sorted((Path(__file__).resolve().parent.parent / "data").glob("checkpoint_*.md"))
    await memory.remember([p.read_text() for p in files], "checkpoints")
    print(f"Loaded {len(files)} checkpoint excerpt(s)")


if __name__ == "__main__":
    asyncio.run(main())
