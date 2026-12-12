#!/usr/bin/env python3
"""Publish one day's flashcards into the reading repo.

One calendar day = one lesson chunk. The first commit is the core card
(the thing to read). Later commits that same day are extra drills on
that same chunk: another example, another failure, another way to say it.
They do not advance the lesson.

The number of commits varies by day on purpose (1, then 14, then 38, ...).
"""

from __future__ import annotations

import argparse
import os
import subprocess
from datetime import date, datetime
from pathlib import Path

from curriculum import CURRICULUM, SCHEDULE, START

AUTHOR_NAME = "wvlt"
AUTHOR_EMAIL = "amir.charkhi@outlook.com"

SCENARIOS = [
    ("multiply", "The user asks what 48729 * 3817 is. The true product is 185998593. Without help, the model invents a different number each time."),
    ("two-cities", "The user asks for the weather in Perth and in Tokyo. Llama often requests one city, then the other. Claude may request both at once."),
    ("percent", "Customer 42 (Alice) has an order total of 250. The user asks for 15 percent of that total. 15 percent of 250 is 37.50."),
    ("compare", "Customer 42 spent 250 and customer 7 (Bob) spent 80. The user asks how much more 42 spent. The gap is 170."),
    ("unknown-customer", "The user asks for the order total of customer 999. That id is not in the table. A strict tool raises; a safe tool returns an error string."),
    ("memory", "Turn 1: 'My name is Sam.' Turn 3: 'What is my name?' The model only knows the name if your code resends the earlier messages."),
    ("vague-tool", "Two tools are both described as 'Does stuff with two numbers.' One adds, one multiplies. The model picks the adder and the product is wrong."),
    ("big-dump", "A tool returns all 400 orders (about 31,000 input tokens). A narrow tool returns one total (about 800 tokens) and the model stops mis-adding."),
    ("truncated", "max_tokens is tiny. finish_reason is 'length' and the sentence stops mid-word. There are no tool_calls."),
    ("eval-case", "Your eval suite asks '15 percent of customer 42' and requires the answer to contain 37.50. The agent returns a confident paragraph with no number."),
]


def chunk_for(day_index: int) -> tuple[dict, str, int]:
    n = len(CURRICULUM)
    if day_index < n:
        return CURRICULUM[day_index], "learn", day_index + 1
    review_index = (day_index - n) % n
    return CURRICULUM[review_index], "review", review_index + 1


def _facts(chunk: dict) -> list[str]:
    return list(chunk["facts"])


def _mistakes(chunk: dict) -> list[str]:
    return list(chunk["mistakes"])


def _checks(chunk: dict) -> list[tuple[str, str]]:
    return list(chunk["checks"])


def _pick(items: list, i: int, fallback: str) -> str:
    if not items:
        return fallback
    return items[i % len(items)]


def lenses(chunk: dict) -> list[tuple[str, str, str]]:
    """Return (slug, angle name, body) for up to 40 distinct drills."""
    sentence = chunk["sentence"]
    title = chunk["title"]
    facts = _facts(chunk)
    mistakes = _mistakes(chunk)
    checks = _checks(chunk)
    out: list[tuple[str, str, str]] = []

    def add(slug: str, angle: str, body: str) -> None:
        out.append((slug, angle, body.strip() + "\n"))

    add(
        "01-core",
        "core",
        f"""## Front
{chunk['front']}

## Back
{chunk['back']}

## Say it
{sentence}

## In the notebook
{chunk['notebook']}
""",
    )
    add("02-one-sentence", "one sentence", f"## Front\nSay today's idea in one sentence.\n\n## Back\n{sentence}\n")
    add("03-analogy", "analogy", f"## Front\nWhat everyday picture matches this?\n\n## Back\n{chunk['analogy']}\n")
    add(
        "04-teach",
        "teach a teammate",
        f"""## Front
You have 45 seconds with a teammate who missed Video {chunk['video']}. What do you say?

## Back
{sentence}

Then one concrete hook: {facts[0]}
""",
    )
    for i, fact in enumerate(facts, start=1):
        add(f"{4+i:02d}-fact-{i}", f"facet {i}", f"## Front\nA precise facet of **{title}**.\n\n## Back\n{fact}\n")
    base = 5 + len(facts)
    for i, mistake in enumerate(mistakes, start=1):
        add(
            f"{base+i-1:02d}-mistake-{i}",
            f"failure {i}",
            f"## Front\nWhat breaks if you ignore **{title}**?\n\n## Back\n{mistake}\n",
        )
    base = 5 + len(facts) + len(mistakes)
    for i, (q, a) in enumerate(checks, start=1):
        add(
            f"{base+i-1:02d}-check-{i}",
            f"check yourself {i}",
            f"## Front\n{q}\n\n## Back\n{a}\n",
        )
    add("20-code", "code shape", f"## Front\nWhat does the code look like?\n\n## Back\n```python\n{chunk['code'].rstrip()}\n```\n")
    add("21-cost", "cost", f"## Front\nWhat does this cost, in tokens or calls?\n\n## Back\n{chunk['cost']}\n")
    add("22-models", "model difference", f"## Front\nDoes Llama 3.3 and Claude Haiku behave the same here?\n\n## Back\n{chunk['models']}\n")
    add("23-anatomy", "where it sits", f"## Front\nWhich part of the agent picture is this?\n\n## Back\n{chunk['anatomy']}\n")
    add("24-not-yet", "deliberately later", f"## Front\nWhat is this video *not* teaching yet?\n\n## Back\n{chunk['later']}\n")
    add(
        "25-spoken",
        "say it out loud",
        f"## Front\nClose the notebook and say the idea aloud.\n\n## Back\n{sentence} The picture to keep: {chunk['analogy']}\n",
    )
    add(
        "26-wrong-model",
        "wrong picture vs right picture",
        f"## Front\nWhat do people picture instead?\n\n## Back\nWrong: {chunk['wrong']}\n\nRight: {sentence}\n",
    )
    q0, a0 = checks[0]
    add(
        "27-predict-first",
        "predict first",
        f"## Front\nPredict before you run anything.\n\n{q0}\n\n## Back\n{a0}\n",
    )
    add("28-interview", "interview answer", f"## Front\nInterview prompt: explain **{title}** without slides.\n\n## Back\n{sentence} Detail worth adding: {facts[min(1, len(facts)-1)]}\n")
    add(
        "29-checklist",
        "checklist",
        "## Front\nBefore you trust this part of the agent, check:\n\n## Back\n"
        + "\n".join(f"- {fact}" for fact in facts[:4])
        + "\n",
    )
    add(
        "30-friend",
        "explain without jargon",
        f"## Front\nExplain it to someone who does not write Python.\n\n## Back\n{chunk['analogy']} In one line: {sentence}\n",
    )
    add("31-trace", "what a trace would show", f"## Front\nIf MLflow were recording this, which span would you open first?\n\n## Back\n{chunk['trace']}\n")
    add("32-eval", "how you would test it", f"## Front\nOne eval case that would catch a regression.\n\n## Back\n{chunk['eval_case']}\n")
    add("33-ship", "before you ship", f"## Front\nWhat would you refuse to deploy?\n\n## Back\n{chunk['ship']}\n")
    add("34-edge", "edge case", f"## Front\nName an edge case.\n\n## Back\n{mistakes[-1]}\n")
    add("35-memory-hook", "memory hook", f"## Front\nOne hook so you remember this tomorrow.\n\n## Back\n{chunk['hook']}\n")
    add(
        "36-chatbot-contrast",
        "chatbot vs agent",
        f"## Front\nWhat can a chatbot do here, and what needs the agent pieces?\n\n## Back\n{chunk['chatbot']}\n",
    )
    add(
        "37-draw-it",
        "draw it in words",
        f"## Front\nDescribe the boxes and arrows.\n\n## Back\n{chunk['draw']}\n",
    )
    add(
        "38-notebook-steps",
        "three notebook steps",
        f"## Front\nWhich three steps do you run?\n\n## Back\n{chunk['notebook']}\n",
    )
    # Scenario drills reuse the series' running stories, each tied back to today's sentence.
    for i, (slug, setup) in enumerate(SCENARIOS, start=1):
        mistake = _pick(mistakes, i, sentence)
        add(
            f"{38+i:02d}-scenario-{slug}",
            f"scenario: {slug}",
            f"""## Front
Apply **{title}** to this situation.

{setup}

## Back
Today's rule: {sentence}

If you skip it: {mistake}
""",
        )
    # Extra fact framings so a 38-commit day never repeats a slug.
    frames = [
        ("why-it-matters", "Why does this matter before the next video?", f"Because the next step assumes it. {chunk['later']} Until then: {sentence}"),
        ("symptom", "What symptom do you see when this is wrong?", _pick(mistakes, 0, sentence)),
        ("first-place", "First place you look when the answer feels off.", chunk["trace"]),
        ("cost-again", "Is the expensive part the model, the tool, or the loop?", chunk["cost"]),
        ("who", "Who acts: the model, or your code?", chunk["who"]),
    ]
    for slug, angle, body in frames:
        add(f"5{slug[:12]}", angle, f"## Front\n{angle}\n\n## Back\n{body}\n")
    return out


def card_markdown(chunk: dict, mode: str, path_no: int, angle: str, body: str, index: int, total: int) -> str:
    kind = "Core card - read this one" if index == 1 else f"Optional drill {index} of {total} on the same lesson"
    review = ""
    if mode == "review":
        review = "\n**Pass:** review. Same lesson as an earlier day, not a new step on the path.\n"
    return f"""# {chunk['title']}

**Video {chunk['video']} - {chunk['video_title']}**
**Lesson {path_no} of {len(CURRICULUM)}** · {kind}
**Angle:** {angle}
{review}
{body}"""


def commit(dest: Path, paths: list[str], message: str) -> None:
    subprocess.check_call(["git", "add", "--", *paths], cwd=dest)
    env = os.environ.copy()
    env.update(
        {
            "GIT_AUTHOR_NAME": AUTHOR_NAME,
            "GIT_AUTHOR_EMAIL": AUTHOR_EMAIL,
            "GIT_COMMITTER_NAME": AUTHOR_NAME,
            "GIT_COMMITTER_EMAIL": AUTHOR_EMAIL,
        }
    )
    subprocess.check_call(["git", "commit", "-m", message], cwd=dest, env=env)


def ensure_reader_files(dest: Path) -> None:
    readme = dest / "README.md"
    if readme.exists():
        return
    readme.write_text(
        """# Agentic AI flashcards

Daily reading cards for the [Agentic AI Hello World](https://github.com/wvlt/agentic-ai-hello-world) course.

No build. Open the latest folder in [`days/`](days/) and read **`01-core.md`**. That is the lesson.

Any other file in that folder is an extra drill on the **same** lesson (another example, a failure, a check-yourself). They are not the next lesson. The path moves forward one chunk per calendar day.

The course repo generates these cards. This repo only stores them.
""",
        encoding="utf-8",
    )
    workflow = dest / ".github" / "workflows" / "daily-flashcards.yml"
    workflow.parent.mkdir(parents=True, exist_ok=True)
    workflow.write_text(
        """name: Daily flashcards

on:
  schedule:
    # 08:00 in Asia/Singapore (UTC+8)
    - cron: "0 0 * * *"
  workflow_dispatch:

permissions:
  contents: write

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout flashcards
        uses: actions/checkout@v4
        with:
          path: dest

      - name: Checkout course (generator + curriculum)
        uses: actions/checkout@v4
        with:
          repository: wvlt/agentic-ai-hello-world
          ref: main
          path: course
          persist-credentials: false

      - name: Publish today's lesson
        working-directory: dest
        env:
          GIT_AUTHOR_NAME: wvlt
          GIT_AUTHOR_EMAIL: amir.charkhi@outlook.com
          GIT_COMMITTER_NAME: wvlt
          GIT_COMMITTER_EMAIL: amir.charkhi@outlook.com
        run: |
          DATE=$(TZ=Asia/Singapore date +%F)
          python3 ../course/flashcards/publish.py --dest . --date "$DATE"

      - name: Push
        working-directory: dest
        run: git push origin HEAD:main
""",
        encoding="utf-8",
    )
    commit(dest, ["README.md", ".github/workflows/daily-flashcards.yml"], "Add a pointer for how to read the daily cards")


def publish(dest: Path, on: date) -> int:
    if not (dest / ".git").exists():
        raise SystemExit(f"{dest} is not a git checkout")
    day_index = (on - START).days
    if day_index < 0:
        print(f"{on} is before {START}; nothing to publish")
        return 0
    folder = dest / "days" / on.isoformat()
    if (folder / "01-core.md").exists():
        print(f"{on} already published")
        return 0

    ensure_reader_files(dest)
    chunk, mode, path_no = chunk_for(day_index)
    count = SCHEDULE[day_index % len(SCHEDULE)]
    made = lenses(chunk)
    # Unique slugs, core first, cap at today's count.
    seen = set()
    chosen = []
    for slug, angle, body in made:
        if slug in seen:
            continue
        seen.add(slug)
        chosen.append((slug, angle, body))
        if len(chosen) >= count:
            break
    if len(chosen) < count:
        raise SystemExit(f"only {len(chosen)} distinct drills available, schedule asked for {count}")

    folder.mkdir(parents=True, exist_ok=True)
    total = len(chosen)
    label = "review" if mode == "review" else "learn"
    for i, (slug, angle, body) in enumerate(chosen, start=1):
        # Force the core file name so readers can always open 01-core.md.
        name = "01-core.md" if i == 1 else f"{i:02d}-{slug.split('-', 1)[-1]}.md"
        path = folder / name
        path.write_text(
            card_markdown(chunk, mode, path_no, angle, body, i, total),
            encoding="utf-8",
        )
        rel = path.relative_to(dest).as_posix()
        message = f"Day {on.isoformat()} · V{chunk['video']} {chunk['title']} · {angle}"
        if i == 1:
            today = dest / "TODAY.md"
            today.write_text(
                f"""# Today ({on.isoformat()})

**{label.title()}** · lesson {path_no} of {len(CURRICULUM)}

[{chunk['title']}](days/{on.isoformat()}/01-core.md)

Video {chunk['video']} - {chunk['video_title']}

{chunk['sentence']}

Extra files in `days/{on.isoformat()}/` are more ways to look at this same lesson ({total - 1} drills). Tomorrow moves to the next chunk.
""",
                encoding="utf-8",
            )
            commit(dest, [rel, "TODAY.md"], message)
        else:
            commit(dest, [rel], message)
        print("committed", message)
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, required=True)
    parser.add_argument("--date", default="", help="YYYY-MM-DD (default: today)")
    args = parser.parse_args()
    on = datetime.strptime(args.date, "%Y-%m-%d").date() if args.date else date.today()
    n = publish(args.dest.resolve(), on)
    print(f"published {n} card(s) for {on}")


if __name__ == "__main__":
    main()
