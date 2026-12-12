# Video 13 - Quiz

Five questions. Answer first, then click to reveal.

---

**1. What is the relationship between your Video 08 loop and an agent framework?**

<details><summary>Answer</summary>

Frameworks **wrap the same loop** (LLM call, tool dispatch, repeat until done). They add structure - state graphs, runners, deploy helpers - they do not replace the underlying pattern.
</details>

---

**2. What shape does Mosaic AI / Model Serving expect for a custom agent?**

<details><summary>Answer</summary>

A **`predict(model_input)`** function (or equivalent) that accepts a **pandas DataFrame** of inputs and returns a **pandas DataFrame** of outputs - your agent logic lives inside that wrapper.
</details>

---

**3. Name two items on the production checklist from this video.**

<details><summary>Answer</summary>

Any two of: **tracing on**, **eval suite green**, **read-only tools**, **`max_steps`**, **content-safety** mention / filters. (Seatbelts from earlier videos travel with the endpoint.)
</details>

---

**4. What are router, supervisor, and hand-off in this course?**

<details><summary>Answer</summary>

**Preview-only multi-agent patterns** for Part 2: routing intent to specialists, a supervisor delegating to worker agents, and passing state/messages so the next agent continues. **No multi-agent code** in Hello World.
</details>

---

**5. What could go wrong if you deploy without understanding the loop?**

<details><summary>Answer</summary>

You cannot debug when the framework mis-routes tools or loops too long; traces and eval scores become opaque. **Framework magic without the loop** makes production incidents hard to fix.
</details>

---

**Score 4-5:** series complete - revisit Part 2 topics in `course-map.md` when ready. **Score 0-3:** rewatch 1:50-8:50 (loop recap, predict stub, checklist).