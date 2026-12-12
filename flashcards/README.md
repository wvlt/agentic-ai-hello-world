# Daily flashcards

This folder is the generator. The cards themselves are published to [wvlt/agentic-ai-flashcards](https://github.com/wvlt/agentic-ai-flashcards), which has no build: open a day folder and read `01-core.md`.

One calendar day advances **one** lesson in `curriculum.py`. `SCHEDULE` decides how many commits that day gets. Commit 1 is the core card. The rest are other angles on that same lesson (another example, a failure, a check), so the path does not skip ahead on a heavy day.

After the last lesson, later days are labeled **review** and walk the same path again from the start.

The flashcard repo runs `.github/workflows/daily-flashcards.yml` at 08:00 Asia/Singapore. It checks out this repo and runs `publish.py`. Commits are authored as `wvlt <amir.charkhi@outlook.com>` so they show on the GitHub contribution graph.
