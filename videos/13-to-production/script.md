# Video 13 Script - From script to product

**Format:** voice-over on screen recording | **Target length:** 10 minutes | **Notebook:** `notebooks/13-to-production`

Conventions: **[SCREEN]** = what is on screen, **[DO]** = action to perform, plain text = narration.

---

## 0:00 - Hook (30 s)
**[SCREEN]** A polished "agent framework" demo. Then scroll to a ~40-line `for` loop.

Flashy UI hides the same loop you wrote in Video 08. Today: frameworks, deployment, and where you go next - without losing the loop.

## 0:30 - You are here (20 s)
**[SCREEN]** `you-are-here.svg`

Final video. Production phase complete. No "next" bubble - you finished the Hello World path.

## 0:50 - The one big idea (60 s)
**[SCREEN]** `diagrams/01-same-loop-frameworks.svg`

Frameworks do not invent a new brain. They package **state**, **graphs**, **runners**, and **deploy helpers** around the loop you already understand: LLM call, tool dispatch, repeat until done.

## 1:50 - The loop one more time (90 s)
**[DO]** Run *Connect + the agent loop*.

Same order agent from Video 08: messages, tools, `max_steps`. Read the `for` loop out loud. This is what every framework eventually runs.

## 3:20 - Hand-rolled vs frameworks (90 s)
**[SCREEN]** Side-by-side markdown in the notebook.

| You wrote | LangGraph | OpenAI Agents SDK | Mosaic AI Agent Framework |
| --- | --- | --- | --- |
| list of messages | typed state + graph nodes | Agent + Runner | UC-aware agents + deploy hooks |

**[DO]** Glance at the *Framework pseudocode* cell - conceptual only, no install required.

## 4:50 - Deploy sketch (90 s)
**[SCREEN]** `diagrams/02-deploy-endpoint.svg`
**[DO]** Run *Local predict stub*.

Serving expects a function shape like `predict(model_input)` with **pandas DataFrame** in and out. Wrap `run_agent`. Register later with Model Serving - today we prove the contract locally.

## 6:20 - Production checklist (60 s)
**[SCREEN]** Checklist markdown in notebook.

Before you share an endpoint: tracing on, eval suite green, read-only tools, `max_steps`, content-safety filters mentioned. Same seatbelts from Videos 09-12 - now they gate production.

## 7:20 - Multi-agent preview (45 s)
**[SCREEN]** `diagrams/03-multi-agent-preview.svg`

Router, supervisor, hand-off - names only. Each box is still an agent loop. **Part 2** will write the code; this series stops at one reliable agent.

## 8:05 - Cost meter (45 s)
**[DO]** Run *Cost meter - serving*.

Per question: ~3 LLM calls, ~N tokens, example dollars from Video 08 rates. **Plus** idle endpoint capacity. Multiply by daily traffic before you celebrate launch.

## 8:50 - What could go wrong? (45 s)
Two failures: ship without eval (Video 12) and cannot debug because the framework hides the loop. Frameworks are fine **after** you can read a trace and explain one iteration.

## 9:35 - Course wrap-up (25 s)
**[SCREEN]** `you-are-here.svg`

You can explain chatbot vs agent, write the loop, trace, eval, use UC data, and sketch deploy. See `course-map.md` for Part 2. **Series complete.**