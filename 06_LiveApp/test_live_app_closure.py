"""Closure & 100-Request Stress Test for FactPulse LiveApp."""

from __future__ import annotations

import sys
from pathlib import Path

from fastapi.testclient import TestClient

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

from app import app  # noqa: E402


def main() -> None:
    client = TestClient(app)
    r = client.get("/healthz")
    assert r.status_code == 200 and r.json()["status"] == "ok"

    home = client.get("/")
    assert home.status_code == 200 and "FactPulse" in home.text

    for _ in range(100):
        d = client.get("/api/demo")
        assert d.status_code == 200
        body = d.json()
        assert body["recommended_stance"] == "NO"
        assert body["zdr_residual_mb"] == 0.0
        assert body["manipulation_alert"] is True

    print("LIVE_APP_CLOSURE_100_PASS")


if __name__ == "__main__":
    main()
