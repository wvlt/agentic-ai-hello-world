# Daily flashcards

This folder is the generator. The cards themselves are published to [wvlt/agentic-ai-flashcards](https://github.com/wvlt/agentic-ai-flashcards), which has no build. Open a day folder and read `01-core.md`. The diagram is `01-core.svg` next to it, and the note shows that picture at the top. Read the picture first, then the words.

One calendar day advances **one** lesson in `curriculum.py`. `SCHEDULE` decides how many commits that day gets. Commit 1 is the core card (markdown and diagram together). The rest are other angles on that same lesson (another example, a failure, a check), each with its own diagram, so the path does not skip ahead on a heavy day.

After the last lesson, later days are labeled **review** and walk the same path again from the start.

The flashcard repo runs `.github/workflows/daily-flashcards.yml` at 7:47, 9:17, and 12:17 Asia/Singapore. The extra times cover a slot GitHub drops. It checks out this repo and runs `publish.py`, which writes each card's markdown and diagram SVG in the same commit, plus a stable `today.png` for a phone Shortcut. A late run still publishes any day it missed. Commits are authored as `wvlt <amir.charkhi@outlook.com>` so they show on the GitHub contribution graph.
