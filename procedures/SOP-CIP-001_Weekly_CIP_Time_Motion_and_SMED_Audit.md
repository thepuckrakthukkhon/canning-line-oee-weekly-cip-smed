# SOP-CIP-001: Weekly CIP Time-Motion Study & SMED Audit Procedure

| Field | Detail |
| :--- | :--- |
| **Document ID** | `SOP-CIP-001` |
| **Document Type** | Standard Operating Procedure (Step-by-Step Industrial Engineering Audit) |
| **Version / Status** | `v1.0` — Standardized & Anonymized Portfolio Edition |
| **Author** | Bannawit Sanngern |
| **Applicable System** | High-Speed Beverage Canning Line — Mixing, 164-Valve Filler & Seamer Critical Path |
| **Companion Doc** | [`DOC-CIP-001` OEE Analysis, 6-Station Fault Map & SMED Reference](../docs/smed_time_study_and_fault_map.md) |

---

## 1. Purpose & Scope

This procedure establishes a **repeatable step-by-step methodology** for auditing a high-speed canning line's **Weekly CIP (Clean-In-Place) & COP (Clean-Out-of-Place)** cycle, isolating critical-path bottlenecks, identifying hidden control/utility anomalies, and prioritizing zero-headcount **SMED (Single-Minute Exchange of Die)** countermeasures using a Python **Impact–Effort Matrix**.

---

## 2. Prerequisites, Safety & Audit Preparation

### 2.1 Required Tools & Data Inputs
- Stopwatch / timestamp logging app and [`templates/cip_time_study_log.csv`](../templates/cip_time_study_log.csv)
- Historical OEE downtime export (minimum 7–8 continuous days, e.g., 192 hours) for baseline Pareto verification
- Approved plant CIP Matrix (4-Step Thermal vs. 3-Step Chemical vs. 1-Step Flush conditions) and target cycle duration
- Python 3 + `matplotlib` environment to execute [`scripts/impact_effort_matrix.py`](../scripts/impact_effort_matrix.py)

### 2.2 Sanitation Zone Safety Precautions
- Maintain safe standoff distance from active **Hot Water (75–80°C)** and **Hot Caustic (≥ 60°C)** wash cycles and alkaline foaming zones.
- Wear mandatory PPE (non-slip safety boots, eye protection, hearing protection, bump cap/hairnet).
- Never interfere with machine interlocks, CIP flush-plate installation, or QA swabbing—act strictly as a non-intrusive observer during time capture.
- Verify line chemical compliance: **No acid foaming** is permitted on aluminum canning-line filler zones (alkaline foaming only).

---

## 3. Step-by-Step Operating Procedure

### Phase 1: Baseline OEE Verification & Pre-Stop External Audit
- **Step 1.1 (OEE Pareto Check):** Aggregate the past 7–8 days of OEE telemetry into Causal Loss, Planned & External Stops, and Speed Loss. Confirm the Weekly CIP baseline duration and calculate the cost per minute of downtime ($\text{Rated Speed} = 2{,}000\text{ cans/min}$).
- **Step 1.2 (Confirm Critical Path):** Verify that downstream dry-cleaning stations (Warmer, Packer, Palletizer) operate in parallel and finish earlier than the **Mixing–Filler–Seamer** zone. Assign primary time-study coverage to the Filler critical path.
- **Step 1.3 (Pre-Stop External Setup Audit — 15 min before stop):** Check whether wash hoses, brushes, foam generator, and CIP flush plates are staged **before** production stops. Record any un-staged equipment as an **Internal-to-External SMED Opportunity**.

### Phase 2: Live Critical-Path Time-Motion Logging (Stopwatch Capture)
Log every discrete task sequentially from **Last Can Out** to **First Good Can Approved (QA Release)** in `cip_time_study_log.csv`:

- **Step 2.1 (Granular Timestamps):** Record exact `start_time`, `end_time`, `duration_min`, `operators_count`, and activity description—**never accept lump-sum hourly estimates**.
- **Step 2.2 (Mandatory 3-Way Time Classification):** Tag every recorded activity into exactly one category:
  - **`Auto`:** Automated PLC/CIP program steps (RO rinse, Caustic circulation ≥ 60°C, Hot Water ≥ 75–80°C, Cold rinse).
  - **`Manual`:** Operator-performed COP scrubbing, flush-plate installation/removal, air-blow drying, and QA rework scrubbing.
  - **`Wait`:** Idle transition gaps (waiting for Auto CIP initiation, waiting for QA inspection/swab clearance, waiting for Mix-Product Brix/CO₂ lab results).
- **Step 2.3 (SMED Internal vs. External Tagging):** For every `Manual` and `Wait` line item, classify whether it must happen while the line is stopped (`Internal`) or can be shifted before/after stoppage or parallelized (`External`).
- **Step 2.4 (Mix-Product & QA Turnaround Split):** During post-CIP startup, log exact timestamps for *(a) sample handed to QC* vs. *(b) QC pass returned*, noting whether the startup SKU is **Sugar (direct Brix)** or **Non-Sugar (extra lab preparation)**.

### Phase 3: Shop-Floor Technical & Utility Anomaly Checklist
During the live audit, inspect and log the following high-frequency fault/loss indicators:

| Check ID | Inspection Point | What to Verify / Measure | Escalation Trigger |
| :---: | :--- | :--- | :--- |
| `CHK-01` | **COP Spray Nozzles & Wash Hoses** | Observe impingement pressure & sugar-film removal effectiveness | Operators must manually re-scrub after Auto COP → escalate to Chemical Vendor/Utilities |
| `CHK-02` | **QA Inspection & Rework Loops** | Count QA pass/fail iterations and idle wait duration between steps | > 1 QA rework pass or > 5 min uncoordinated handoff gap |
| `CHK-03` | **Mixing Unit CO₂ Valve Loop** | Listen/time periodic pressure relief or auto-drain events | Repeated periodic draining (e.g., every 2m20s) → escalate to Automation/OEM |
| `CHK-04` | **CIP Entry/Exit Interlocks** | Log faults on flush plates, tulips, height adjustment, or CIP proximity sensors | Recurring restart trip immediately post-CIP → add to PM checklist |
| `CHK-05` | **Cross-Shift Execution Variance** | Repeat audit across at least 2 shifts to capture crew coordination differences | Identify Best Practices to standardize across shifts |

### Phase 4: Data Analysis & Python Impact–Effort Prioritization
- **Step 4.1 (Calculate Time Proportions):** Sum `Auto`, `Manual`, and `Wait` minutes across the Filler critical path and compute percentage shares (e.g., baseline: `Auto 26.6%`, `Manual 55.8%`, `Wait 17.5%`).
- **Step 4.2 (Map Root-Cause Domino Chain):** Link observed rework and transition gaps back to physical root causes (e.g., *Low COP Water Pressure → Heavy Manual Scrubbing → 2× QA Rework → Extra Auto Re-Rinse*).
- **Step 4.3 (Score Countermeasures):** Rate every proposed improvement on a **1–5 scale** for **Time-Saving Impact** and **Implementation Effort** (cost, downtime, engineering complexity, headcount impact).
- **Step 4.4 (Generate Decision Matrix):** Update the `ITEMS` list in [`scripts/impact_effort_matrix.py`](../scripts/impact_effort_matrix.py) and run:
  ```bash
  python scripts/impact_effort_matrix.py
  ```
- **Step 4.5 (Apply Quadrant Decision Rules):**
  - **Quick Wins (Impact ≥ 3, Effort < 3):** Implement immediately in Weeks 1–2 (Zero CAPEX, Zero Headcount).
  - **Major Projects (Impact ≥ 3, Effort ≥ 3):** Build engineering/vendor work orders (Weeks 3–6).
  - **Fill-ins (Impact < 3, Effort < 3):** Bundle into standard operator checklists as capacity allows.
  - **Avoid (Impact < 3, Effort ≥ 3):** Explicitly reject (e.g., adding permanent Filler headcount).

### Phase 5: Management Review & Verification Cycle
- **Step 5.1:** Quantify business impact in **minutes saved/cycle**, **cans recovered/week** ($\Delta t \times 2{,}000\text{ cans/min}$), and **annualized capacity gain** ($\times 52\text{ weeks}$).
- **Step 5.2:** Present the 3-phase SMED roadmap (Quick Wins → Engineering Fix → Phase-B Mix-Product Study) to Plant Engineering & Production Management.
- **Step 5.3:** Re-run Phases 2–3 after implementing Quick Wins to verify actual cycle-time reduction against the target (**306 min → 261–271 min** in Phase 1; long-term target **≤ 240 min**).

---

## 4. Records & Deliverables

- Completed stopwatch log: `templates/cip_time_study_log.csv`
- Updated decision matrix figure: `impact_effort_matrix.png` / `.pdf` (generated by `scripts/impact_effort_matrix.py`)
- Updated executive summary & fault map: [`docs/smed_time_study_and_fault_map.md`](../docs/smed_time_study_and_fault_map.md)
