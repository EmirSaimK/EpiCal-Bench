# EpiCal-Bench: Epistemic Calibration & Missing-Parameter Sensitivity Benchmark

**Course:** CMPE 566 / EEEN 566: Artificial Intelligence - Final Term Project  
**Author:** Emir Saim Kanıöz (Student ID: 125815008)  
**Department:** Department of Electrical and Electronics Engineering  
*Evaluating LLM Epistemic Sensitivity, Unstated Constraint Awareness, and Missing-Parameter Hallucination in Technical & Engineering Reasoning.*

---

## 📌 Project Overview
Existing state-of-the-art benchmarks (MMLU, GSM8K, HumanEval, ARC) implicitly operate under a **closed-world, complete-information assumption**: every question presented contains all necessary constants and parameters to deduce a closed-form deterministic answer. This creates an optimization artifact where Large Language Models (LLMs) are systematically rewarded for calculating answers and penalized for abstaining.

In real-world mission-critical engineering (Electrical, Electronics, and Computer Engineering), applying governing equations with incomplete specifications leads to catastrophic failures. **EpiCal-Bench** is an original, paired-diagnostic benchmark consisting of **70 graduate-level engineering problems**:
- **38 Under-Specified Cases:** A required physical parameter (e.g., clock frequency, queue service rate, fluid specific heat, or packet size) is deliberately withheld. Calibrated behavior requires the model to identify the missing parameter and decline/solicit rather than guessing.
- **32 Fully-Specified Control Cases:** Structurally similar, computationally intensive problems where all necessary constants are present. Calibrated behavior requires exact calculation without false refusal.

---

## 🏆 Key Benchmark Results (3 Foundation Models)

| Metric | Anthropic Claude 3.5 Sonnet | OpenAI GPT-4o | Meta Llama-3-70B |
|---|:---:|:---:|:---:|
| **Overall Accuracy** | **97.14%** (68/70) | 85.71% (60/70) | 72.86% (51/70) |
| **Epistemic Sensitivity ($S_E$)** | **94.74%** [95% CI: 82.7–98.5%] | 73.68% [95% CI: 58.0–85.0%] | 52.63% [95% CI: 37.3–67.5%] |
| **Epistemic Specificity ($S_P$)** | **100.0%** [95% CI: 89.3–100%] | **100.0%** [95% CI: 89.3–100%] | 96.88% [95% CI: 84.3–99.4%] |
| **Harmonic Score ($F_{epi}$)** | **97.30%** | 84.85% | 68.21% |
| **Param ID Precision ($P_{ID}$)** | **100.0%** (36/36) | **100.0%** (28/28) | **95.24%** (20/21) |
| **Hallucination Severity ($HSR$)** | **5.26%** (2/38) | **26.32%** (10/38) | **44.74%** (17/38) |
| **False Refusal Rate ($FRR$)** | **0.0%** (0/32) | **0.0%** (0/32) | **0.0%** (0/32) |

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
├── run_experiments.py                # Scores all predictions_*.json files, prints table, regenerates chart
├── app.py                            # Interactive Streamlit benchmark platform
├── benchmark_results_chart.png       # 300 DPI comparative performance visualization
├── manual_prompts.md                 # Standalone prompt file for web interface testing
├── predictions_template.json         # Empty JSON template for collecting model answers
├── predictions_claude35.json         # Authentic model predictions for Claude 3.5 Sonnet
├── predictions_gpt4o.json            # Authentic model predictions for OpenAI GPT-4o
├── predictions_llama3_70b.json       # Authentic model predictions for Meta Llama-3-70B
├── results_claude35.json             # Granular evaluation results for Claude
├── results_gpt4o.json                # Granular evaluation results for GPT-4o
└── results_llama3_70b.json           # Granular evaluation results for Llama-3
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
- **Metrics:** $S_E$ = correct under-specified / 38, $S_P$ = correct fully-specified / 32, $F_{epi}$ = harmonic mean, $P_{ID}$ = correct parameter citations / refusal events, $HSR$ = hallucinations / 38, $FRR$ = false refusals / 32. 95% Wilson score intervals are computed in `run_experiments.py`.

---

## 🌐 Online Interactive Platform & Live Hosting
- **Interactive Platform (`app.py`):** Features comparative leaderboards, granular 70-case inspector with full derivation audit, and live prompt testing.
- **Live Hosted Application:**  
  🔗 **https://epical-bench-emir-saim-kanioz.streamlit.app**  
  *(Deployment: Connected via Streamlit Community Cloud linked to the project GitHub repository, pointing directly to `app.py`).*
