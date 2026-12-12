# Video 12 - Quiz

Five questions. Answer first, then click to reveal.

---

**1. Why is a live demo a poor substitute for an eval suite?**

<details><summary>Answer</summary>

A demo shows **one rehearsed path**. It does not score **many fixed cases** after every change, so you cannot tell if you improved overall or just got lucky on stage.
</details>

---

**2. What does `must_include` check?**

<details><summary>Answer</summary>

Each string in `must_include` must appear in the agent's **final answer** (usually case-insensitive). It is a simple substring check - good for numbers, names, and key phrases you expect in a correct reply.
</details>

---

**3. You fixed a prompt and case 05 passes - what should you do next?**

<details><summary>Answer</summary>

Re-run the **entire suite**. Local fixes can **regress** other cases. The pass rate on all N cases is the score that matters.
</details>

---

**4. When might an LLM-as-judge help, compared to keyword checks?**

<details><summary>Answer</summary>

When the rubric is **subjective or free-text** and keywords are brittle - e.g. tone, completeness, or multi-sentence explanations. Judges cost extra calls and can be inconsistent; keyword checks stay the **beginner default** for factual tool agents.
</details>

---

**5. What is wrong with tuning until your 10-question suite is 100%?**

<details><summary>Answer</summary>

You may **overfit** those ten questions. The suite is for **regression during development**; you still need **held-out** questions you do not optimize against to estimate real-world behavior.
</details>

---

**Score 4-5:** ready for Video 13. **Score 0-3:** rewatch 1:45-8:00 (EVAL_SET, run_eval, fix loop).