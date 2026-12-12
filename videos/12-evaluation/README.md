# Video 12 - Is my agent any good?

![You are here](you-are-here.svg)

**Length:** about 12 minutes | **Phase:** Production | **Prerequisites:** [Video 11](../11-real-data/README.md)

## By the end of this video you can
1. Explain why a **demo is not a test**.
2. Define an **EVAL_SET** of ~10 cases with `must_include` (and optional `forbidden`) checks.
3. Run **`run_eval`** and read a **pass rate** scorecard.
4. Fix a failing case (prompt or tool) and **re-score** to see improvement.
5. Name when **keyword checks** are enough vs when you might add an LLM judge later.

## The one idea
> A demo is not a test. Write a fixed suite of questions with expected checks, score the agent every time, and improve from failures. **You cannot ship what you do not measure.**

![Demo vs eval](diagrams/01-demo-vs-eval.svg)

You have traced the agent (Video 10) and pointed it at data (Video 11). Today you ask: **is it actually good?**

## Why this video exists
One polished question on stage hides brittle prompts and lucky tool paths. Production needs a repeatable suite: same cases, same checks, a number you can compare before and after every change.

## Deliberately NOT in this video
Full LLM-as-judge pipelines, human labeling UIs, or held-out test sets (we preview the judge idea only). Deploying to an endpoint (Video 13).

## Files

| File | Use it to |
| --- | --- |
| [notebooks/12-evaluation](notebooks/) | Code along with the video |
| [notebooks/12-evaluation-solutions](notebooks/) | Check your exercise answers (try first!) |
| [script.md](script.md) | Read the narration or use it as a transcript |
| [exercises.md](exercises.md) | Practise after watching (about 15 minutes) |
| [quiz.md](quiz.md) | Check you got it (5 questions) |
| [cheatsheet.md](cheatsheet.md) | Keep open while coding |
| [diagrams/](diagrams/) | The three diagrams from the video |

## Diagrams in this video
1. [A demo is not a test](diagrams/01-demo-vs-eval.svg)
2. [The evaluation loop](diagrams/02-eval-loop.svg)
3. [Example scorecard](diagrams/03-scorecard.svg)

## Recurring segments
* **What could go wrong?** Tuning until 10/10 on the same 10 questions is **overfitting**. The suite is for regression during development; later you need fresh **held-out** questions users will actually ask.
* **Cost meter:** one full eval run = **N questions x (LLM calls per question)**. Ten suite cases at ~3 calls each is ~30 model calls per run - run eval before you merge, not on every keystroke.

## Model differences we found
* Pass rates can differ slightly by model (parallel tool calls vs one-at-a-time). Keep the **same model** when comparing scores across prompt versions.

## Next
[Video 13 - From script to product](../13-to-production/README.md)