"""Reset the live-demo memory: remove corrections and ticket outcomes so the 'memory that learns' step can be shown again.
Docs, telemetry and checkpoints stay. Stop the server first: python -m scripts.reset_demo"""
import asyncio
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from app import memory  # noqa: E402,F401
import cognee  # noqa: E402


async def main():
    for ds in ("feedback", "outcomes"):
        try:
            await cognee.forget(dataset=ds)
            print("forgot", ds)
        except Exception as e:
            print("skip", ds, e)
    t = Path(__file__).resolve().parent.parent / "storage" / "tickets.json"
    t.unlink(missing_ok=True)
    print("tickets cleared")


if __name__ == "__main__":
    asyncio.run(main())
