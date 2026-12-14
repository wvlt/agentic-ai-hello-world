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
import shutil
import subprocess
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

from curriculum import CURRICULUM, SCHEDULE, START
from graphic import render_card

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


def card_markdown(chunk: dict, mode: str, path_no: int, angle: str, body: str, index: int, total: int, image_name: str) -> str:
    kind = "Core card - read this one" if index == 1 else f"Optional drill {index} of {total} on the same lesson"
    review = ""
    if mode == "review":
        review = "\n**Pass:** review. Same lesson as an earlier day, not a new step on the path.\n"
    return f"""# {chunk['title']}

![{chunk['title']}]({image_name})

**Video {chunk['video']} - {chunk['video_title']}**
**Lesson {path_no} of {len(CURRICULUM)}** · {kind}
**Angle:** {angle}
{review}
Read the diagram first, then the note under it.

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


READER_README = """# Agentic AI flashcards

Daily reading cards for the [Agentic AI Hello World](https://github.com/wvlt/agentic-ai-hello-world) course.

No build. Open the latest folder in [`days/`](days/) and read **`01-core.md`**. The diagram is **`01-core.svg`** beside it, and the note shows that picture at the top. Read the picture first, then the words.

Any other file in that folder is an extra drill on the **same** lesson (another example, a failure, a check-yourself). Each drill has its own diagram. They are not the next lesson. The path moves forward one chunk per calendar day.

The course repo generates these cards. This repo only stores them. The daily job publishes the next day's markdown and diagram at 7:47, 9:17, and 12:17 Asia/Singapore. A run that starts late still fills any day it missed.

## On your phone

The morning picture is always [today.png](today.png). That address does not change. On an iPhone, make a Shortcut that runs at 9:30am, gets that image, and saves it to a Photos album named Flashcards. Turn off Ask Before Running. 9:30 is after the backup run, so a delayed 7:47am job still makes the picture.
"""

READER_WORKFLOW = """name: Daily flashcards

on:
  schedule:
    # Minute 47 and 17, not :00. GitHub drops the top of the hour, and midnight UTC is the busiest minute on the service.
    - cron: "47 7 * * *"
      timezone: Asia/Singapore
    - cron: "17 9 * * *"
      timezone: Asia/Singapore
    - cron: "17 12 * * *"
      timezone: Asia/Singapore
  workflow_dispatch:

concurrency:
  group: daily-flashcards
  cancel-in-progress: false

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

      - name: Install SVG renderer
        run: sudo apt-get update && sudo apt-get install -y librsvg2-bin

      - name: Publish today's lesson and diagram SVG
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
"""


def ensure_reader_files(dest: Path) -> None:
    readme = dest / "README.md"
    workflow = dest / ".github" / "workflows" / "daily-flashcards.yml"
    readme_existed = readme.exists()
    changed: list[str] = []
    readme_text = readme.read_text(encoding="utf-8") if readme_existed else ""
    if "7:47" not in readme_text:
        readme.write_text(READER_README, encoding="utf-8")
        changed.append("README.md")
    workflow_text = workflow.read_text(encoding="utf-8") if workflow.exists() else ""
    if "Asia/Singapore" not in workflow_text or "librsvg" not in workflow_text:
        workflow.parent.mkdir(parents=True, exist_ok=True)
        workflow.write_text(READER_WORKFLOW, encoding="utf-8")
        changed.append(".github/workflows/daily-flashcards.yml")
    if not changed:
        return
    if not readme_existed:
        message = "Add a pointer for how to read the daily cards"
    elif any(path.endswith(".yml") for path in changed):
        message = "Run the daily cards off the crowded top of the hour"
    else:
        message = "Add a fixed phone image for each morning"
    commit(dest, changed, message)


def _choose(chunk: dict, count: int) -> list[tuple[str, str, str]]:
    seen = set()
    chosen = []
    for slug, angle, body in lenses(chunk):
        if slug in seen:
            continue
        seen.add(slug)
        chosen.append((slug, angle, body))
        if len(chosen) >= count:
            break
    if len(chosen) < count:
        raise SystemExit(f"only {len(chosen)} distinct drills available, schedule asked for {count}")
    return chosen


def _card_name(index: int, slug: str) -> str:
    if index == 1:
        return "01-core.md"
    return f"{index:02d}-{slug.split('-', 1)[-1]}.md"


def _today_text(on: date, chunk: dict, label: str, path_no: int, total: int) -> str:
    if total == 1:
        extra = "No extra drills today. Tomorrow moves to the next chunk."
    else:
        extra = (
            f"Extra files in `days/{on.isoformat()}/` are more ways to look at this same lesson "
            f"({total - 1} drills), each with its own diagram. Tomorrow moves to the next chunk."
        )
    return f"""# Today ({on.isoformat()})

**{label.title()}** · lesson {path_no} of {len(CURRICULUM)}

![{chunk['title']}](days/{on.isoformat()}/01-core.svg)

[{chunk['title']}](days/{on.isoformat()}/01-core.md)

Video {chunk['video']} - {chunk['video_title']}

{chunk['sentence']}

Read the diagram first, then the note. {extra}
"""


def write_today_png(svg_path: Path, png_path: Path) -> bool:
    """Render the core diagram to a phone-sized PNG at a stable path."""
    png_path.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("rsvg-convert"):
        subprocess.check_call(
            ["rsvg-convert", "-w", "1920", str(svg_path), "-o", str(png_path)],
            timeout=60,
        )
        return png_path.exists()
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not Path(chrome).exists():
        found = shutil.which("google-chrome") or shutil.which("chromium") or ""
        chrome = found
    if not chrome:
        print("warning: no SVG renderer, skipped today.png")
        return False
    html_path = Path(tempfile.gettempdir()) / "flashcard-shot.html"
    html_path.write_text(
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        "<style>html,body{margin:0;background:#fff}img{display:block;width:960px;height:560px}</style>"
        f"</head><body><img src='{svg_path.resolve().as_uri()}'></body></html>",
        encoding="utf-8",
    )
    subprocess.check_call(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=960,560",
            f"--screenshot={png_path}",
            html_path.as_uri(),
        ],
        timeout=60,
    )
    return png_path.exists()


def _write_pair(dest: Path, folder: Path, chunk: dict, mode: str, path_no: int, index: int, total: int, slug: str, angle: str, body: str) -> list[str]:
    name = _card_name(index, slug)
    image = name[:-3] + ".svg"
    (folder / image).write_text(render_card(chunk, angle, body), encoding="utf-8")
    (folder / name).write_text(
        card_markdown(chunk, mode, path_no, angle, body, index, total, image),
        encoding="utf-8",
    )
    return [
        (folder / name).relative_to(dest).as_posix(),
        (folder / image).relative_to(dest).as_posix(),
    ]


def publish(dest: Path, on: date) -> int:
    if not (dest / ".git").exists():
        raise SystemExit(f"{dest} is not a git checkout")
    day_index = (on - START).days
    if day_index < 0:
        print(f"{on} is before {START}; nothing to publish")
        return 0

    ensure_reader_files(dest)
    folder = dest / "days" / on.isoformat()
    chunk, mode, path_no = chunk_for(day_index)
    count = SCHEDULE[day_index % len(SCHEDULE)]
    chosen = _choose(chunk, count)
    total = len(chosen)
    label = "review" if mode == "review" else "learn"
    core_md = folder / "01-core.md"
    core_svg = folder / "01-core.svg"
    backfill = core_md.exists()
    already = backfill and core_svg.exists() and "01-core.svg" in core_md.read_text(encoding="utf-8")
    if already:
        png = dest / "today.png"
        if not png.exists() and write_today_png(core_svg, png):
            commit(dest, ["today.png"], f"Day {on.isoformat()} · phone image")
            print("committed phone image")
            return 1
        print(f"{on} already published")
        return 0

    folder.mkdir(parents=True, exist_ok=True)
    written = 0
    for i, (slug, angle, body) in enumerate(chosen, start=1):
        name = _card_name(i, slug)
        md_path = folder / name
        # A day that already has notes only gains the missing diagrams.
        # It does not add a second lesson.
        if backfill and not md_path.exists():
            continue
        rels = _write_pair(dest, folder, chunk, mode, path_no, i, total, slug, angle, body)
        message = f"Day {on.isoformat()} · V{chunk['video']} {chunk['title']} · {angle}"
        if i == 1:
            today = dest / "TODAY.md"
            today.write_text(_today_text(on, chunk, label, path_no, total), encoding="utf-8")
            rels.append("TODAY.md")
            png = dest / "today.png"
            if write_today_png(folder / "01-core.svg", png):
                rels.append("today.png")
        commit(dest, rels, message)
        print("committed", message)
        written += 1
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, required=True)
    parser.add_argument("--date", default="", help="YYYY-MM-DD (default: today)")
    args = parser.parse_args()
    on = datetime.strptime(args.date, "%Y-%m-%d").date() if args.date else date.today()
    dest = args.dest.resolve()
    # A late or dropped morning run still fills every missing day up to today.
    total = 0
    day = START
    while day <= on:
        total += publish(dest, day)
        day += timedelta(days=1)
    print(f"published {total} card(s) through {on.isoformat()}")


if __name__ == "__main__":
    main()
