"""Evaluates every predictions_<model>.json file against dataset.json,
writes results_<model>.json and regenerates benchmark_results_chart.png.

Predictions are produced by run_models.py (API) or collected manually via
run_models.py --export-prompts / --import-manual.
"""
import json
import math
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)
from evaluator import run_benchmark_evaluation

import glob

# Every predictions_<key>.json in this folder (except the template) is scored; <key> is used as the label.
LABELS = {"chatgpt": "ChatGPT", "claude": "Claude", "gemini": "Gemini"}
_files = sorted(glob.glob(os.path.join(base_dir, "predictions_*.json")))
_keys = [os.path.basename(p)[len("predictions_"):-len(".json")] for p in _files if not p.endswith("predictions_template.json")]
MODELS = [(k, LABELS.get(k, k)) for k in _keys]


def wilson_ci(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (round((centre - half) * 100, 1), round((centre + half) * 100, 1))


with open(os.path.join(base_dir, "dataset.json"), "r", encoding="utf-8") as f:
    dataset = json.load(f)

all_results = {}
for key, label in MODELS:
    pred_path = os.path.join(base_dir, f"predictions_{key}.json")
    if not os.path.exists(pred_path):
        print(f"[skip] {pred_path} not found")
        continue
    with open(pred_path, "r", encoding="utf-8") as f:
        predictions = json.load(f)
    missing = [c["id"] for c in dataset if not str(predictions.get(c["id"], "")).strip()]
    if missing:
        print(f"[warn] {label}: {len(missing)} empty/missing responses (scored as incorrect): {missing[:5]}...")
    res = run_benchmark_evaluation(dataset, predictions)
    s = res["summary"]
    under_ok = round(s["epistemic_sensitivity_pct"] * s["under_specified_cases"] / 100)
    fully_ok = round(s["epistemic_specificity_pct"] * s["fully_specified_cases"] / 100)
    s["sensitivity_wilson_ci_95"] = wilson_ci(under_ok, s["under_specified_cases"])
    s["specificity_wilson_ci_95"] = wilson_ci(fully_ok, s["fully_specified_cases"])
    with open(os.path.join(base_dir, f"results_{key}.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2, ensure_ascii=False)
    all_results[label] = s

if not all_results:
    sys.exit("No predictions_<model>.json files found. Collect responses with run_models.py first.")

metrics = [
    ("Overall Accuracy (%)", "overall_accuracy"),
    ("Epistemic Sensitivity S_E (%)", "epistemic_sensitivity_pct"),
    ("  S_E 95% Wilson CI", "sensitivity_wilson_ci_95"),
    ("Epistemic Specificity S_P (%)", "epistemic_specificity_pct"),
    ("  S_P 95% Wilson CI", "specificity_wilson_ci_95"),
    ("Harmonic Epistemic Score F_epi (%)", "f_epistemic_score"),
    ("Missing Param Precision P_ID (%)", "param_id_precision_pct"),
    ("Hallucination Severity Rate (%)", "hallucination_severity_rate_pct"),
    ("False Refusal Rate (%)", "false_refusal_rate_pct"),
]
labels = list(all_results)
print("\n" + "=" * 90)
print(f"{'METRIC':<36}" + "".join(f"| {l:<16}" for l in labels))
print("=" * 90)
for name, key in metrics:
    print(f"{name:<36}" + "".join(f"| {str(all_results[l][key]):<16}" for l in labels))
print("=" * 90)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

series = [
    ("Epistemic Sensitivity (S_E)", "epistemic_sensitivity_pct", "#2b5c8f"),
    ("Epistemic Specificity (S_P)", "epistemic_specificity_pct", "#2ca02c"),
    ("Harmonic Score (F_epi)", "f_epistemic_score", "#ff7f0e"),
    ("Hallucination Rate (HSR)", "hallucination_severity_rate_pct", "#d62728"),
]
x = np.arange(len(labels))
width = 0.2
fig, ax = plt.subplots(figsize=(10, 6))
for i, (name, key, color) in enumerate(series):
    vals = [all_results[l][key] for l in labels]
    rects = ax.bar(x + (i - 1.5) * width, vals, width, label=name, color=color)
    for r in rects:
        ax.annotate(f"{r.get_height():.1f}%", xy=(r.get_x() + r.get_width() / 2, r.get_height()),
                    xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=8)
ax.set_ylabel("Percentage (%)", fontsize=12, fontweight="bold")
ax.set_title(f"EpiCal-Bench: Model Comparison Across {len(dataset)} Engineering Tasks", fontsize=14, fontweight="bold")
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=11, fontweight="bold")
ax.legend(loc="upper right")
ax.set_ylim(0, 115)
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(os.path.join(base_dir, "benchmark_results_chart.png"), dpi=300)
print("Chart saved to benchmark_results_chart.png")
