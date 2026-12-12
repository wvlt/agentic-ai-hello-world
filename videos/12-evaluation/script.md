# Video 12 Script - Is my agent any good?

**Format:** voice-over on screen recording | **Target length:** 12 minutes | **Notebook:** `notebooks/12-evaluation`

Conventions: **[SCREEN]** = what is on screen, **[DO]** = action to perform, plain text = narration.

---

## 0:00 - Hook (30 s)
**[SCREEN]** A slick demo: 15% of customer 42 - perfect answer. Cut to the same agent on a new question - wrong number, no apology.

The demo lied. Today: how to **score** an agent so you know when it is really better.

## 0:30 - You are here (15 s)
**[SCREEN]** `you-are-here.svg`

Production phase. Real data, traces - now **evaluation**.

## 0:45 - The one big idea (60 s)
**[SCREEN]** `diagrams/01-demo-vs-eval.svg`

A **demo** is one path you rehearsed. An **eval suite** is a fixed list of questions with **pass/fail checks**. Run it after every change. The pass rate is your score.

## 1:45 - Connect + simple agent (60 s)
**[DO]** Run *Connect* and *Agent + tools*.

Same pattern as Video 08: fake `ORDERS`, `get_order_total`, `calculator`, and a small `run_agent` loop. We are not building a new agent - we are **testing** the one you have.

## 2:45 - Define EVAL_SET (90 s)
**[DO]** Run *Define EVAL_SET*.

About ten dicts: `id`, `question`, `must_include` (keywords or numbers), optional `forbidden`. Example: 15% of customer 42 must include `37.5`; unknown customer 99 must include `not found` and must not invent a dollar amount.

## 4:15 - score_case and run_eval (90 s)
**[SCREEN]** `diagrams/03-scorecard.svg`
**[DO]** Run *Score one case* then *Run full eval*.

`score_case` lowercases the answer and checks substrings. `run_eval` loops, prints a table, prints **pass rate**. This is your scorecard.

## 5:45 - Baseline score (45 s)
**[DO]** Run *Baseline pass rate*.

Not always 10/10 on the first try - that is the point. You now have a number **before** you "improve" anything.

## 6:30 - Fix a failure (90 s)
**[SCREEN]** `diagrams/02-eval-loop.svg`
**[DO]** Run *Weak prompt - watch a fail* then *Strong prompt - re-run eval*.

Start with a system prompt that **guesses** instead of using tools. Case 05 or similar fails. Tighten the prompt: must call `get_order_total` for order facts. Re-run the **whole** suite - see pass rate climb. One fix can break another case - that is why you re-run all ten.

## 8:00 - LLM-as-judge preview (60 s)
**[DO]** Run *LLM judge preview (one case)*.

Optional second opinion: ask the model to return JSON `{pass: bool, reason: str}`. **Preview only** - judges cost money and can disagree. For this course, **keyword checks** are the default; judges help on free-text rubrics later.

## 9:00 - Cost meter (45 s)
**[DO]** Run *Cost meter for one eval run*.

Ten questions, roughly three LLM calls each - about thirty calls per full suite. Multiply tokens by price. Eval is cheap compared to shipping a broken agent, but do not run it inside every edit loop.

## 9:45 - What could go wrong? (45 s)
If you keep editing until these exact ten pass, you are **memorizing the test**. Keep a separate set of questions you do not tune against (held-out). Suites catch **regressions**; they do not prove your agent is wise.

## 10:30 - Recap and next (90 s)
**[SCREEN]** `you-are-here.svg`

Today: EVAL_SET, `run_eval`, read the scorecard, fix and re-score, cost of a full run. Demos impress; **eval** tells the truth.

Next: Video 13 - from notebook to a **deployed** agent endpoint.