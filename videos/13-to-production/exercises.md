# Video 13 - Exercises (about 15 minutes)

Do these in your copy of `notebooks/13-to-production`, below the last cell. **Predict first** every time.

Solutions: `notebooks/13-to-production-solutions` (try first!).

---

## Exercise 1 - Name what frameworks add (3 min)
Read the hand-rolled vs framework comparison in the notebook.

**Predict first:** which framework feature maps to your `messages` list? Which maps to `max_steps`?

**Then:** write one sentence: "LangGraph adds ___ on top of my loop."

## Exercise 2 - Shape the predict contract (4 min)
Look at `predict(model_input)` in the notebook.

**Predict first:** what columns must the input DataFrame have? What does the output row contain?

**Then:** call `predict` with a second question (customer 7). Confirm the output schema matches.

## Exercise 3 - Production checklist (4 min)
Go through the checklist markdown. For each item, point to the video that taught it.

| Checklist item | Taught in video # |
| --- | --- |
| Tracing on | |
| Eval suite green | |
| Read-only tools | |
| max_steps | |

**Then:** add one item you would require before letting *another team* call your endpoint.

## Exercise 4 - Multi-agent vocabulary (4 min)
Open `diagrams/03-multi-agent-preview.svg`.

**Predict first:** in one sentence each, what does a **router** do vs a **supervisor**?

**Then:** why does the diagram say every box is still a Video 08 loop?

## Bonus - Cost estimate (optional, 3 min)
Using the cost meter numbers, estimate cost for **1,000** questions per day if each needs 3 LLM calls and ~2,500 total tokens. Add a one-line note about idle endpoint cost.