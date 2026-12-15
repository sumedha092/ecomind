"""EcoMind web server. Run: .venv/bin/uvicorn app.server:app --port 8000"""
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI  # noqa: E402
from fastapi.responses import FileResponse  # noqa: E402
from pydantic import BaseModel  # noqa: E402

from app import agent, memory, telemetry  # noqa: E402

STATIC = Path(__file__).resolve().parent.parent / "static"
app = FastAPI(title="EcoMind")


class Ask(BaseModel):
    question: str
    session_id: str | None = None


class Feedback(BaseModel):
    text: str
    author: str = "engineer"


@app.on_event("startup")
def _startup():
    telemetry.load_csv()


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")


@app.post("/api/ask")
async def ask(body: Ask):
    return await agent.ask(body.question, body.session_id)


@app.post("/api/feedback")
async def feedback(body: Feedback):
    await memory.learn_correction(body.text, body.author)
    return {"ok": True}


@app.get("/api/graph")
async def graph():
    return await memory.graph_snapshot()


@app.get("/api/tickets")
def tickets():
    return agent.list_tickets()


@app.get("/api/telemetry")
def tele():
    return {"servers": telemetry.server_summaries(), "idle": telemetry.idle_servers()}
