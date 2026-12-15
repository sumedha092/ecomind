"""Synthetic server telemetry in a small SQLite store (the live-metrics side of EcoMind).

Cognee holds the institutional memory (docs, decisions, outcomes); this store holds
the numbers. The agent combines both.
"""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "server_telemetry_q3_2026.csv"
DB_PATH = ROOT / "storage" / "telemetry.db"


def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def load_csv() -> int:
    con = connect()
    con.execute("DROP TABLE IF EXISTS telemetry")
    con.execute(
        """CREATE TABLE telemetry (month TEXT, facility TEXT, location TEXT, server_id TEXT,
        cluster TEXT, row TEXT, workload TEXT, cooling_config TEXT, avg_ambient_max_c REAL,
        avg_utilization_pct REAL, it_energy_kwh REAL, water_allocation_l REAL)"""
    )
    with open(CSV_PATH) as f:
        rows = [tuple(r.values()) for r in csv.DictReader(f)]
    con.executemany("INSERT INTO telemetry VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", rows)
    con.commit()
    return len(rows)


def server_summaries() -> list[dict]:
    """One row per server for the quarter."""
    con = connect()
    q = """SELECT facility, location, server_id, cluster, row, workload,
           ROUND(AVG(avg_utilization_pct)) AS util_pct, ROUND(SUM(it_energy_kwh)) AS kwh_q3,
           ROUND(SUM(water_allocation_l)) AS water_l_q3
           FROM telemetry GROUP BY server_id ORDER BY facility, server_id"""
    return [dict(r) for r in con.execute(q)]


def summary_sentences() -> list[str]:
    """Turn each server's quarter into one short sentence for Cognee (see DECISIONS.md)."""
    out = []
    for s in server_summaries():
        out.append(
            f"Server {s['server_id']} in {s['facility']} ({s['location']}), {s['row']}, cluster {s['cluster']}, "
            f"runs {s['workload']} at {s['util_pct']:.0f}% average utilization in Q3 2026, "
            f"using {s['kwh_q3']:,.0f} kWh of IT energy and an illustrative {s['water_l_q3']:,.0f} L of water."
        )
    return out


def idle_servers(threshold: float = 25) -> list[dict]:
    return [s for s in server_summaries() if s["util_pct"] < threshold]


def facility_overview() -> list[dict]:
    con = connect()
    q = """SELECT facility, location, month, ROUND(SUM(it_energy_kwh)) AS kwh,
           ROUND(SUM(water_allocation_l)) AS water_l, ROUND(AVG(avg_utilization_pct)) AS util_pct
           FROM telemetry GROUP BY facility, month ORDER BY facility, month"""
    return [dict(r) for r in con.execute(q)]


if __name__ == "__main__":
    print(load_csv(), "rows loaded")
    for line in summary_sentences():
        print(line)
