# Video 12 - Cheatsheet

## The one idea
**A demo is not a test.** Fixed cases + checks + pass rate = evaluation.

## Eval case shape
```python
{
    "id": "01",
    "question": "What's 15% of the order total for customer 42?",
    "must_include": ["37.5"],           # all must appear in final answer
    "forbidden": [],                    # optional: fail if any appear
}
```

## Score one answer
```python
def score_case(answer: str, case: dict) -> tuple[bool, str]:
    text = (answer or "").lower()
    for needle in case.get("must_include", []):
        if needle.lower() not in text:
            return False, f"missing {needle!r}"
    for bad in case.get("forbidden", []):
        if bad.lower() in text:
            return False, f"forbidden {bad!r}"
    return True, "ok"
```

## Run the suite
```python
def run_eval(agent_fn, cases, verbose=False):
    rows = []
    for case in cases:
        answer = agent_fn(case["question"])
        ok, reason = score_case(answer, case)
        rows.append({**case, "pass": ok, "reason": reason, "answer": answer})
    passed = sum(r["pass"] for r in rows)
    print(f"Pass rate: {passed}/{len(rows)}")
    return rows
```

## The loop
1. Run `run_eval` -> scorecard  
2. Pick a **FAIL** -> read answer + reason  
3. Fix **prompt**, **tool**, or (sometimes) the **check**  
4. Re-run **all** cases  

## LLM judge (preview only)
```python
# Ask model for JSON: {"pass": bool, "reason": str}
# Extra cost; use when keywords are not enough.
```

## Cost meter
`full_eval_cost approx N_cases x avg_LLM_calls_per_question x tokens x price`

## Remember
* Same **model** when comparing scores across prompt versions.
* Traces (Video 10) debug **why** a case failed.
* Do not **overfit** the suite - keep held-out questions later.