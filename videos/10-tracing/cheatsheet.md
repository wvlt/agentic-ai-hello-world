# Video 10 - Cheatsheet

## The one idea
**You can't improve what you can't see.** Trace every agent run.

## Turn it on
```python
import mlflow
mlflow.openai.autolog()   # every chat.completions.create -> LLM span
```

## Decorate your code
```python
@mlflow.trace(span_type="TOOL")
def get_order_total(customer_id: int):
    ...

@mlflow.trace(span_type="AGENT")
def run_agent(question, max_steps=5):
    ...
```

## Span types you will see

| Type | Who creates it | Meaning |
| --- | --- | --- |
| AGENT | `@mlflow.trace` on the loop | One whole run |
| LLM | `autolog` | One model call |
| TOOL | `@mlflow.trace` on a function | One tool execution |

## Read the last trace
```python
trace = mlflow.get_trace(mlflow.get_last_active_trace_id())
for span in trace.data.spans:
    seconds = (span.end_time_ns - span.start_time_ns) / 1e9
    print(f"{span.span_type:8} {span.name:24} {seconds:.2f}s")
```

## Debug checklist
1. Open AGENT span - how many children?
2. First LLM - which tool_calls?
3. TOOL span - args and return value correct?
4. Later LLM - did it trust a bad tool result?

## Remember
* Tracing records; guardrails (Video 09) prevent.
* Buggy tools show up clearly in TOOL spans - fix the tool.
* Token totals across LLM spans = cost of the run.
