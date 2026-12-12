# Video 11 - Cheatsheet

## The one idea
**Real agents read your data through narrow, read-only tools** - plus **retrieval as a tool** for docs.

## Simulate UC (notebook) vs production

| Notebook | Production |
| --- | --- |
| `ORDERS_ROWS` list / pandas | `catalog.schema.orders` in Unity Catalog |
| Python filter in `query_orders` | `spark.sql(...)` or **UC function** with same signature |
| `DOCS` dict + keyword search | Vector Search / Enterprise Search behind `search_docs` |

## query_orders (pattern)
```python
def query_orders(customer_id: int, month: str | None = None) -> list[dict]:
  rows = [r for r in ORDERS_ROWS if r["customer_id"] == customer_id]
  if month:
      rows = [r for r in rows if r["date"].startswith(month)]
  rows = [r for r in rows if r["status"] != "cancelled"]
  return rows  # small JSON list - not the whole table
```

## search_docs (pattern)
```python
def search_docs(query: str, top_k: int = 3) -> list[dict]:
  # score by keyword overlap, return title + snippet only
  ...
```

## Tool menu (read-only only)
```python
READ_TOOLS = {"query_orders": query_orders, "search_docs": search_docs}
WRITE_TOOLS = set()  # never auto-run update_order_status, run_sql, ...
```

## Safe dispatch (Video 09)
```python
def run_tool_safe(name, args, functions):
    if name in WRITE_TOOLS:
        return "error: write requires approval"
    try:
        result = functions[name](**args)
        return result if isinstance(result, str) else json.dumps(result)
    except Exception as e:
        return f"error: {e}"
```

## Agent loop (Video 08)
```python
for step in range(1, max_steps + 1):
    response = client.chat.completions.create(..., tools=TOOL_SPECS)
    msg = response.choices[0].message
    if not msg.tool_calls:
        return msg.content
    # append assistant + tool messages (Video 07 rules)
```

## Context engineering checklist

| Do | Avoid |
| --- | --- |
| Parameterized read tools | `run_sql(model_string)` |
| Top-k doc snippets | Whole knowledge base in system prompt |
| Aggregates in Python/SQL | Dump all rows for the model to sum |
| Allow-list + write gate | Any tool the model invents |

## Remember
* Fake dicts taught the loop; **tables + docs** teach the boundary.
* **Cost meter:** measure tool result size (Video 07, 10 traces).
* Video 12: **evaluate** before you ship.