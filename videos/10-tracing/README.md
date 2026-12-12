# Video 10 - Seeing inside the agent

![You are here](you-are-here.svg)

**Length:** about 10 minutes | **Phase:** Production | **Prerequisites:** [Video 09](../09-safe-agents/README.md)

## By the end of this video you can
1. Turn on **MLflow tracing** with one line of autolog.
2. Decorate tools and the agent so every call shows up as a **span**.
3. Open a trace and point to each **LLM** and **TOOL** decision.
4. Read a trace in code - timings, structure, and where a bug hid.

## The one idea
> Agents make many hidden decisions. **Tracing** records every LLM call and tool call so you can debug them. You can't improve what you can't see.

![A trace is a tree](diagrams/01-trace-is-a-tree.svg)

Welcome to the **Production** phase. Videos 08-09 built a safe agent. Today you learn to *see* it.

## Why this video exists
Print statements show one line at a time. A trace shows the whole run as a tree: which tools ran, what arguments, what came back, how long each step took, and how many tokens you spent.

## Deliberately NOT in this video
Unity Catalog / real tables (Video 11). Evaluation suites (Video 12). Deploying an endpoint (Video 13).

## Files

| File | Use it to |
| --- | --- |
| [notebooks/10-tracing](notebooks/) | Code along with the video |
| [notebooks/10-tracing-solutions](notebooks/) | Check your exercise answers (try first!) |
| [script.md](script.md) | Read the narration or use it as a transcript |
| [exercises.md](exercises.md) | Practise after watching (about 15 minutes) |
| [quiz.md](quiz.md) | Check you got it (5 questions) |
| [cheatsheet.md](cheatsheet.md) | Keep open while coding |
| [diagrams/](diagrams/) | The three diagrams from the video |

## Diagrams in this video
1. [A trace is a tree](diagrams/01-trace-is-a-tree.svg)
2. [autolog + @mlflow.trace](diagrams/02-autolog-and-decorators.svg)
3. [Debug from a trace](diagrams/03-debug-from-trace.svg)

## Recurring segments
* **What could go wrong?** Tracing records what happened - it does not fix a buggy tool. If `calculator` returns the wrong number, the trace will show the bad result clearly. You still have to notice and fix the tool.
* **Cost meter:** sum token usage across LLM spans in the trace. One 15% question is typically 2-3 LLM calls; the trace makes the total visible without hand-counting prints.

## Model differences we found
* Autolog wraps the OpenAI-compatible client the same way for Llama and Claude on Databricks - the span tree shape is the same; only the number of tool rounds may differ (Video 08).

## Next
[Video 11 - Agents on real data](../11-real-data/README.md)
