# Video 10 - Exercises (about 15 minutes)

Do these in your copy of `notebooks/10-tracing`, below the last cell. **Predict first** every time.

Solutions: `notebooks/10-tracing-solutions` (try first!).

---

## Exercise 1 - Find the tool_calls (4 min)
Run the agent on the 15% question. In the trace viewer (or via `get_trace`), open the **first LLM span**.

**Predict first:** what function name and arguments did the model request?

**Then:** write them down from the span inputs/outputs.

## Exercise 2 - What was slowest? (4 min)
Print each span's duration. Rank AGENT / LLM / TOOL.

**Predict first:** are tool calls or LLM calls slower on this tiny fake data?

## Exercise 3 - Trace a guardrail stop (4 min)
Call the agent with `max_steps=1` on the 15% question. Inspect the trace.

**Predict first:** how many LLM spans? Is there a final-answer LLM span?

## Bonus - Count tokens (3 min)
From the last trace (or by summing `response.usage` yourself into span attributes), report total prompt + completion tokens for the run.

**Then think:** how would you alert if a single question exceeded 10,000 tokens?
