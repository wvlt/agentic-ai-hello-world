# Video 10 - Quiz

Five questions. Answer first, then click to reveal.

---

**1. What is a trace, in one sentence?**

<details><summary>Answer</summary>

A **tree of spans** recording one agent run - typically an AGENT parent with LLM and TOOL children, each with inputs, outputs, and timing.
</details>

---

**2. What does `mlflow.openai.autolog()` do?**

<details><summary>Answer</summary>

It automatically creates an **LLM span** for every OpenAI-compatible `chat.completions.create` call - no manual wrap needed for those calls.
</details>

---

**3. Why decorate tools with `@mlflow.trace(span_type="TOOL")` if autolog is on?**

<details><summary>Answer</summary>

Autolog covers **model** calls. Your Python tools only appear if you decorate them (or instrument them yourself). Without TOOL spans you see the request but not the function's return value as a first-class span.
</details>

---

**4. A wrong final answer - where do you look first in the trace?**

<details><summary>Answer</summary>

The **TOOL spans** - check arguments and return values. Then the LLM spans that decided which tool to call. The model usually trusts tool results completely.
</details>

---

**5. Does tracing replace Video 09 guardrails?**

<details><summary>Answer</summary>

**No.** Tracing is a camera: it records what happened. Guardrails are seatbelts: they stop bad runs. Use both - traces to debug and to verify seatbelts fired.
</details>

---

**Score 4-5:** ready for Video 11. **Score 0-3:** rewatch 1:45-6:30 (autolog, decorators, debug).
