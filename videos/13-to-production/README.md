# Video 13 - From script to product

![You are here](you-are-here.svg)

**Length:** about 10 minutes | **Phase:** Production | **Prerequisites:** [Video 12](../12-evaluation/README.md)

**Series status:** This is the **final video** of Agentic AI Hello World. You now have a map from first LLM call to a deployable agent endpoint. See [course-map.md](../course-map.md) for what we covered and [Part 2 topics](#series-complete-whats-next) we left for later.

## By the end of this video you can
1. Point at the **~40-line loop** frameworks wrap - and say what LangGraph / Agents SDK / Mosaic AI add.
2. Sketch **`predict(model_input)`** as a serving wrapper (DataFrame in, DataFrame out).
3. Run through a **production checklist** before you register an endpoint.
4. Name **router / supervisor / hand-off** multi-agent patterns (preview only).
5. Explain that **shipping is not a new brain** - it is eval + tracing + guardrails + an API.

## The one idea
> You already wrote the agent. **Frameworks wrap the same loop.** Shipping means an endpoint, eval, tracing, and guardrails - not replacing your brain with magic.

![Same loop, frameworks around](diagrams/01-same-loop-frameworks.svg)

## Why this video exists
Video 08 gave you a real agent in plain Python. Videos 10-12 gave you observability, real data, and evaluation. Today: how that notebook becomes something other code can call - and where frameworks fit without erasing what you built.

## Deliberately NOT in this video
Full multi-agent code (Part 2). Actually clicking "Deploy" in every workspace (we sketch `predict` locally). Deep dives on LangGraph installs or advanced gateway guardrails.

## Files

| File | Use it to |
| --- | --- |
| [notebooks/13-to-production](notebooks/) | Code along with the video |
| [notebooks/13-to-production-solutions](notebooks/) | Check your exercise answers (try first!) |
| [script.md](script.md) | Read the narration or use it as a transcript |
| [exercises.md](exercises.md) | Practise after watching (about 15 minutes) |
| [quiz.md](quiz.md) | Check you got it (5 questions) |
| [cheatsheet.md](cheatsheet.md) | Keep open while coding |
| [diagrams/](diagrams/) | The three diagrams from the video |

## Diagrams in this video
1. [Same loop - frameworks add structure](diagrams/01-same-loop-frameworks.svg)
2. [Notebook to serving endpoint](diagrams/02-deploy-endpoint.svg)
3. [Multi-agent preview](diagrams/03-multi-agent-preview.svg)

## Recurring segments
* **What could go wrong?** Deploying without a green eval suite; trusting a framework so you cannot explain the loop inside it.
* **Cost meter:** A serving endpoint has **idle** cost (capacity you pay for) plus **per-call** token cost (Video 08 rates). Estimate both before you share a URL.

## Series complete - what's next
You can explain **chatbot vs agent**, write the **loop**, add **seatbelts**, **trace**, **eval**, connect **Unity Catalog** data, and sketch **deploy**.

Topics saved for **Part 2 - Production agents** (see [course-map.md](../course-map.md#deliberately-left-out-part-2---production-agents)):
* Multi-agent orchestration (supervisors, routers, hand-offs)
* Planner/executor and reflection patterns
* Long-term memory stores
* Advanced guardrails with Unity Gateway
* Async execution and storing agent state
* Scaling, rate limits and load testing
* Cost optimisation: caching and routing to smaller models

Return to the [series README](../README.md) or re-run any notebook when you need a refresher.