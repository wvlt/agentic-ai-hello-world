# Video 11 - Exercises (about 15 minutes)

Do these in your copy of `notebooks/11-real-data`, below the last cell. **Predict first** every time.

Solutions: `notebooks/11-real-data-solutions` (try first!).

---

## Exercise 1 - month filter edge case (4 min)
Add validation to `query_orders`: if `month` is provided but not `YYYY-MM`, return `"error: month must be YYYY-MM"`.

**Predict first:** what happens if the model passes `month="March"`?

## Exercise 2 - search_docs minimum score (4 min)
Change `search_docs` so it returns `"no matching docs"` when no keyword score is above zero.

**Predict first:** for query `"zzzznotaword"`, does the agent still cite a refund policy?

## Exercise 3 - grounded answer check (4 min)
Add a system line: "If policy text is needed, you must call search_docs before answering."

Run: "Can customer 42 cancel a shipped order?" **Predict first:** does the model call `search_docs` without the extra line?

## Exercise 4 - narrow tool design (3 min)
Sketch (in a markdown cell) a third read-only tool `order_count_by_status(customer_id, month)` that returns counts only - no row dump.

**Then think:** when is a summary tool better than returning raw rows?

## Bonus - swap to Spark (optional)
In a comment block, write the `spark.sql` you would run behind `query_orders` for `catalog.schema.orders` with the same filters. Do not execute unless the table exists in your workspace.