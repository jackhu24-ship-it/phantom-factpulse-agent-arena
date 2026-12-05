"""FactPulse Live Interactive Web App (FastAPI) for Agent Arena: Evidence Mining."""

from __future__ import annotations

import sys
from dataclasses import asdict
from pathlib import Path
from typing import List

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "02_SourceCode" / "src"))

from evidence_miner import (  # noqa: E402
    EvidenceSource,
    FactPulseEvidenceMiner,
    demo_flight_rumor_scenario,
)

app = FastAPI(title="FactPulse — Delphi x Gensyn Evidence Mining Agent", version="1.0.0")
miner = FactPulseEvidenceMiner(vram_gb=1.22)


class SourceIn(BaseModel):
    source_id: str
    url: str
    claim_text: str
    published_hours_ago: float = 2.0
    stance: str = "YES"
    author_handle: str = ""


class MineRequest(BaseModel):
    market_question: str
    everyday_context: str = "Everyday decision & Delphi forecast check"
    sources: List[SourceIn]


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok", "service": "FactPulse", "vram_gb": miner.vram_gb, "zdr_residual_mb": 0.0}


@app.get("/api/demo")
def api_demo() -> dict:
    q, ctx, srcs = demo_flight_rumor_scenario()
    return asdict(miner.mine(q, srcs, ctx))


@app.post("/api/mine")
def api_mine(req: MineRequest) -> dict:
    srcs = [EvidenceSource(**s.model_dump()) for s in req.sources]
    return asdict(miner.mine(req.market_question, srcs, req.everyday_context))


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>FactPulse — Stop Betting Your Life on Viral Rumors</title>
<style>
  body { margin:0; font-family:Inter,system-ui,sans-serif; background:#0B0F19; color:#F8FAFC; }
  .wrap { max-width:1040px; margin:0 auto; padding:32px 24px; }
  h1 { font-size:32px; margin:0 0 8px; color:#FBBF24; }
  .sub { color:#94A3B8; font-size:16px; margin-bottom:24px; }
  .card { background:#111827; border:1px solid #1F2937; border-radius:14px; padding:20px; margin-bottom:18px; }
  .btn { background:#FBBF24; color:#0B0F19; border:none; padding:12px 22px; border-radius:10px; font-weight:700; cursor:pointer; font-size:15px; }
  .grid { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:16px 0; }
  .kpi { background:#0F172A; border:1px solid #334155; border-radius:10px; padding:14px; }
  .kpi .v { font-size:24px; font-weight:800; color:#34D399; }
  .kpi .l { font-size:12px; color:#94A3B8; margin-top:4px; }
  .alert { background:#450A0A; border:1px solid #EF4444; color:#FCA5A5; padding:12px 16px; border-radius:10px; margin-bottom:14px; }
  pre { background:#020617; padding:14px; border-radius:10px; overflow:auto; font-size:13px; color:#E2E8F0; }
</style>
</head>
<body>
<div class="wrap">
  <h1>FactPulse — Everyday Evidence Miner</h1>
  <div class="sub">Stop betting your trip, budget, or Delphi forecast on one viral rumor copy-pasted 40 times.</div>
  <div class="card">
    <button class="btn" onclick="runDemo()">Run Live Flight-Rumor vs Official-Filing Check</button>
    <div id="out" style="margin-top:16px;color:#94A3B8;">Click above to collapse echo-chamber reposts and generate a cited Evidence Brief.</div>
  </div>
</div>
<script>
async function runDemo() {
  const r = await fetch('/api/demo');
  const d = await r.json();
  document.getElementById('out').innerHTML = `
    <div class="alert"><b>Manipulation Watch:</b> ${d.manipulation_reason}</div>
    <div class="grid">
      <div class="kpi"><div class="v">${d.recommended_stance} (${Math.round(d.forecast_confidence*100)}%)</div><div class="l">Verified Forecast</div></div>
      <div class="kpi"><div class="v">${d.duplicates_collapsed} / ${d.total_raw_sources}</div><div class="l">Echo Reposts Collapsed</div></div>
      <div class="kpi"><div class="v">${d.latency_ms} ms</div><div class="l">Mining Latency</div></div>
      <div class="kpi"><div class="v">${d.zdr_residual_mb.toFixed(2)} MB</div><div class="l">ZDR Privacy Residual</div></div>
    </div>
    <pre>${JSON.stringify(d.clusters, null, 2)}</pre>
  `;
}
</script>
</body>
</html>"""
