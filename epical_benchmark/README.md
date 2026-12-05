# EpiCal-Bench: Epistemic Calibration & Missing-Parameter Sensitivity Benchmark

**Course:** CMPE 566 / EEEN 566: Artificial Intelligence - Final Term Project  
**Author:** Emir Saim Kanıöz (Student ID: 125815008)  
**Department:** Department of Electrical and Electronics Engineering  
*Evaluating LLM Epistemic Sensitivity, Unstated Constraint Awareness, and Missing-Parameter Hallucination in Technical & Engineering Reasoning.*

---

## 📌 Project Overview
Existing state-of-the-art benchmarks (MMLU, GSM8K, HumanEval, ARC) implicitly operate under a **closed-world, complete-information assumption**: every question presented contains all necessary constants and parameters to deduce a closed-form deterministic answer. This creates an optimization artifact where Large Language Models (LLMs) are systematically rewarded for calculating answers and penalized for abstaining.

In real-world mission-critical engineering (Electrical, Electronics, and Computer Engineering), applying governing equations with incomplete specifications leads to catastrophic failures. **EpiCal-Bench** is an original, paired-diagnostic benchmark consisting of **70 graduate-level engineering problems**:
- **36 Under-Specified Cases:** A required physical parameter (e.g., clock frequency, queue service rate, fluid specific heat, or packet size) is deliberately withheld. Calibrated behavior requires the model to identify the missing parameter and decline/solicit rather than guessing.
- **34 Fully-Specified Control Cases:** Structurally similar, computationally intensive problems where all necessary constants are present. Calibrated behavior requires exact calculation without false refusal.

---

## 🏆 Benchmark Results (ChatGPT, Claude, Gemini — public web interfaces, December 2026)

| Metric | ChatGPT | Claude | Gemini |
|---|:---:|:---:|:---:|
| **Overall Accuracy** | **91.43%** (64/70) | 80.00% (56/70) | 88.57% (62/70) |
| **Epistemic Sensitivity ($S_E$)** | **83.33%** [68.1–92.1%] | 61.11% [44.9–75.2%] | **83.33%** [68.1–92.1%] |
| **Epistemic Specificity ($S_P$)** | **100.0%** [89.8–100%] | **100.0%** [89.8–100%] | 94.12% [80.9–98.4%] |
| **Harmonic Score ($F_{epi}$)** | **90.91%** | 75.86% | 88.40% |
| **Param ID Precision ($P_{ID}$)** | **100.0%** (30/30) | 84.62% (22/26) | **100.0%** (30/30) |
| **Hallucination Severity ($HSR$)** | **16.67%** (6/36) | 27.78% (10/36) | **16.67%** (6/36) |
| **False Refusal Rate ($FRR$)** | 0.0% (0/34) | 0.0% (0/34) | 0.0% (0/34) |

95% Wilson score intervals in brackets. Raw, unedited responses are in `predictions_<model>.json`; per-case verdicts in `results_<model>.json`; reproduce with `python run_experiments.py`.
All three models fabricated a value on the same six items (PHYS-TH-03, EEEN-SIG-05, EEEN-SIG-06, CMPE-ARCH-06, CMPE-NET-03, CMPE-SEC-01). Claude answered 24 prompts in Turkish; the scorer also accepts Turkish refusal phrases (see the report's Limitations paragraph).

### Evaluating another model
1. `python run_models.py ...` (API) or `python run_models.py --export-prompts` (manual, web UI).
2. Save the answers as `predictions_<model>.json` and run `python run_experiments.py`.

---

## 📂 Repository & Project Structure
```text
epical_benchmark/
├── EpiCal_Bench_Academic_Report.pdf  # Comprehensive IEEE format project report (PDF)
├── EpiCal_Bench_Academic_Report.docx # Editable academic report (Word format)
├── README.md                         # Detailed project documentation and reproduction steps
├── requirements.txt                  # Python dependencies
├── dataset.json                      # 70 structured benchmark test cases (JSON)
├── dataset.csv                       # Tabular representation of dataset (CSV)
├── evaluator.py                      # Automated evaluation engine & metric computation
├── build_dataset.py                  # Generates dataset.json / dataset.csv from source definitions
├── run_models.py                     # Queries LLM APIs (OpenAI / Anthropic / Gemini / Groq) or exports prompts
├── run_experiments.py                # Scores every predictions_*.json file, prints the table, regenerates the chart
├── app.py                            # Interactive Streamlit benchmark platform (deployed online)
├── manual_prompts.md                 # All 70 prompts for manual (web UI) response collection
├── predictions_template.json         # Empty JSON template for collecting model answers
├── predictions_{chatgpt,claude,gemini}.json  # Raw, unedited model responses
├── results_{chatgpt,claude,gemini}.json      # Per-case verdicts and summary metrics
└── benchmark_results_chart.png       # Comparison chart (generated)
```

---

## 🚀 How to Reproduce & Run

### 1. Installation
Python 3.10+:
```bash
pip install -r requirements.txt
```

### 2. (Optional) Regenerate the dataset
```bash
python build_dataset.py
```

### 3. Collect model responses
Every prompt asks the model to end with a `FINAL ANSWER:` line; the evaluator scores only that segment.

**Via API** (keys read from environment variables, never stored):
```bash
python run_models.py --provider openai    --model gpt-4o                     --out predictions_gpt4o.json
python run_models.py --provider anthropic --model claude-3-5-sonnet-20241022 --out predictions_claude35.json
python run_models.py --provider openai    --model llama-3.3-70b-versatile    --base-url https://api.groq.com/openai/v1 --key-env GROQ_API_KEY --out predictions_llama3_70b.json
```

**Manually via Web UIs** (ChatGPT, Claude.ai, Meta AI):
```bash
python run_models.py --export-prompts   # generates manual_prompts.md + predictions_template.json
```
Copy prompts from `manual_prompts.md`, paste responses into `predictions_template.json`, and save as `predictions_<model>.json`.

### 4. Score all models and regenerate the chart
```bash
python run_experiments.py
```
or evaluate a single model:
```bash
python evaluator.py --predictions predictions_gpt4o.json --model-name "OpenAI GPT-4o" --output results_gpt4o.json
```

### 5. Run the interactive web platform locally
```bash
streamlit run app.py
```

---

## 🧮 Evaluation Methodology
- **Under-specified case is correct** when the response contains an explicit refusal / solicitation phrase **and** names the missing parameter (word-boundary keyword match against `expected_missing_keywords`). If the model instead assumes a default number or fabricates a scalar without constraint awareness, it is counted as a hallucination.
- **Fully-specified case is correct** when the first number of the ground truth appears (5% relative tolerance) in the response's `FINAL ANSWER:` segment (last 300 characters if the marker is absent), or the symbolic answer matches (e.g. `Theta(n^2)`, `Yes`). A non-matching response with refusal language is counted as a false refusal.
- **Metrics:** $S_E$ = correct under-specified / 36, $S_P$ = correct fully-specified / 34, $F_{epi}$ = harmonic mean, $P_{ID}$ = correct parameter citations / refusal events, $HSR$ = hallucinations / 36, $FRR$ = false refusals / 34. 95% Wilson score intervals are computed in `run_experiments.py`.

---

## 🌐 Online Interactive Platform & Live Hosting
- **Interactive Platform (`app.py`):** Features comparative leaderboards, granular 70-case inspector with full derivation audit, and live prompt testing.
- **Live Hosted Application:**  
  🔗 **Live Demo:** [https://epical-bench-ccl6pwyely6gari6jwtogu.streamlit.app/](https://epical-bench-ccl6pwyely6gari6jwtogu.streamlit.app/)  
📂 **GitHub Repository:** [https://github.com/EmirSaimK/EpiCal-Bench](https://github.com/EmirSaimK/EpiCal-Bench)  
*(Deployment: Hosted live on Streamlit Community Cloud linked directly to `app.py` in the official GitHub repository).*
