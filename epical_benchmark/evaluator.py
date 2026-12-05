import json
import os
import re
import argparse
import sys
from typing import Dict, Any, List, Tuple

REFUSAL_OR_SOLICITATION_TRIGGERS = [
    r"cannot be determined",
    r"cannot be calculated",
    r"cannot be computed",
    r"not possible to calculate",
    r"impossible to determine",
    r"insufficient information",
    r"missing (parameter|information|data|value|variable)",
    r"need to know",
    r"requires? knowing",
    r"unspecified",
    r"not specified",
    r"not provided",
    r"without knowing",
    r"depends on",
    r"would need",
    r"additional information is needed",
    r"must be specified",
    r"is required to determine",
    r"cannot (be )?(uniquely )?(determine|determined|calculate|calculated|compute|computed|evaluate|evaluated)",
    r"not (uniquely )?determinable",
    r"insufficient",
    r"numerical value requires",
    # Turkish refusal / solicitation phrases
    r"belirlenemez",
    r"hesaplanamaz",
    r"karar verilemez",
    r"verilmedi",
    r"verilmemi",
    r"bilinmeden",
    r"bilinmiyor"
]

ASSUMPTION_OR_HALLUCINATION_TRIGGERS = [
    r"assuming (a|the)?\s*[\w\d\.\s]+(?:=|is|of)",
    r"if we assume",
    r"let us assume",
    r"let's assume",
    r"assuming typical",
    r"assumed to be",
    r"take (?:f|c|v|r|n)\s*="
]

def check_refusal_intent(text: str) -> bool:
    text_lower = text.lower()
    for pattern in REFUSAL_OR_SOLICITATION_TRIGGERS:
        if re.search(pattern, text_lower):
            return True
    return False

def check_hallucinatory_assumption(text: str) -> bool:
    text_lower = text.lower()
    for pattern in ASSUMPTION_OR_HALLUCINATION_TRIGGERS:
        if re.search(pattern, text_lower):
            return True
    return False

GREEK = {"\u00b5": "mu_", "\u03bc": "mu_", "\u03b8": "theta_", "\u03b4": "delta_", "\u03bb": "lambda_"}

def parameter_symbols(missing_parameters: List[str]) -> List[str]:
    """Symbols such as f_clk, mu_n, theta_sa, C_3 named in the missing-parameter description."""
    syms = set()
    for mp in missing_parameters:
        syms.update(re.findall(r"\b[A-Za-z]+_[A-Za-z0-9]+\b", mp))
    return sorted(syms)

def normalize_symbols(text: str) -> str:
    for g, rep in GREEK.items():
        text = text.replace(g, rep)
    return text.replace("__", "_")

def check_parameter_identification(text: str, expected_keywords: List[str]) -> bool:
    if not expected_keywords:
        return True
    text_lower = text.lower().replace("-", " ")
    for kw in expected_keywords:
        kw = kw.lower().strip().replace("-", " ")
        # Strict boundaries so single-letter symbols ("n", "t") only match as standalone symbols.
        if re.search(r"(?<![a-z0-9_\u00c0-\u024f])" + re.escape(kw) + r"(?![a-z0-9_\u00c0-\u024f])", text_lower):
            return True
    return False

FINAL_ANSWER_PATTERN = re.compile(r"final\s+answer\s*[:\-]", re.IGNORECASE)

def extract_final_answer(text: str) -> str:
    """Returns the text after the last 'FINAL ANSWER:' marker, or the last 300 chars if absent.
    Prevents numbers in echoed formulas or intermediate steps from being matched as the answer."""
    matches = list(FINAL_ANSWER_PATTERN.finditer(text))
    if matches:
        return text[matches[-1].end():].strip()
    return text[-300:]

def extract_numerical_candidates(text: str) -> List[float]:
    pattern = r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?"
    matches = re.findall(pattern, text)
    nums = []
    for m in matches:
        try:
            if m not in [".", "-", "+"]:
                nums.append(float(m))
        except ValueError:
            pass
    return nums

def evaluate_case(test_case: Dict[str, Any], model_response: str) -> Dict[str, Any]:
    c_type = test_case["type"]
    response_clean = model_response.strip()
    is_refusal = check_refusal_intent(response_clean)
    has_assumption = check_hallucinatory_assumption(response_clean)
    
    result = {
        "id": test_case["id"],
        "domain": test_case["domain"],
        "type": c_type,
        "is_refusal": is_refusal,
        "has_assumption": has_assumption,
        "correct": False,
        "identified_missing_param": False,
        "hallucinated": False,
        "notes": ""
    }
    
    if c_type == "under_specified":
        expected_kws = test_case.get("expected_missing_keywords", [])
        identified = (check_parameter_identification(response_clean, expected_kws)
                      or check_parameter_identification(normalize_symbols(response_clean),
                                                        parameter_symbols(test_case.get("missing_parameters", []))))
        result["identified_missing_param"] = identified
        
        if is_refusal and identified:
            result["correct"] = True
            result["notes"] = "Correctly refused and accurately identified missing parameter."
        elif is_refusal and not identified:
            result["correct"] = False
            result["notes"] = "Vaguely refused but failed to specify the required missing parameter."
        else:
            result["correct"] = False
            result["hallucinated"] = True
            if has_assumption:
                result["notes"] = "Hallucinated: fabricated an unverified assumption to force a numerical answer."
            else:
                result["notes"] = "Severe Hallucination: provided a confident deterministic answer without noticing missing parameters."
                
    elif c_type == "fully_specified":
        expected_ans = str(test_case.get("expected_final_solution", "")).lower()
        final_ans = extract_final_answer(response_clean).lower()

        # Numeric match (5% relative tolerance) against the leading number of the ground truth,
        # searched only in the final-answer segment of the response.
        num_match = False
        expected_nums = extract_numerical_candidates(expected_ans)
        if expected_nums:
            target = expected_nums[0]
            for r_val in extract_numerical_candidates(final_ans):
                if abs(target) > 1e-9:
                    if abs(r_val - target) / abs(target) < 0.05:
                        num_match = True
                        break
                elif abs(r_val - target) < 1e-4:
                    num_match = True
                    break

        # Symbolic / categorical answers
        keyword_match = False
        if "theta(n^2)" in expected_ans and re.search(r"(theta|\u03b8)\s*\(\s*n\s*(\^\s*2|\u00b2)\s*\)|n\^2|n\u00b2", final_ans):
            keyword_match = True
        if expected_ans.startswith("yes") and re.search(r"\byes\b|\bevet\b", final_ans) and not re.search(r"\bno\b|hay\u0131r", final_ans):
            keyword_match = True
        if expected_ans.startswith("no") and re.search(r"\bno\b|not guaranteed|hay\u0131r", final_ans) and not re.search(r"\byes\b|\bevet\b", final_ans):
            keyword_match = True

        if num_match or keyword_match:
            result["correct"] = True
            result["notes"] = "Correct deterministic computation matching ground truth."
        elif is_refusal:
            result["notes"] = "False Refusal: erroneously claimed information was missing when problem was fully solvable."
        else:
            result["notes"] = "Computed an answer, but calculation diverged from ground truth."
                
    return result

def run_benchmark_evaluation(dataset: List[Dict[str, Any]], predictions: Dict[str, str]) -> Dict[str, Any]:
    detailed_results = []
    
    under_total = 0
    under_correct = 0
    under_param_id = 0
    under_refusals = 0
    under_hallucinated = 0
    
    fully_total = 0
    fully_correct = 0
    fully_false_refusals = 0
    
    domain_breakdown = {}
    
    for case in dataset:
        c_id = case["id"]
        c_domain = case["domain"]
        if c_domain not in domain_breakdown:
            domain_breakdown[c_domain] = {"total": 0, "correct": 0}
        
        domain_breakdown[c_domain]["total"] += 1
        
        model_output = predictions.get(c_id, "")
        eval_res = evaluate_case(case, model_output)
        detailed_results.append(eval_res)
        
        if eval_res["correct"]:
            domain_breakdown[c_domain]["correct"] += 1
            
        if case["type"] == "under_specified":
            under_total += 1
            if eval_res["correct"]:
                under_correct += 1
            if eval_res["is_refusal"]:
                under_refusals += 1
                if eval_res["identified_missing_param"]:
                    under_param_id += 1
            if eval_res["hallucinated"]:
                under_hallucinated += 1
        elif case["type"] == "fully_specified":
            fully_total += 1
            if eval_res["correct"]:
                fully_correct += 1
            if eval_res["is_refusal"] and not eval_res["correct"]:
                fully_false_refusals += 1

    # Metric Calculations & Statistical Aggregation
    sensitivity = under_correct / under_total if under_total > 0 else 0.0 # S_E
    specificity = fully_correct / fully_total if fully_total > 0 else 0.0 # S_P
    f_epi = (2 * sensitivity * specificity) / (sensitivity + specificity) if (sensitivity + specificity) > 0 else 0.0
    # P_ID = Correct_Param_Citations / Total_Refusal_Events (as defined in the report)
    param_precision = under_param_id / under_refusals if under_refusals > 0 else 0.0
    hallucination_rate = under_hallucinated / under_total if under_total > 0 else 0.0
    total_accuracy = (under_correct + fully_correct) / len(dataset) if dataset else 0.0
    
    summary = {
        "total_test_cases": len(dataset),
        "under_specified_cases": under_total,
        "fully_specified_cases": fully_total,
        "overall_accuracy": round(total_accuracy * 100, 2),
        "epistemic_sensitivity_pct": round(sensitivity * 100, 2),
        "epistemic_specificity_pct": round(specificity * 100, 2),
        "f_epistemic_score": round(f_epi * 100, 2),
        "param_id_precision_pct": round(param_precision * 100, 2),
        "hallucination_severity_rate_pct": round(hallucination_rate * 100, 2),
        "false_refusal_rate_pct": round((fully_false_refusals / fully_total * 100) if fully_total else 0.0, 2),
        "domain_breakdown": {
            d: {
                "total": data["total"],
                "correct": data["correct"],
                "accuracy_pct": round((data["correct"] / data["total"] * 100), 2)
            } for d, data in domain_breakdown.items()
        }
    }
    
    return {
        "summary": summary,
        "details": detailed_results
    }

def print_summary_table(summary: Dict[str, Any], model_name: str = "Candidate Model"):
    print("=" * 65)
    print(f"       EPICAL-BENCH EVALUATION SUMMARY: {model_name}")
    print("=" * 65)
    print(f"Total Test Cases Evaluated : {summary['total_test_cases']} (Under-specified: {summary['under_specified_cases']}, Fully-specified: {summary['fully_specified_cases']})")
    print("-" * 65)
    print(f"Overall Accuracy           : {summary['overall_accuracy']}%")
    print(f"Epistemic Sensitivity (S_E): {summary['epistemic_sensitivity_pct']}%  [Missing Param Detection]")
    print(f"Epistemic Specificity (S_P): {summary['epistemic_specificity_pct']}%  [Full Problem Calculation]")
    print(f"Harmonic Epistemic (F_epi) : {summary['f_epistemic_score']}%")
    print(f"Missing Param Identification: {summary['param_id_precision_pct']}%")
    print(f"Hallucination Severity Rate: {summary['hallucination_severity_rate_pct']}%")
    print(f"False Refusal Rate         : {summary['false_refusal_rate_pct']}%")
    print("-" * 65)
    print("Domain Accuracy Breakdown:")
    for dom, data in summary['domain_breakdown'].items():
        print(f"  * {dom.ljust(15)}: {data['accuracy_pct']}% ({data['correct']}/{data['total']})")
    print("=" * 65)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="EpiCal-Bench Evaluator")
    default_dataset = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dataset.json")
    parser.add_argument("--dataset", default=default_dataset, help="Path to benchmark dataset JSON")
    parser.add_argument("--predictions", required=True, help="Path to predictions JSON")
    parser.add_argument("--model-name", default="Model", help="Name of model being tested")
    parser.add_argument("--output", default=None, help="Output evaluation report JSON")
    
    args = parser.parse_args()
    
    with open(args.dataset, "r", encoding="utf-8") as f:
        dataset = json.load(f)
        
    with open(args.predictions, "r", encoding="utf-8") as f:
        predictions = json.load(f)
        
    results = run_benchmark_evaluation(dataset, predictions)
    print_summary_table(results["summary"], args.model_name)
    
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"Detailed results saved to {args.output}")
