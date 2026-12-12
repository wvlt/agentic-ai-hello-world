# Video 11 Script - Agents on real data

**Format:** voice-over on screen recording | **Target length:** 11 minutes | **Notebook:** `notebooks/11-real-data`

Conventions: **[SCREEN]** = what is on screen, **[DO]** = action to perform, plain text = narration.

---

## 0:00 - Hook (30 s)
**[SCREEN]** The same 15% question - but now the order rows live in `catalog.schema.orders`, and a refund question needs the policy doc.

Training wheels off. Your agent should answer from **your** tables and **your** docs - without handing the model the keys to the warehouse.

## 0:30 - You are here (15 s)
**[SCREEN]** `you-are-here.svg`

Still in the Production phase. Tracing showed you the run. Today: what the tools are **connected to**.

## 0:45 - The one big idea (60 s)
**[SCREEN]** `diagrams/01-from-fake-to-tables.svg`

Videos 06-09 used Python dicts. Fine for learning. In production, data sits in **Unity Catalog** tables with ACLs and lineage.

The agent still does not get SQL access. **You** wrap the table in a **read-only tool** - `query_orders(customer_id, month)` - that returns only the rows the model needs. Same loop as Video 08; different back end.

## 1:45 - Connect (30 s)
**[DO]** Run *Connect*.

Same client as always: `WorkspaceClient`, `databricks-meta-llama-3-3-70b-instruct`. Real UC wiring is `spark.sql` or a UC function behind this tool - we simulate the table locally so the pattern is clear.

## 2:15 - Simulate the UC table (75 s)
**[DO]** Run *Build the orders table*.

Four columns: `customer_id`, `date`, `status`, `total`. Four hundred rows - same shape as Video 07's stress test. Comment in code: **in production this is `catalog.schema.orders`**.

## 3:30 - query_orders (60 s)
**[DO]** Run *query_orders tool*.

Narrow filter in Python: by customer, optional month, exclude `cancelled`, return a small JSON list. Read-only. No arbitrary WHERE from the model.

## 4:30 - search_docs (60 s)
**[SCREEN]** `diagrams/02-retrieval-as-a-tool.svg`
**[DO]** Run *search_docs tool*.

Small `DOCS` dict. Keyword scoring, top three snippets. **Retrieval is a tool call** - not ten pages pasted into the system prompt. In production this becomes Vector Search or Enterprise Search - same boundary.

## 5:30 - Tool specs + agent loop (90 s)
**[DO]** Run *Tool specs*, then *run_data_agent*.

Two tools on the menu. Reuse Video 07 golden rules inside a Video 08 loop. Video 09: **errors as results**, `max_steps`, try/except on every tool call.

**Predict first:** "What did customer 42 spend in March 2026, and can they get a refund on a shipped order?"

## 7:00 - Run combined questions (60 s)
**[DO]** Run *Ask the data agent*.

Watch the steps: `query_orders` for facts, `search_docs` for policy language. The model stitches the answer.

## 8:00 - Dump vs narrow (75 s)
**[SCREEN]** `diagrams/03-narrow-not-dump.svg`
**[DO]** Run *Dump vs narrow - token contrast*.

Echo Video 07: `dump_all_orders()` floods the context window - about thirty-one thousand input tokens in our run. `query_orders` lands around nine hundred. Cheaper **and** more reliable because Python did the filter and sum.

## 9:15 - Cost meter (45 s)
**[DO]** Run *Cost meter*.

Count tokens for a realistic question with two tool rounds. Agents on real data multiply cost when tools return megabytes. Design narrow tools first; tracing (Video 10) proves the payload size.

## 10:00 - What could go wrong? (45 s)
**[DO]** Run *What could go wrong? refuse writes*.

We **do not** register `update_order_status` or `run_sql`. If you add them without approval gates, the model can invent a reason to write. Show a stub write tool returning `"error: write requires approval"`. **Read-only only** on the agent menu.

Unrestricted SQL is the same class of bug: never pass the model's string straight to `spark.sql`.

## 10:45 - Recap and next (45 s)
**[SCREEN]** `you-are-here.svg`

Today: UC-shaped data behind `query_orders`, `search_docs` as retrieval-as-tool, combined agent loop, dump-vs-narrow tokens, read-only boundary.

Next: Video 12 - **evaluation** - so you know when the agent on real data is actually good enough to ship.