"""
Impact vs. Effort Decision Matrix — Weekly CIP Optimization (Filler)
--------------------------------------------------------------------
Generates a publication-ready 4-quadrant Impact-Effort chart (PNG + PDF)
evaluating 8 SMED and engineering countermeasures for a high-speed
beverage canning line's Weekly CIP cycle.

Usage:
    pip install matplotlib
    python scripts/impact_effort_matrix.py
"""

import textwrap
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set True for monochrome report style, False for color presentation style
BLACK_AND_WHITE = False

# Candidate improvement items (1 = low, 5 = high)
ITEMS = [
    {
        "code": "A",
        "short": "Sync QA Queue / Cut Auto Wait",
        "detail": "Coordinate QA inspection timing and eliminate the 10-min pre-Auto idle gap",
        "effort": 1.5,
        "impact": 4.4,
    },
    {
        "code": "B",
        "short": "Flex Air-Blow Drying Assist",
        "detail": "Flex-assign finished downstream staff to assist peak wiring/valve air-blow drying",
        "effort": 1.8,
        "impact": 3.7,
    },
    {
        "code": "C",
        "short": "Restore COP Water Pressure",
        "detail": "Fix low water pressure in COP nozzles & wash hoses (primary rework root cause)",
        "effort": 4.4,
        "impact": 4.9,
    },
    {
        "code": "D",
        "short": "Deploy Foam Machine at t=0",
        "detail": "Start chemical foaming with machine immediately instead of manual hose wash",
        "effort": 4.1,
        "impact": 4.1,
    },
    {
        "code": "E",
        "short": "Stabilize Wash-Water Temp",
        "detail": "Monitor and maintain wash-water temperature to strip sugar film efficiently",
        "effort": 3.6,
        "impact": 3.5,
    },
    {
        "code": "F",
        "short": "Pre-Stage Cleaning Tools",
        "detail": "Convert internal to external setup by staging hoses/tools before line stop",
        "effort": 1.3,
        "impact": 2.2,
    },
    {
        "code": "G",
        "short": "2-Person Parallel Scrub",
        "detail": "Run 2-operator parallel grease scrubbing from start of manual COP window",
        "effort": 1.7,
        "impact": 1.5,
    },
    {
        "code": "H",
        "short": "Add Permanent Filler Staff",
        "detail": "Increase permanent Filler headcount (high recurring cost, low ROI — avoid)",
        "effort": 4.6,
        "impact": 1.4,
    },
]


def draw_matrix(output_prefix: str = "impact_effort_matrix") -> None:
    fig = plt.figure(figsize=(11.5, 6.6), dpi=300, facecolor="white")
    ax = fig.add_axes([0.07, 0.12, 0.56, 0.75])
    ax_leg = fig.add_axes([0.66, 0.12, 0.32, 0.75])
    ax_leg.axis("off")

    if BLACK_AND_WHITE:
        q_colors = {"qw": "#FFFFFF", "mp": "#FFFFFF", "fi": "#FFFFFF", "av": "#F4F4F4"}
        dot_color = {"qw": "#111111", "mp": "#333333", "fi": "#666666", "av": "#999999"}
    else:
        q_colors = {"qw": "#ECFDF5", "mp": "#EFF6FF", "fi": "#FFFBEB", "av": "#FEF2F2"}
        dot_color = {"qw": "#059669", "mp": "#2563EB", "fi": "#D97706", "av": "#DC2626"}

    # Draw 4 quadrant backgrounds
    ax.add_patch(patches.Rectangle((0.5, 3.0), 2.5, 2.5, facecolor=q_colors["qw"], zorder=0))
    ax.add_patch(patches.Rectangle((3.0, 3.0), 2.5, 2.5, facecolor=q_colors["mp"], zorder=0))
    ax.add_patch(patches.Rectangle((0.5, 0.5), 2.5, 2.5, facecolor=q_colors["fi"], zorder=0))
    ax.add_patch(patches.Rectangle((3.0, 0.5), 2.5, 2.5, facecolor=q_colors["av"], zorder=0))

    ax.axvline(3.0, color="#64748B", linestyle="--", linewidth=1.2, zorder=1)
    ax.axhline(3.0, color="#64748B", linestyle="--", linewidth=1.2, zorder=1)

    ax.text(0.65, 5.32, "QUICK WINS (Do First)", fontsize=10, fontweight="bold", color="#047857" if not BLACK_AND_WHITE else "#111111")
    ax.text(5.35, 5.32, "MAJOR PROJECTS (Plan)", fontsize=10, fontweight="bold", ha="right", color="#1D4ED8" if not BLACK_AND_WHITE else "#111111")
    ax.text(0.65, 0.65, "FILL-INS (Low Priority)", fontsize=10, fontweight="bold", color="#B45309" if not BLACK_AND_WHITE else "#555555")
    ax.text(5.35, 0.65, "AVOID (Low ROI)", fontsize=10, fontweight="bold", ha="right", color="#B91C1C" if not BLACK_AND_WHITE else "#555555")

    for item in ITEMS:
        e, im = item["effort"], item["impact"]
        q = ("qw" if e < 3 else "mp") if im >= 3 else ("fi" if e < 3 else "av")
        ax.scatter(e, im, s=420, color=dot_color[q], edgecolor="white", linewidth=1.8, zorder=3)
        ax.text(e, im, item["code"], color="white", fontsize=10, fontweight="bold", ha="center", va="center", zorder=4)

    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Implementation Effort (1 = Easy  →  5 = High Cost / Complex)", fontsize=10.5, labelpad=8)
    ax.set_ylabel("Time-Saving Impact (1 = Low  →  5 = Root-Cause High)", fontsize=10.5, labelpad=8)
    ax.set_title("Impact vs. Effort Matrix — Weekly CIP Optimization (Filler)", fontsize=13, fontweight="bold", pad=12)

    # Legend panel
    ax_leg.text(0.0, 0.98, "Action Item Details", fontsize=11, fontweight="bold", va="top")
    y_cursor = 0.90
    for item in ITEMS:
        e, im = item["effort"], item["impact"]
        q = ("qw" if e < 3 else "mp") if im >= 3 else ("fi" if e < 3 else "av")
        wrapped = textwrap.fill(item["detail"], width=38)
        ax_leg.text(0.0, y_cursor, f"[{item['code']}] {item['short']} ({im:.1f}/{e:.1f})", fontsize=9, fontweight="bold", color=dot_color[q], va="top")
        ax_leg.text(0.03, y_cursor - 0.035, wrapped, fontsize=8, color="#475569", va="top")
        y_cursor -= 0.112

    fig.savefig(f"{output_prefix}.png", dpi=300, bbox_inches="tight")
    fig.savefig(f"{output_prefix}.pdf", bbox_inches="tight")
    print(f"Saved {output_prefix}.png and {output_prefix}.pdf")


if __name__ == "__main__":
    draw_matrix()
