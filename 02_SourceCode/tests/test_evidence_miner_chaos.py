"""1,500-Iteration Chaos Stress Test & Invariant Verification for FactPulse."""

from __future__ import annotations

import json
import random
import sys
import time
from dataclasses import asdict
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from evidence_miner import (  # noqa: E402
    EvidenceSource,
    FactPulseEvidenceMiner,
    demo_flight_rumor_scenario,
)


def run_chaos_suite(iterations: int = 1500) -> dict:
    miner = FactPulseEvidenceMiner(vram_gb=1.22)

    # 1. Flagship everyday-life flight rumor scenario
    q, ctx, srcs = demo_flight_rumor_scenario()
    flagship = miner.mine(q, srcs, ctx)
    assert flagship.total_raw_sources == 8
    assert flagship.duplicates_collapsed == 4, f"Expected 4 duplicates collapsed, got {flagship.duplicates_collapsed}"
    assert flagship.manipulation_alert is True
    assert flagship.recommended_stance == "NO", f"Expected NO, got {flagship.recommended_stance}"
    assert flagship.zdr_residual_mb == 0.0
    assert flagship.worm_receipt.startswith("WORM-FACTPULSE-")

    # 2. VRAM E-STOP Hard Fuse test (>= 50 GB must raise)
    vram_fuse_ok = False
    try:
        FactPulseEvidenceMiner(vram_gb=51.5)
    except RuntimeError:
        vram_fuse_ok = True
    assert vram_fuse_ok, "VRAM 50GB E-STOP failed to trip!"

    # 3. 1,500-iteration randomized chaos stress test
    rng = random.Random(20261205)
    latencies = []
    t0 = time.perf_counter()
    for i in range(iterations):
        n_bots = rng.randint(2, 6)
        batch = [
            EvidenceSource(
                f"P-{i}-1",
                "https://reuters.com/markets/update",
                f"Official market registry confirms settlement rate at {4 + (i % 3)}.25 percent on Dec {5 + (i % 6)}.",
                rng.uniform(0.5, 24.0),
                "NO",
            ),
            EvidenceSource(
                f"P-{i}-2",
                "https://sec.gov/filing/q4",
                f"Primary regulatory filing shows zero emergency fee change for cycle {i % 12}.",
                rng.uniform(1.0, 36.0),
                "NO",
            ),
        ]
        for b in range(n_bots):
            batch.append(
                EvidenceSource(
                    f"B-{i}-{b}",
                    f"https://viral-rumor.net/b/{b}",
                    "SHOCKING panic rumor viral spike guaranteed emergency hike tonight rebook now!",
                    rng.uniform(0.1, 2.0),
                    "YES",
                )
            )
        res = miner.mine(f"Chaos Market Question #{i}", batch)
        assert res.zdr_residual_mb == 0.0
        assert res.duplicates_collapsed == n_bots - 1
        assert res.recommended_stance == "NO"
        latencies.append(res.latency_ms)

    total_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    avg_ms = round(sum(latencies) / len(latencies), 4)
    p99_ms = round(sorted(latencies)[int(len(latencies) * 0.99)], 4)
    assert avg_ms < 1.0, f"Average latency {avg_ms} ms exceeded 1.0 ms target"

    report = {
        "status": "ALL_PASS",
        "iterations": iterations,
        "total_time_ms": total_ms,
        "avg_latency_ms": avg_ms,
        "p99_latency_ms": p99_ms,
        "vram_fuse_estop_verified": vram_fuse_ok,
        "zdr_residual_mb": 0.0,
        "flagship_brief": asdict(flagship),
    }
    return report


if __name__ == "__main__":
    rep = run_chaos_suite(1500)
    out_path = Path(__file__).resolve().parents[2] / "08_Benchmarks" / "benchmark_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(rep, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in rep.items() if k != "flagship_brief"}, indent=2))
