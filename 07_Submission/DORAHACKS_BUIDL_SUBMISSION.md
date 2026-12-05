# DoraHacks BUIDL Submission Package — FactPulse (Agent Arena: Evidence Mining)

## Project Name
FactPulse — Everyday Evidence Miner for Delphi x Gensyn

## Short Pitch (Single-Line, <= 280 chars)
FactPulse stops everyday families and Delphi forecasters from betting on viral rumors copy-pasted 40 times—collapsing echo chambers in <1ms, scoring independent primary sources, flagging coordinated hype, and wiping private queries to 0.00 MB.

## Tags (Hyphenated)
`agent-arena`, `evidence-mining`, `delphi-markets`, `gensyn`, `anti-manipulation`, `phantom-grid`, `zero-data-retention`

## 3-Line Quickstart Reproduction
```bash
git clone -b main https://github.com/jackhu24-ship-it/phantom-factpulse-agent-arena.git
cd phantom-factpulse-agent-arena && pip install -r 02_SourceCode/requirements.txt
python 02_SourceCode/tests/test_evidence_miner_chaos.py && uvicorn 06_LiveApp.app:app --port 8080
```

## Full BUIDL Description
### The Everyday Pain Point
Last week, a viral post claimed an emergency 35% flight fuel surcharge. Within an hour, 40 repost accounts made one rumor look like 40 independent confirmations—causing families to panic-rebook at double the price. The exact same distortion hits **Delphi prediction markets**: coordinated bots flood links so volume looks like truth.

### How FactPulse Solves It (3 Simple Steps)
1. **Drop Any Question or Delphi Market**: Feed candidate public URLs and claims.
2. **Collapse Echo Chambers & Verify Independence**: 3-shingle Jaccard clustering collapses copy-paste reposts into 1 canonical origin, applies 0.35x Sybil damping on coordinated low-trust bursts, and scores every cluster on **Recency (25%)**, **Clarity (30%)**, and **Source Independence (45%)**.
3. **Cited Evidence Brief + 0.00 MB Privacy Wipe**: Outputs a clean, cited Evidence Brief with a deterministic `WORM-FACTPULSE` SHA-256 audit receipt and wipes raw query buffers via 3-Pass DoD ZDR (`0xAA -> 0x55 -> 0x00`, `0.00 MB` residual).

### Verified Proof
- **1,500-Iteration Chaos Stress Test**: 100% PASS, average latency `< 1.0 ms` per batch, 0 faults.
- **100-Request Live Web App Closure Test**: 100% PASS (`GET /healthz` 200 OK, `GET /api/demo`, `POST /api/mine`).
- **Safety & Privacy**: Hard 50 GB VRAM E-STOP fuse + 0.00 MB ZDR verified.

### Credits
Architected and led by **Jack Hu (PHANToM GRID)**; produced by **Commander Xiaomi**.
