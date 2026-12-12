# Video 10 Script - Seeing inside the agent

**Format:** voice-over on screen recording | **Target length:** 10 minutes | **Notebook:** `notebooks/10-tracing`

Conventions: **[SCREEN]** = what is on screen, **[DO]** = action to perform, plain text = narration.

---

## 0:00 - Hook (30 s)
**[SCREEN]** A wrong agent answer. Then a trace tree with one TOOL span highlighted - calculator returned garbage.

The agent looked confident. The bug was one tool result. Today: how to *see* every decision.

## 0:30 - You are here (15 s)
**[SCREEN]** `you-are-here.svg`

Production phase. Safe agent in hand. Now observability.

## 0:45 - The one big idea (60 s)
**[SCREEN]** `diagrams/01-trace-is-a-tree.svg`

A **trace** is a tree of **spans**. The parent is the whole agent run. Children are LLM calls and tool calls. Each span has inputs, outputs, and timing. Click through them and you can replay what happened.

## 1:45 - Turn on autolog (45 s)
**[DO]** Run *Connect + autolog*.

One line: `mlflow.openai.autolog()`. From now on, every `chat.completions.create` becomes an LLM span automatically.

## 2:30 - Decorate tools and the agent (75 s)
**[SCREEN]** `diagrams/02-autolog-and-decorators.svg`
**[DO]** Run *Traced tools*, then *Traced agent*.

`@mlflow.trace(span_type="TOOL")` on each function. `@mlflow.trace(span_type="AGENT")` on the loop. Autolog covers the model. Decorators cover your code. Together you get the full tree.

## 3:45 - Run and open the viewer (75 s)
**[DO]** Run *Run a traced question*.

Ask the 15% question. Under the cell: a trace viewer. Click the AGENT span - see children. Click an LLM span - see the tool_calls. Click a TOOL span - see arguments and return value. That is debugging.

## 5:00 - Read the trace in code (60 s)
**[DO]** Run *Read the last trace*.

`mlflow.get_last_active_trace_id()` then `get_trace`. Loop the spans: type, name, duration. Traces are data - you can count LLM calls, find the slowest span, or fail a test when a tool errors.

## 6:00 - Debug a wrong answer (90 s)
**[SCREEN]** `diagrams/03-debug-from-trace.svg`
**[DO]** Run *Break a tool on purpose*.

Poison the calculator - add 1000 to every result. Run the agent. Answer looks precise and wrong. Open the trace: TOOL calculator shows the bad return. The LLM trusted it (Video 06). Fix the tool, re-run, trace goes green.

## 7:30 - Cost meter from the trace (45 s)
**[DO]** Run *Cost meter from spans*.

Pull token totals from the LLM spans (or from your own counters alongside). Example dollars. The point: one place to see cost for the whole run.

## 8:15 - What could go wrong? (45 s)
Tracing is a camera, not a seatbelt. It will happily record five repeated tool calls and a truncated reply. Combine with Video 09 guardrails - and use traces to *verify* the seatbelts fired.

## 9:00 - Recap and next (60 s)
**[SCREEN]** `you-are-here.svg`

Today: autolog + decorators, read the tree, debug from a TOOL span, cost from the run. Always trace agents.

Next: real data - Unity Catalog tools and retrieval, so the agent answers from *your* tables.
