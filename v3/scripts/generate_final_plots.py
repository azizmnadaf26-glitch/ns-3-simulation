#!/usr/bin/env python3

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parents[1]

PLOTS = BASE / "plots"

PLOTS.mkdir(exist_ok=True)

with (
    BASE / "evidence/robustness-validation/"
    "robustness_aggregate_summary.csv"
).open() as f:

    robustness = list(csv.DictReader(f))

with (
    BASE / "evidence/final-validation/"
    "final_aggregate_summary.csv"
).open() as f:

    final = list(csv.DictReader(f))

scenarios = [
    "standard",
    "low-load",
    "heavy-load",
    "reduced-capacity",
]

labels = [
    "Standard\n5 / 8 Mbps",
    "Low load\n2 / 8 Mbps",
    "Heavy load\n8 / 8 Mbps",
    "Reduced capacity\n5 / 5 Mbps",
]

colors = {
    "v2": "#64748b",
    "v3-periodic": "#2563eb",
    "v3-adaptive": "#16a34a",
}

names = {
    "v2": "ENFS V2",
    "v3-periodic": "V3 periodic feedback",
    "v3-adaptive": "ENFS V3 final",
}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
})

def get_value(rows, scenario, mode, metric):

    row = next(
        r for r in rows
        if r["scenario"] == scenario
        and r["mode"] == mode
        and r["metric"] == metric
    )

    return float(row["mean"]), float(row["sample_sd"])


def plot_metric(
    rows,
    metric,
    ylabel,
    title,
    filename,
    modes=("v2", "v3-adaptive")
):

    fig, ax = plt.subplots(figsize=(10, 5.8))

    x = np.arange(len(scenarios))
    width = 0.72 / len(modes)

    for i, mode in enumerate(modes):

        values = [
            get_value(rows, scenario, mode, metric)
            for scenario in scenarios
        ]

        means = [v[0] for v in values]
        errors = [v[1] for v in values]

        offset = (
            i - (len(modes)-1)/2
        ) * width

        ax.bar(
            x+offset,
            means,
            width,
            yerr=errors,
            capsize=4,
            color=colors[mode],
            label=names[mode],
            alpha=0.95,
        )

    ax.set_xticks(x)
    ax.set_xticklabels(labels)

    ax.set_ylabel(ylabel)
    ax.set_xlabel("Scenario: senders / bottleneck capacity")

    ax.set_title(title, pad=16)

    ax.set_ylim(bottom=0)

    ax.grid(axis="y", alpha=0.23)
    ax.set_axisbelow(True)

    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0),
              ncol=len(modes), frameon=False)

    fig.text(
        0.5, 0.015,
        "Five matched seeds per scenario. Error bars: sample SD.",
        ha="center",
        fontsize=9,
        color="#475569",
    )

    fig.tight_layout(rect=(0, 0.04, 1, 0.99))

    fig.savefig(PLOTS / f"{filename}.png", dpi=300)
    fig.savefig(PLOTS / f"{filename}.pdf")

    plt.close(fig)

    print(f"Generated: {filename}")


plot_metric(
    final,
    "application_goodput_mbps",
    "Application goodput (Mbps)",
    "Application Goodput",
    "01_application_goodput"
)

plot_metric(
    robustness,
    "throughput_mbps",
    "Throughput (Mbps)",
    "IP-layer Throughput Estimate",
    "02_ip_throughput"
)

plot_metric(
    robustness,
    "mean_delay_ms",
    "Mean packet delay (ms)",
    "End-to-End Mean Packet Delay",
    "03_packet_delay"
)

plot_metric(
    robustness,
    "flowmonitor_lost",
    "FlowMonitor lost packets",
    "Recorded Packet Loss",
    "04_packet_loss"
)

plot_metric(
    robustness,
    "mean_queue_bytes",
    "Mean combined queue (bytes)",
    "Average Combined Queue Occupancy",
    "05_queue_occupancy"
)

plot_metric(
    robustness,
    "peak_queue_bytes",
    "Peak combined queue (bytes)",
    "Sampled Peak Combined Queue Occupancy",
    "06_peak_queue"
)

plot_metric(
    robustness,
    "utilization_pct",
    "Bottleneck utilization (%)",
    "Overall Bottleneck Utilization",
    "07_link_utilization"
)

plot_metric(
    robustness,
    "jain_fairness",
    "Jain fairness index",
    "Delivered-IP-Byte Fairness",
    "08_fairness"
)

plot_metric(
    robustness,
    "feedback_sent",
    "Feedback messages",
    "Explicit Feedback Overhead",
    "09_feedback_overhead",
    modes=("v2", "v3-periodic", "v3-adaptive")
)

plot_metric(
    robustness,
    "later_drops",
    "FqCoDel drops",
    "Later-Period Queue Discipline Drops",
    "10_later_period_drops"
)

reductions = []

for scenario in scenarios:

    periodic, _ = get_value(
        robustness, scenario,
        "v3-periodic", "feedback_sent"
    )

    adaptive, _ = get_value(
        robustness, scenario,
        "v3-adaptive", "feedback_sent"
    )

    reductions.append(
        100*(periodic-adaptive)/periodic
        if periodic > 0 else 0
    )

fig, ax = plt.subplots(figsize=(10, 5.8))

bars = ax.bar(
    labels, reductions,
    color="#16a34a",
    width=0.55
)

ax.bar_label(
    bars,
    labels=[f"{v:.2f}%" for v in reductions],
    padding=5
)

ax.set_ylim(0, 100)

ax.set_ylabel("Feedback reduction (%)")

ax.set_title(
    "Adaptive Feedback Reduction Relative to Periodic V3",
    pad=15
)

ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

fig.tight_layout()

fig.savefig(
    PLOTS / "11_feedback_reduction.png",
    dpi=300
)

fig.savefig(
    PLOTS / "11_feedback_reduction.pdf"
)

plt.close(fig)

print("Generated: 11_feedback_reduction")

print("\nAll 11 research figures generated in PNG and PDF.")

