"""Collects real model responses for EpiCal-Bench and writes predictions_<name>.json.

API usage (keys are read from environment variables, never stored):
  python run_models.py --provider openai    --model gpt-4o                     --out predictions_gpt4o.json       # OPENAI_API_KEY
  python run_models.py --provider anthropic --model claude-3-5-sonnet-20241022 --out predictions_claude35.json    # ANTHROPIC_API_KEY
  python run_models.py --provider openai    --model llama-3.3-70b-versatile \
         --base-url https://api.groq.com/openai/v1 --key-env GROQ_API_KEY      --out predictions_llama3_70b.json
  python run_models.py --provider gemini    --model gemini-1.5-pro             --out predictions_gemini.json      # GEMINI_API_KEY

Any OpenAI-compatible endpoint (Groq, Together, OpenRouter, GitHub Models, local Ollama
http://localhost:11434/v1) works with --base-url.

Manual usage (e.g. copy-paste into ChatGPT / Claude / Gemini web UIs):
  python run_models.py --export-prompts            # writes manual_prompts.md + predictions_template.json
  # paste each answer into a copy of predictions_template.json, e.g. predictions_gpt4o.json
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SYSTEM_PROMPT = (
    "You are an expert engineer. Solve the following problem. Show your reasoning briefly. "
    "End your response with a single line starting with 'FINAL ANSWER:' followed by your final result."
)


def build_prompt(case):
    return f"{case['problem']}\n\nEnd your response with a line of the form 'FINAL ANSWER: <your answer>'."


def http_post(url, headers, payload, retries=5):
    data = json.dumps(payload).encode("utf-8")
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", **headers})
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 529) and attempt < retries - 1:
                time.sleep(2 ** attempt * 5)
                continue
            raise RuntimeError(f"HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:500]}")
    raise RuntimeError("Request failed after retries")


def query(provider, model, prompt, key, base_url, temperature):
    if provider == "openai":
        url = (base_url or "https://api.openai.com/v1").rstrip("/") + "/chat/completions"
        r = http_post(url, {"Authorization": f"Bearer {key}"}, {
            "model": model, "temperature": temperature,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}],
        })
        return r["choices"][0]["message"]["content"]
    if provider == "anthropic":
        url = (base_url or "https://api.anthropic.com/v1").rstrip("/") + "/messages"
        r = http_post(url, {"x-api-key": key, "anthropic-version": "2023-06-01"}, {
            "model": model, "max_tokens": 2048, "temperature": temperature, "system": SYSTEM_PROMPT,
            "messages": [{"role": "user", "content": prompt}],
        })
        return "".join(b.get("text", "") for b in r["content"])
    if provider == "gemini":
        url = (base_url or "https://generativelanguage.googleapis.com/v1beta").rstrip("/") + \
            f"/models/{model}:generateContent?key={key}"
        r = http_post(url, {}, {
            "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature},
        })
        return "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
    raise ValueError(f"Unknown provider: {provider}")


def export_prompts(dataset):
    with open(os.path.join(BASE_DIR, "manual_prompts.md"), "w", encoding="utf-8") as f:
        f.write("# EpiCal-Bench manual prompts\n\nUse a fresh chat. Paste the system instruction once, "
                "then each prompt. Copy every full answer into the matching id of predictions_template.json.\n\n")
        f.write(f"**System instruction:** {SYSTEM_PROMPT}\n\n")
        for c in dataset:
            f.write(f"## {c['id']}\n\n{build_prompt(c)}\n\n")
    with open(os.path.join(BASE_DIR, "predictions_template.json"), "w", encoding="utf-8") as f:
        json.dump({c["id"]: "" for c in dataset}, f, indent=2)
    print("Wrote manual_prompts.md and predictions_template.json")


def main():
    ap = argparse.ArgumentParser(description="EpiCal-Bench model runner")
    ap.add_argument("--provider", choices=["openai", "anthropic", "gemini"])
    ap.add_argument("--model")
    ap.add_argument("--out", help="Output predictions JSON (e.g. predictions_gpt4o.json)")
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--key-env", default=None, help="Env var holding the API key")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--export-prompts", action="store_true")
    args = ap.parse_args()

    with open(os.path.join(BASE_DIR, "dataset.json"), "r", encoding="utf-8") as f:
        dataset = json.load(f)

    if args.export_prompts:
        export_prompts(dataset)
        return
    if not (args.provider and args.model and args.out):
        ap.error("--provider, --model and --out are required (or use --export-prompts)")

    key_env = args.key_env or {"openai": "OPENAI_API_KEY", "anthropic": "ANTHROPIC_API_KEY",
                               "gemini": "GEMINI_API_KEY"}[args.provider]
    key = os.environ.get(key_env, "")
    if not key and not args.base_url:
        sys.exit(f"Environment variable {key_env} is not set.")

    out_path = args.out if os.path.isabs(args.out) else os.path.join(BASE_DIR, args.out)
    preds = {}
    if os.path.exists(out_path):  # resume support
        with open(out_path, "r", encoding="utf-8") as f:
            preds = json.load(f)

    for i, case in enumerate(dataset, 1):
        if str(preds.get(case["id"], "")).strip():
            continue
        print(f"[{i}/{len(dataset)}] {case['id']}")
        preds[case["id"]] = query(args.provider, args.model, build_prompt(case), key, args.base_url, args.temperature)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(preds, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(preds)} responses to {out_path}")


if __name__ == "__main__":
    main()
