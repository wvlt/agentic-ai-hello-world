# Video 11 - Quiz

Five questions. Answer first, then click to reveal.

---

**1. Why replace fake dicts with table-backed tools?**

<details><summary>Answer</summary>

Production data lives in **governed stores** (Unity Catalog tables) with permissions and lineage. Tools give the model a **controlled read path** without exposing raw SQL or the full warehouse.
</details>

---

**2. What should `query_orders` do that `SELECT * FROM orders` does not?**

<details><summary>Answer</summary>

Apply **fixed, narrow filters** (customer, month, status rules) in code, return **only matching rows or aggregates**, and stay **read-only**. The model must not supply arbitrary SQL.
</details>

---

**3. Why is `search_docs(query)` better than pasting all docs into the system prompt?**

<details><summary>Answer</summary>

**Retrieval as a tool** fetches only **top relevant snippets** when needed - smaller context, fresher content, and the same agent loop as other tools (Video 07 context engineering).
</details>

---

**4. What goes wrong if you expose `run_sql(query)` to the model?**

<details><summary>Answer</summary>

The model can issue **broad or destructive** statements (full scans, `DROP`, updates). SQL must run behind **allow-listed, parameterized tools** - never from free-form model text.
</details>

---

**5. In the dump-vs-narrow demo, what two problems did the big dump cause?**

<details><summary>Answer</summary>

**Cost:** vastly more input tokens (~31k vs ~900 in our demo). **Correctness:** the model may **mis-sum or miss rows** when asked to aggregate huge payloads (Video 07). Narrow tools return exact, small results.
</details>

---

**Score 4-5:** ready for Video 12. **Score 0-3:** rewatch 2:15-9:15 (table tool, search_docs, token contrast).