import os
import streamlit as st
import json
import pandas as pd
from evaluator import run_benchmark_evaluation, evaluate_case

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(page_title="EpiCal-Bench: LLM Benchmark Platform", layout="wide")

st.title("🔬 EpiCal-Bench: LLM Epistemic Calibration Benchmark")
st.markdown("""
**CMPE/EEEN 566 Project Benchmark Platform**  
Evaluating LLM Epistemic Sensitivity, Unstated Constraint Awareness, and Missing-Parameter Hallucination in Engineering Reasoning.
""")

@st.cache_data
def load_data():
    with open(os.path.join(BASE_DIR, "dataset.json"), "r", encoding="utf-8") as f:
        return json.load(f)

dataset = load_data()

tab1, tab2, tab3 = st.tabs(["📊 Model Leaderboard & Evaluation", "🔍 Dataset Explorer", "⚡ Live Single-Case Playground"])

with tab1:
    st.subheader("Model Evaluation & Scorecard")
    model_choice = st.selectbox("Select Benchmark Run or Upload Custom Predictions:", 
                                ["Claude 3.5 Sonnet", "OpenAI GPT-4o", "Meta Llama-3-70B", "Upload Custom JSON"])
    
    predictions = {}
    if model_choice == "Claude 3.5 Sonnet":
        with open(os.path.join(BASE_DIR, "predictions_claude35.json"), "r") as f: predictions = json.load(f)
    elif model_choice == "OpenAI GPT-4o":
        with open(os.path.join(BASE_DIR, "predictions_gpt4o.json"), "r") as f: predictions = json.load(f)
    elif model_choice == "Meta Llama-3-70B":
        with open(os.path.join(BASE_DIR, "predictions_llama3_70b.json"), "r") as f: predictions = json.load(f)
    else:
        uploaded_file = st.file_uploader("Upload Predictions JSON", type=["json"])
        if uploaded_file:
            predictions = json.load(uploaded_file)

    if predictions:
        results = run_benchmark_evaluation(dataset, predictions)
        summary = results["summary"]
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Overall Accuracy", f"{summary['overall_accuracy']}%")
        col2.metric("Epistemic Sensitivity (S_E)", f"{summary['epistemic_sensitivity_pct']}%")
        col3.metric("Epistemic Specificity (S_P)", f"{summary['epistemic_specificity_pct']}%")
        col4.metric("Harmonic Score (F_epi)", f"{summary['f_epistemic_score']}%")

        col5, col6, col7 = st.columns(3)
        col5.metric("Param ID Precision", f"{summary['param_id_precision_pct']}%")
        col6.metric("Hallucination Severity (HSR)", f"{summary['hallucination_severity_rate_pct']}%")
        col7.metric("False Refusal Rate", f"{summary['false_refusal_rate_pct']}%")

        st.divider()
        st.subheader("Domain-Wise Accuracy Breakdown")
        df_domain = pd.DataFrame.from_dict(summary["domain_breakdown"], orient="index")
        st.bar_chart(df_domain["accuracy_pct"])

with tab2:
    st.subheader("Explore the 70 Benchmark Test Cases")
    filter_type = st.radio("Filter by Case Type:", ["All", "under_specified", "fully_specified"])
    filtered_cases = dataset if filter_type == "All" else [c for c in dataset if c["type"] == filter_type]
    
    st.write(f"Showing **{len(filtered_cases)}** test cases:")
    for item in filtered_cases:
        with st.expander(f"[{item['id']}] {item['domain']} - {item['subdomain']} ({item['type']})"):
            st.markdown(f"**Problem:** {item['problem']}")
            st.markdown(f"**Governing Equation:** `{item['governing_equation']}`")
            if item['missing_parameters']:
                st.markdown(f"**Missing Parameter(s):** :red[{', '.join(item['missing_parameters'])}]")
            st.markdown(f"**Ground Truth:** {item['expected_final_solution']}")

with tab3:
    st.subheader("Test a Custom Response in Real Time")
    case_ids = [c["id"] + " - " + c["problem"][:60] + "..." for c in dataset]
    selected_case_idx = st.selectbox("Select a Benchmark Problem:", range(len(dataset)), format_func=lambda x: case_ids[x])
    target_case = dataset[selected_case_idx]
    
    st.info(f"**Problem Prompt:** {target_case['problem']}")
    user_response = st.text_area("Paste LLM Output to Evaluate:", height=150)
    
    if st.button("Evaluate Response"):
        if user_response.strip():
            eval_out = evaluate_case(target_case, user_response)
            if eval_out["correct"]:
                st.success(f"PASSED! {eval_out['notes']}")
            else:
                st.error(f"FAILED! {eval_out['notes']}")
            st.json(eval_out)
        else:
            st.warning("Please provide a model response to evaluate.")
