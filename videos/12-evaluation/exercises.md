# Video 12 - Exercises (about 15 minutes)

Do these in your copy of `notebooks/12-evaluation`, below the last cell. **Predict first** every time.

Solutions: `notebooks/12-evaluation-solutions` (try first!).

---

## Exercise 1 - Add one eval case (4 min)
Add case **11** to `EVAL_SET`: ask for **25%** of customer **42**'s order total. `must_include` should require **62.5** (or **62.50** - your choice, but be consistent in `score_case`).

**Predict first:** will the baseline agent pass without any prompt change?

**Then:** run `run_eval` and record the new pass rate.

## Exercise 2 - Forbidden words (3 min)
Add `forbidden: ["approximately", "around"]` to the 15% case (case 01). Run eval.

**Predict first:** does Llama ever use hedge words when the math is exact?

**Then:** if it fails, decide: loosen the check or tighten the system prompt?

## Exercise 3 - Regression hunt (4 min)
Change the system prompt to say "Always answer in one short sentence." Re-run the full suite.

**Predict first:** which cases might fail - math precision, customer names, or "not found" wording?

## Exercise 4 - Trace a failure (4 min)
Pick one **FAIL** from the scorecard. Run that question once with `verbose=True` (or re-use Video 10 tracing). 

**Predict first:** did it fail because the **final string** missed a keyword, or because a **tool** returned the wrong fact?

**Then:** write one sentence: fix prompt, fix tool, or fix the eval check?

## Bonus - Mini held-out set (optional)
Create `HELD_OUT` with **two** new questions **not** in `EVAL_SET`. Run them once each. 

**Then think:** why should you not edit `EVAL_SET` until these pass too?