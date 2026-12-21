# DOC-CIP-001: OEE Analysis, 6-Station Fault Map & Weekly CIP SMED Reference

| Field | Detail |
| :--- | :--- |
| **Document ID** | `DOC-CIP-001` |
| **Document Type** | Technical Documentation & Analytical Reference |
| **Version / Status** | `v1.0` — Anonymized Portfolio Edition |
| **Author** | Bannawit Sanngern |
| **Companion SOP** | [`SOP-CIP-001` Step-by-Step SMED Audit Procedure](../procedures/SOP-CIP-001_Weekly_CIP_Time_Motion_and_SMED_Audit.md) |

**System Under Study:** High-Speed Beverage Canning Line (2,000 cans/min rated speed, ~12°C cold-fill, 164 filling valves)  
**Study Window:** 192 continuous hours of automated OEE telemetry (8 days) + Live 306-minute Weekly CIP Time-Motion Study

---

## 1. OEE Telemetry Summary (192-Hour Baseline)

Across 8 continuous operating days (~9.48 million cans produced), total recorded line loss was **79 hr 13 min**:

| Loss Category | Duration | Share of Total Loss | Primary Drivers |
| :--- | :---: | :---: | :--- |
| **Causal Loss (Unplanned Breakdowns)** | 37 hr 07 min | **46.8%** | Filler (14+ hrs causal loss), Seamer/Conveyor stops, post-CIP restart interlocks |
| **Planned & External Stops** | 32 hr 08 min | **40.6%** | Flavor Changeovers, **Weekly CIP (274.9 min)**, CIL cleaning, SKU Changeovers |
| **Speed Loss** | ~8 hr 18 min | **10.5%** | Micro-stops, foaming speed reductions on zero-sugar runs |

### Top 5 Planned & External Downtime Codes
1. **Flavor Change (Type A):** 444.9 min (4.24% of total time)
2. **Flavor Change (Type B):** 280.4 min (2.67%)
3. **Weekly CIP (Sanitation):** **274.9 min (2.62%)** — recurring weekly critical-path stop
4. **CIL (Lid Dust Wipe & Autonomous Care):** 163.0 min (1.56%)
5. **Format Changeover:** 150.7 min (1.44%)

---

## 2. Standard CIP Process Architecture & Line Constraints

### 2.1 Multi-Step CIP Selection Logic
Sanitation step depth is governed by allergen/flavor intensity, microbiological sensitivity, and cumulative continuous run hours:

| CIP Tier | Trigger Conditions | Core Process Sequence |
| :--- | :--- | :--- |
| **4-Step / 5-Step (Thermal)** | • Scheduled **Weekly CIP**<br>• Prior to **Microbiologically Sensitive SKUs**<br>• After **72 hours** continuous operation | RO Rinse (5 min) → Hot Caustic Circulation ≥60°C (15 min) → Hot Water Sanitation 75–80°C (15 min) → Cold Rinse (10 min) → Residual Check |
| **3-Step (Chemical)** | • Standard flavor/aroma changeovers | Syrup loop: Water → Chlorinated Deodorizer → Water<br>Mixing loop: Water → Caustic → Water |
| **1-Step (Water Flush)** | • Mild-to-mild or same-family transitions (< 72 hrs) | Water flush only |

### 2.2 Line-Specific Sanitation Constraints
- **No Acid Foaming Allowed:** Due to material compatibility on the canning line, only **alkaline foaming** is permitted during Weekly COP (no monthly acid-foam cycle).
- **Non-Sugar Mix-Product Bottleneck:** During post-CIP product startup, sugar formulations are verified rapidly via inline/lab Brix, whereas **zero-sugar formulations require additional lab sample preparation (degassing/centrifuging)**, increasing QA turnaround time.
- **Alternative Sanitizer Trade-off:** Cold chemical sanitizer substitution can replace the hot-water step after 72 hours (saving line time) but is prohibited before sensitive SKUs and increases QC multi-parameter titration overhead.

---

## 3. Critical-Path Time-Motion Breakdown (306 min Live Study)

The observed Weekly CIP stopped the line for **306 minutes (5 hr 06 min)** vs. the plant's historical best benchmark of **270 minutes**:
- **Phase A — Filler Zone Critical Path (154 min):**
  - **Automated CIP Program:** ~41–43 min (**26.6%**)
  - **Manual COP Scrubbing & Rework:** 86 min (**55.8%**)
  - **Transition Gaps & QA Waiting:** 27 min (**17.5%**) — including an avoidable 10-min gap before Auto start and 2× QA re-inspection loops.
- **Phase B — Post-Filler Transition, Flush-Plate Removal, Mix Product & Restart (152 min):**
  - Scheduled for Phase 2 detailed stopwatch logging and cross-shift Best Practice comparison.

### Hidden Post-CIP Breakdown Risk (LineView Correlation)
Cross-referencing LineView fault logs around CIP entry/exit revealed recurring mechanical and sensor faults immediately following sanitation:
- **Flush-Plate / Tulip & Height-Adjustment Interlocks:** Misalignment or moisture ingress during CIP tear-down/reassembly triggers restart delays.
- **CIP Proximity Sensors:** Intermittent confirmation signals stalling automated sequence transitions.
- **CO₂ Loop Auto-Drain (2 min 20 sec cycle):** Discovered via stopwatch during cleaning; indicates residual pressure-control/solenoid instability following an earlier valve failure and highlights the absence of preventive maintenance (PM) on the CO₂ loop.

---

## 4. Phased Implementation Roadmap (Zero-Headcount SMED)

| Phase | Horizon | Scope & Deliverables | Target Outcome |
| :---: | :--- | :--- | :--- |
| **Phase 1: SMED Quick Wins** | Weeks 1–2 | Pre-stage cleaning tools before line stop; synchronize QA arrival schedule; flex-assign downstream staff for peak air-blow drying | **-15 to -23 min/cycle** (Zero CAPEX) |
| **Phase 2: Engineering & Utility Fix** | Weeks 3–6 | Audit COP pump/nozzle pressure with chemical vendor; deploy foam machine at `t = 0`; escalate CO₂ auto-drain loop to Automation/OEM | **-20 to -25 min/cycle** + CO₂ yield recovery |
| **Phase 3: Phase-B Time Study & Standardization** | Weeks 6–8 | Complete granular time study on remaining 152-min Mix Product/QC phase; capture cross-shift Best Practices into a unified SOP | Drive total Weekly CIP toward **≤ 240 min (4.0 hrs)** |
