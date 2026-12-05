# FactPulse :: Architecture Whitepaper (4-Diagram 1-Table Spec-First)

> **Tournament**: Agent Arena Competition: Evidence Mining (Delphi x Gensyn on DoraHacks)  
> **Team**: PHANToM GRID (Architected & Led by Jack Hu; Produced by Commander Xiaomi)  
> **Version**: v1.0.0 | **Compliance**: Pure ASCII, 0% CJK Leak, 50GB VRAM Fuse, 3-Pass DoD ZDR (0.00 MB)

## 1. Everyday Life Problem & Market Motivation
Everyday families, travelers, buyers, and Delphi prediction-market forecasters face the same trap: **one unverified rumor copy-pasted 40 times looks like 40 independent confirmations**. Standard LLM search wrappers count volume instead of independence, amplifying coordinated hype while leaking private user queries into cloud logs.

**FactPulse** collapses echo-chamber reposts into canonical origin clusters, scores each independent claim on **Recency (25%)**, **Clarity (30%)**, and **Source Independence (45%)**, flags coordinated manipulation in real time, and wipes raw query buffers via **3-Pass DoD ZDR (`0xAA -> 0x55 -> 0x00`, 0.00 MB residual)**.

## 2. Diagram 1 — System Topology (3-Box Macro Architecture)
```mermaid
graph TD
    A["1. Everyday Question or Delphi Market + Public Links"] --> B["2. FactPulse Evidence Miner (Echo Collapse + Independence Scoring)"]
    B --> C["3. Cited Evidence Brief + Manipulation Alert + 0.00MB ZDR Receipt"]
```

## 3. Diagram 2 — Full Lifecycle Sequence
```mermaid
sequenceDiagram
    participant U as User / Delphi Forecaster
    participant M as FactPulse Miner
    participant D as Echo-Chamber Deduplicator
    participant Z as 3-Pass DoD ZDR Guard
    U->>M: 1. Submit market question + candidate links
    M->>D: 2. 3-shingle Jaccard clustering (>= 0.52)
    D-->>M: 3. Canonical origin clusters + duplicate counts
    M->>M: 4. Weighted score (Recency 25% + Clarity 30% + Independence 45%)
    M->>Z: 5. Physical 3-pass overwrite (0xAA -> 0x55 -> 0x00)
    Z-->>U: 6. Cited Evidence Brief + WORM SHA-256 Receipt (0.00 MB residual)
```

## 4. Diagram 3 — Manipulation & Damping State Machine
```mermaid
stateDiagram-v2
    [*] --> INGRESS
    INGRESS --> VRAM_CHECK
    VRAM_CHECK --> E_STOP: VRAM >= 50 GB
    VRAM_CHECK --> ECHO_COLLAPSE: VRAM < 50 GB
    ECHO_COLLAPSE --> MANIPULATION_FLAGGED: Dupes >= 3 on low-trust domain
    ECHO_COLLAPSE --> INDEPENDENT_SCORING: Verified distinct origins
    MANIPULATION_FLAGGED --> INDEPENDENT_SCORING: Apply 0.35x Sybil damping
    INDEPENDENT_SCORING --> ZDR_WIPE
    ZDR_WIPE --> SEALED_BRIEF: Residual == 0.00 MB
    SEALED_BRIEF --> [*]
```

## 5. Diagram 4 — Safety Boundary & Atomic Reclaim
```mermaid
graph LR
    I["Raw Query Buffer"] --> F["50 GB VRAM E-STOP Fuse"]
    F --> C["Deterministic Claim Scorer (< 1.0 ms)"]
    C --> W["3-Pass ZDR Wipe (0xAA -> 0x55 -> 0x00)"]
    W --> R["Atomic Reclaim + WORM SHA-256 Receipt (0.00 MB)"]
```

## 6. Table 1 — Four-Phase Defense Matrix
| Phase | Resource Budget | Fatal Failure Mode | Hard Gate Assertion | Remediation / Fallback |
| :--- | :--- | :--- | :--- | :--- |
| **Phase 1: Ingress** | RAM < 64 MB | Empty/malformed source payload | `len(sources) >= 1` | Immediate deterministic `ValueError` rejection |
| **Phase 2: Echo Collapse** | CPU < 0.5 ms | Coordinated Sybil repost flood | `jaccard >= 0.52` cluster collapse | 0.35x independence damping + red alert |
| **Phase 3: Compute & Fuse** | VRAM < 50 GB | Memory runaway / OOM | `vram_gb < 50.0` hard fuse | Instant `RuntimeError` E-STOP halt |
| **Phase 4: Governance** | Disk Residual 0.00 MB | Private query data leak | `zdr_residual_mb == 0.0` | 3-Pass DoD overwrite + WORM SHA-256 seal |
