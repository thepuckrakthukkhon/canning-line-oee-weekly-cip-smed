# High-Speed Canning Line OEE & Weekly CIP Optimization (SMED Study)

![OEE Scope](https://img.shields.io/badge/OEE%20Analysis-192%20hrs%20(6%20Stations)-0f172a?style=flat-square)
![Time Study](https://img.shields.io/badge/SMED%20Study-306%20min%20Weekly%20CIP-1d4ed8?style=flat-square)
![Tooling](https://img.shields.io/badge/Python-Matplotlib%20Decision%20Matrix-7c3aed?style=flat-square)
![Impact](https://img.shields.io/badge/Projected%20Saving-35--45%20min%2Fcycle%20(%2B70k--90k%20cans%2Fwk)-047857?style=flat-square)

> **Engineering Documentation & Standard Operating Procedure (SOP)** — OEE downtime analysis, end-to-end 6-station fault mapping, standardized SMED time-motion audit procedure, and Python decision-matrix tooling developed during a Production Engineering Short Internship on a **High-Speed Beverage Canning Line (2,000 cans/min, 164-valve cold filler)**.

### Documentation & Procedure Index

| Doc ID | Category | File | Purpose |
| :--- | :--- | :--- | :--- |
| `README` | **Documentation** | [`README.md`](./README.md) | Executive overview, OEE Pareto, time-motion & SMED roadmap |
| `DOC-CIP-001` | **Documentation** | [`docs/smed_time_study_and_fault_map.md`](./docs/smed_time_study_and_fault_map.md) | 192-hr OEE breakdown, CIP matrix logic & 6-station fault map |
| `SOP-CIP-001` | **Procedure (SOP)** | [`procedures/SOP-CIP-001_Weekly_CIP_Time_Motion_and_SMED_Audit.md`](./procedures/SOP-CIP-001_Weekly_CIP_Time_Motion_and_SMED_Audit.md) | Step-by-step Weekly CIP audit, anomaly checklist & SMED scoring SOP |
| `TPL-CIP` | **Records / Forms** | [`templates/cip_time_study_log.csv`](./templates/cip_time_study_log.csv) | Stopwatch log sheet (`Auto` / `Manual` / `Wait` + SMED tags) |
| `SCR-CIP` | **Analysis Tool** | [`scripts/impact_effort_matrix.py`](./scripts/impact_effort_matrix.py) | Reproducible Python/Matplotlib 4-quadrant decision matrix |

---

## Executive Summary

On a continuous **2,000 cans/min** canning line, **every 1 minute of unplanned or planned downtime costs 2,000 cans of lost capacity**. Analyzing **192 hours (8 full days)** of automated LineView OEE telemetry (~9.48 million cans produced) revealed that **Planned & External downtime accounted for 40.6% of all line loss**, with **Weekly CIP (Clean-In-Place)** ranking in the Top 3 single downtime drivers alongside **14+ hours of Filler causal losses**.

A live **306-minute (5.1-hour) time-motion study** isolated the **164-valve Filler (154 min)** as the system's critical path—where **73.4%** of the time was consumed by manual scrubbing/rework and transition waiting rather than automated wash cycles. Using SMED principles and a Python **Impact–Effort Matrix**, I authored a 14-slide management proposal detailing **4 zero-headcount improvements** projected to save **35–45 min/cycle (+70,000 to +90,000 cans/week)**.

| KPI / Study Metric | Observed Baseline | Target / Projected Outcome |
| :--- | :--- | :--- |
| **OEE Telemetry Analyzed** | **192 hrs** across 6 stations (~9.48M cans) | Prioritized Filler & Planned CIP bottlenecks |
| **Planned & External Share** | **40.6%** of total loss (32 hr 08 min) | Focus on high-leverage changeover/CIP recovery |
| **Weekly CIP Duration (Live)** | **306 min** (5 hr 06 min; Filler = 154 min) | **261–271 min** in Phase 1 (Goal: ≤ 240 min) |
| **Filler Non-Auto Share** | **73.4%** (86 min Manual + 27 min Wait) | Cut transition gaps & rework via SMED + COP fix |
| **Projected Capacity Recovery** | — | **+35–45 min/cycle** (+3.6M to +4.7M cans/year) |
| **Headcount Addition** | — | **Zero permanent headcount added** |

---

## 1. Data-Driven Prioritization: 192-Hour OEE Downtime Analysis

From 8 full production days of automated OEE telemetry, total losses reached **79 hr 13 min** (Causal Loss **46.8%**, Planned & External **40.6%**, Speed Loss **10.5%**).

<p align="center">
  <img src="./figures/oee_downtime_pareto.svg" alt="Top 5 Planned and External Downtime Pareto" width="100%">
</p>

### Why Prioritize Downtime Over Routine Rejects?
- **1 minute of line stoppage** = **2,000 cans** of lost production opportunity.
- Routine steady-state reject losses (~0.125%, or ~900 cans per 6-hour run) equal just **27 seconds** of full-speed line operation.
- Recovering **30 minutes from Weekly CIP** returns **+60,000 cans/cycle**—**66× greater** than an entire shift's normal reject volume.

---

## 2. Critical-Path Time-Motion Study (306 min Total / 154 min Filler)

Because downstream stations (Warmer, Blower, Packer, Palletizer) perform lighter dry cleaning in parallel and finish early, the **Mixing–Filler–Seamer zone** governs total line restart time. Breaking down the **154-minute Filler critical window** exposed the true bottleneck:

<p align="center">
  <img src="./figures/filler_time_motion.svg" alt="Filler Critical Path Time-Motion Breakdown and Root Cause Chain" width="100%">
</p>

### Root Cause Domino Effect
1. **Insufficient COP / Hose Water Pressure (Primary Root Cause):** Automated internal spray nozzles and wash hoses lacked adequate impingement pressure to strip sticky sugar residues from the 164-valve filler carousel.
2. **Manual Scrubbing Overload (86 min / 55.8%):** Operators spent over half the Filler window manually scrubbing residue that the automated COP system was installed to eliminate.
3. **Transition Gaps & QA Rework (27 min / 17.5%):** Residual spots triggered **2× QA rework cycles**, plus an uncoordinated 10-minute idle gap waiting to initiate the automated wash cycle.
4. **Hidden Utility Loss (Field Discovery):** Time-motion observation also uncovered a **CO₂ Mixing Unit valve auto-draining every 2 min 20 sec** (linked to a prior solenoid valve failure), meaning every extra minute of cleaning directly increased CO₂ yield loss.

---

## 3. End-to-End 6-Station Fault Mapping

Alongside OEE logs, I mapped recurring **electrical, sensor, and mechanical/process faults** across all 6 production stations to separate control-system failures from changeover procedures:

| Station | Primary Faults & Bottlenecks Mapped | Engineering Category |
| :--- | :--- | :--- |
| **1. Depalletizer & Infeed** | Can jams, guide-rail alignment, accumulation back-pressure | Mechanical / Flow |
| **2. Mixing Unit & CO₂ Loop** | Periodic **CO₂ auto-drain (every 2m20s)**; prior solenoid valve leak; non-sugar QC sampling lag | **Controls / Pneumatic** |
| **3. 164-Valve Filler (Critical)** | **14+ hrs causal loss**; flush-plate/tulip & height-adjustment interlocks during CIP entry/exit; CIP proximity sensors; low COP nozzle pressure | **Electrical / Sensor / Process** |
| **4. Can Seamer** | Lid-feed stoppages, seam-integrity trips, high-foaming zero-sugar spillovers | Mechanical / Process |
| **5. X-Ray Level Checker** | Annual-only calibration cadence; threshold drift & foam-induced rejects | **Sensor / Inspection** |
| **6. Warmer, Packer & Palletizer** | Downstream accumulation & minor packaging stops (parallel cleaning; non-critical path) | Packaging / Downstream |

> Full fault taxonomy, CIP step-selection logic (4-step vs. 3-step vs. 1-step), and phased implementation details are documented in [`docs/smed_time_study_and_fault_map.md`](./docs/smed_time_study_and_fault_map.md).

---

## 4. Prioritization Framework: Python Impact–Effort Matrix

To align management on realistic, zero-headcount actions, I evaluated 8 candidate countermeasures (`A–H`) across **Impact (1–5)** and **Implementation Effort (1–5)** using a reproducible Python/Matplotlib script ([`scripts/impact_effort_matrix.py`](./scripts/impact_effort_matrix.py)):

<p align="center">
  <img src="./figures/impact_effort_matrix.svg" alt="Impact vs Effort Matrix for Weekly CIP Optimization" width="100%">
</p>

### 4 Zero-Headcount SMED Improvements Proposed

| Priority | Action Item | SMED / Engineering Principle | Projected Saving |
| :---: | :--- | :--- | :---: |
| **Quick Win (`A`, `F`)** | **Pre-stage cleaning tools & synchronize QA inspection queue** | Convert Internal → External setup; eliminate 10-min Auto start delay | **10–15 min** |
| **Quick Win (`B`)** | **Flex-assign downstream operator for peak air-blow drying** | Parallelize bottleneck drying using already-idle downstream staff | **5–8 min** |
| **Major (`C`)** | **Restore COP nozzle & wash-hose water pressure (OEM/chemical audit)** | Eliminate root cause of manual scrubbing & 2× QA rework | **15–20 min** |
| **Major (`D`)** | **Deploy foam generator from `t = 0` instead of manual hose wash** | Standardize chemical contact time & reduce sticky residue rework | **5–10 min** |
| **Avoid (`H`)** | *Add permanent Filler headcount* | High recurring cost, low structural leverage — explicitly rejected | — |
| | **Phase 1 Combined Target (306 min → 261–271 min)** | **Zero permanent headcount added · Zero quality compromise** | **35–45 min/cycle** |

---

## Repository Structure

```text
canning-line-oee-weekly-cip-smed/
├── README.md                                                     # Executive documentation, charts & SMED roadmap
├── docs/
│   └── smed_time_study_and_fault_map.md                          # DOC-CIP-001: OEE, fault map & CIP protocol notes
├── procedures/
│   └── SOP-CIP-001_Weekly_CIP_Time_Motion_and_SMED_Audit.md      # SOP-CIP-001: Step-by-step SMED & CIP audit SOP
├── scripts/
│   └── impact_effort_matrix.py                                   # Reproducible Matplotlib 4-quadrant chart tool
├── templates/
│   └── cip_time_study_log.csv                                    # SMED stopwatch & Auto/Manual/Wait log template
├── figures/
│   ├── oee_downtime_pareto.svg                                   # 192-hr Top 5 planned downtime chart
│   ├── filler_time_motion.svg                                    # 154-min Filler breakdown & domino chain
│   └── impact_effort_matrix.svg                                  # 4-quadrant prioritization chart (A–H)
└── LICENSE
```

### Quick Run (Python Visualization Tool)
```bash
pip install matplotlib
python scripts/impact_effort_matrix.py
```

---

## Confidentiality & Data Sanitization Notice

All proprietary company identifiers, internal plant layouts, personnel names, raw LineView telemetry spreadsheets, internal management slide templates, and factory-floor photographs have been omitted or anonymized. This repository publishes exclusively the self-authored SMED analytical methodology, Python decision-matrix script, stopwatch log template, and aggregated non-sensitive metrics for engineering portfolio documentation.
