# Video 13 - Cheatsheet

## The one idea
**Shipping is the same agent behind an API** - frameworks package the loop; deploy adds eval + tracing + guardrails.

## The loop (still the center)
```python
for step in range(1, max_steps + 1):
    response = client.chat.completions.create(...)
    if not msg.tool_calls:
        return msg.content
    # run tools, append messages, loop
```

## What frameworks add (conceptual)

| Hand-rolled | Framework extras |
| --- | --- |
| `messages` list | typed **state**, graph **nodes/edges** |
| `run_agent()` | **Runner** / compiled graph |
| your deploy script | **register endpoint** helpers, UC tool wiring |

Pick a framework when **team scale or repetition** demands it - not before you can read a trace.

## Deploy sketch
```python
import pandas as pd

def predict(model_input: pd.DataFrame) -> pd.DataFrame:
  # model_input columns: e.g. question (str)
  questions = model_input["question"].tolist()
  answers = [run_agent(q) for q in questions]
  return pd.DataFrame({"answer": answers})
```

Register with Model Serving when your workspace allows - contract is **DataFrame in/out**.

## Pre-ship checklist
- [ ] **Tracing** on (Video 10)
- [ ] **Eval suite** green on representative questions (Video 12)
- [ ] **Read-only** tools; no surprise writes (Videos 09, 11)
- [ ] **`max_steps`** and token/cost caps (Video 09)
- [ ] **Content-safety** / gateway filters for production traffic
- [ ] Document **model name**, **tool list**, and **ownership**

## Multi-agent (preview only)
| Pattern | Role |
| --- | --- |
| Router | Pick which agent handles the question |
| Supervisor | Plan and delegate to workers |
| Hand-off | Pass messages/state to the next agent |

Part 2 builds these in code. Each worker is still a Video 08 loop.

## Cost reminder
- **Per call:** tokens x price (Video 08 `PRICE_PER_1M` example)
- **Serving:** idle capacity + per-request compute
- Estimate **daily traffic** before sharing a URL

## Course complete
You can: chatbot vs agent, loop, seatbelts, trace, eval, UC data, deploy sketch. Next: [course-map Part 2](../course-map.md#deliberately-left-out-part-2---production-agents).