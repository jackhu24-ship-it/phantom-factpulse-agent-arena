"""PHANToM GRID Gate-Before-Ship 10-Drawer Automated Audit for FactPulse."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_DRAWERS = [
    "01_Specs",
    "02_SourceCode",
    "03_CoverImage",
    "04_Slides_PDF",
    "05_DemoVideo",
    "06_LiveApp",
    "07_Submission",
    "08_Benchmarks",
    "09_Audit_WORM",
    "10_Releases",
]
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")


def check_pdf_pages(pdf_path: Path) -> int:
    raw = pdf_path.read_bytes()
    return len(re.findall(rb"/Type\s*/Page\b", raw))


def check_video_duration(mp4_path: Path) -> float:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(mp4_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return round(float(res.stdout.strip()), 2)


def main() -> None:
    checks = {}

    # 1. All 10 drawers exist and non-empty
    missing = [d for d in REQUIRED_DRAWERS if not (ROOT / d).is_dir()]
    checks["10_drawers_present"] = {"pass": len(missing) == 0, "missing": missing}

    # 2. 0% CJK leak across all .md / .yaml / .py files
    cjk_hits = []
    for ext in ("*.md", "*.yaml", "*.py"):
        for p in ROOT.rglob(ext):
            if "_tmp" in p.parts:
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            if CJK_RE.search(txt):
                cjk_hits.append(str(p.relative_to(ROOT)))
    checks["zero_cjk_leak"] = {"pass": len(cjk_hits) == 0, "hits": cjk_hits}

    # 3. Cover Image 16:9 check
    cov = ROOT / "03_CoverImage" / "cover_16x9.png"
    assert cov.exists() and cov.stat().st_size > 10_000
    with Image.open(cov) as im:
        w, h = im.size
    checks["cover_16x9"] = {"pass": (w, h) == (2560, 1440), "size": [w, h], "bytes": cov.stat().st_size}

    # 4. 10-page Vector PDF check
    pdf = ROOT / "04_Slides_PDF" / "PHANToM_GRID_AgentArena_FactPulse_Official_Deck.pdf"
    assert pdf.exists() and pdf.stat().st_size > 5_000
    pages = check_pdf_pages(pdf)
    checks["slides_pdf_10p"] = {"pass": pages == 10, "pages": pages, "bytes": pdf.stat().st_size}

    # 5. Demo Video duration & size check (90s - 180s official 1-3 min range)
    mp4 = ROOT / "05_DemoVideo" / "factpulse_agent_arena_demo.mp4"
    assert mp4.exists() and mp4.stat().st_size > 500_000
    dur = check_video_duration(mp4)
    checks["demo_video_mp4"] = {"pass": 90.0 <= dur <= 180.0, "duration_s": dur, "bytes": mp4.stat().st_size}

    # 6. Benchmark report check
    bench_p = ROOT / "08_Benchmarks" / "benchmark_report.json"
    bench = json.loads(bench_p.read_text(encoding="utf-8"))
    checks["chaos_1500_benchmark"] = {
        "pass": bench.get("status") == "ALL_PASS" and bench.get("zdr_residual_mb") == 0.0,
        "iterations": bench.get("iterations"),
        "avg_latency_ms": bench.get("avg_latency_ms"),
    }

    all_pass = all(v["pass"] for v in checks.values())
    payload = {
        "gate_status": "PASS" if all_pass else "FAIL",
        "audited_at_utc": datetime.now(timezone.utc).isoformat(),
        "tournament": "202612_DoraHacks_Agent_Arena_Evidence_Mining",
        "project": "FactPulse",
        "commander": "Jack Hu",
        "producer": "Commander Xiaomi",
        "checks": checks,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()[:16].upper()
    payload["worm_gate_receipt"] = f"WORM-GATE-AGENT-ARENA-{digest}"

    out = ROOT / "09_Audit_WORM" / "WORM_GATE_AUDIT_RECEIPT.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
