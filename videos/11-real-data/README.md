# Video 11 - Agents on real data

![You are here](you-are-here.svg)

**Length:** about 11 minutes | **Phase:** Production | **Prerequisites:** [Video 10](../10-tracing/README.md)

## By the end of this video you can
1. Replace in-notebook **fake dicts** with **table-shaped data** behind read-only tools.
2. Implement **`query_orders`** - a narrow, SQL-like filter - instead of dumping whole tables.
3. Implement **`search_docs`** so **retrieval** is a tool call, not a giant system prompt.
4. Run an **agent loop** that combines structured data + docs (Videos 08-09 patterns).
5. Explain why **write tools** and **unrestricted SQL** must stay off the menu.

## The one idea
> Fake dicts were training wheels. Real agents answer from **your** data through **narrow, read-only tools** - and pull documents via **retrieval as a tool**, not paste-everything.

![From fake dicts to tables](diagrams/01-from-fake-to-tables.svg)

You already have a traced, guarded agent (Videos 08-10). Today the tools point at **Unity Catalog-shaped** orders and a small **docs** index.

## Why this video exists
Production data lives in governed tables and document stores. The model should never get a JDBC string or raw `SELECT *`. You expose **opinionated tools** - filtered reads and top-k search - and let the loop decide when to call them.

## Deliberately NOT in this video
Full Vector Search setup, Lakehouse AI managed agents, or deploying a UC function (patterns only - we simulate the table in pandas). Evaluation suites (Video 12). Shipping an endpoint (Video 13).

## Files

| File | Use it to |
| --- | --- |
| [notebooks/11-real-data](notebooks/) | Code along with the video |
| [notebooks/11-real-data-solutions](notebooks/) | Check your exercise answers (try first!) |
| [script.md](script.md) | Read the narration or use it as a transcript |
| [exercises.md](exercises.md) | Practise after watching (about 15 minutes) |
| [quiz.md](quiz.md) | Check you got it (5 questions) |
| [cheatsheet.md](cheatsheet.md) | Keep open while coding |
| [diagrams/](diagrams/) | The three diagrams from the video |

## Diagrams in this video
1. [From fake dicts to UC tables as tools](diagrams/01-from-fake-to-tables.svg)
2. [Retrieval as a tool](diagrams/02-retrieval-as-a-tool.svg)
3. [Narrow query vs dump-everything (tokens)](diagrams/03-narrow-not-dump.svg)

## Recurring segments
* **What could go wrong?** Exposing a **write** tool (`update_order_status`) or **`run_sql(query)`** with no guardrails lets the model change data or scan entire catalogs. We keep an allow-list of **read-only** tools only - writes return `"error: write requires approval"` and never execute.
* **Cost meter:** `dump_all_orders()` pushed **~31,000** input tokens on the next model call in our demo; `query_orders(42, "2026-03")` pushed **~900** - about **35x** fewer - and the narrow path matched the Python ground truth every time.

## Model differences we found
* Llama 3.3 reliably chains `query_orders` then `search_docs` when the question mixes totals and policy text. If the model skips `search_docs`, tighten the tool description ("use for refund or shipping policy questions").
* Token counts depend on table width and row count; the **ratio** dump-vs-narrow is what matters for design reviews.

## Next
[Video 12 - Is my agent any good?](../12-evaluation/README.md)