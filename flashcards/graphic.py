"""One SVG flashcard per markdown card. ASCII text only, so it renders everywhere."""

from __future__ import annotations

WIDTH = 960
HEIGHT = 560


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def wrap(text: str, width: int, limit: int = 4) -> list[str]:
    text = text.replace("**", "").replace("`", "")
    words = text.replace("\n", " ").split()
    lines: list[str] = []
    cur = ""
    truncated = False
    for word in words:
        if len(word) > width:
            word = word[: width - 3] + "..."
        trial = word if not cur else cur + " " + word
        if len(trial) <= width:
            cur = trial
            continue
        if cur:
            lines.append(cur)
        if len(lines) == limit:
            truncated = True
            cur = ""
            break
        cur = word
    if cur and len(lines) < limit:
        lines.append(cur)
    if truncated and lines:
        tail = lines[-1]
        lines[-1] = (tail[: width - 3].rstrip() + "...") if len(tail) > width - 3 else tail + "..."
    return lines


def _front_back(body: str) -> tuple[str, str]:
    front, _, rest = body.partition("## Back")
    front = front.replace("## Front", "").strip()
    back = rest.strip()
    return front, back


def _kind(angle: str) -> str:
    name = angle.lower()
    if name in {"core", "draw it in words"}:
        return "diagram"
    if name == "checklist":
        return "list"
    if name.startswith("failure") or name in {"edge case", "before you ship"}:
        return "alert"
    if name == "wrong picture vs right picture":
        return "split"
    if name.startswith("check") or name in {"predict first", "interview answer"}:
        return "qa"
    if name in {"code shape"}:
        return "code"
    if name.startswith("scenario"):
        return "scene"
    return "callout"


# One picture per lesson title. Drills reuse these only for "core" and "draw it".
SPECS: dict[str, tuple] = {
    "An LLM is text in, text out": ("flow", ["You", "text", "LLM", "text", "you"]),
    "Chatbot versus agent": ("choice", "Which one?", "Chatbot", "One arrow in, one arrow out", "Agent", "Tool, result, then go again"),
    "Where the request goes": ("flow", ["Notebook", "workspace endpoint", "model", "reply"]),
    "system, user, assistant": ("stack", ["system", "user", "assistant"]),
    "Few-shot examples": ("stack", ["example user", "example assistant", "real user", "assistant waits"]),
    "Prompt injection, the preview": ("stack", ["system, no lock", "user message", "same context window"]),
    "choices and the message": ("flow", ["Response", "choices", "message", "content"]),
    "finish_reason": ("doors", [("stop", "a finished sentence"), ("length", "cut off"), ("tool_calls", "not done yet")]),
    "Tokens, usage, and temperature": ("choice", "Two different knobs", "Tokens", "prompt + completion", "Temperature", "a dial, not a fact"),
    "The model is stateless": ("choice", "Nothing is kept between calls", "Call 1", "the messages you sent", "Call 2", "those, plus the new one"),
    "Trimming and pinning": ("choice", "When the list gets long", "Old turns", "cut them", "Pinned fact", "the system card stays"),
    "Ask for JSON": ("flow", ["Model text", "json.loads", "dict"]),
    "Schemas and enums": ("stack", ["a form with tick boxes", "the model must tick one", "truth is a separate question"]),
    "The model never runs your code": ("flow", ["You", "model", "tool_call", "your function", "tool message", "model", "sentence"]),
    "Names and descriptions": ("choice", "What the model can see", "Hidden", "the function body", "On the menu", "name, when, parameters"),
    "The four rules": ("stack", ["1. assistant tool_calls", "2. matching tool_call ids", "3. results are strings", "4. answer every call"]),
    "Narrow tools, not dumps": ("bars", [("whole dump", 0.92), ("narrow tool", 0.22)]),
    "Keep going until the model is done": ("choice", "tool_calls?", "Yes", "run tools, then ask again", "No", "return the answer"),
    "max_steps and routing": ("choice", "Two different exits", "Happy path", "no tool_calls, final answer", "Safety cap", "hit max_steps, then stop"),
    "Errors as results": ("flow", ["tool fails", "error string", "model continues"]),
    "Repeats, budgets, and writes": ("doors", [("repeat", "same call again"), ("budget", "too many steps"), ("write refused", "not allowed")]),
    "A trace is a tree of spans": ("tree", "AGENT", ["LLM", "TOOL", "LLM", "TOOL", "LLM"]),
    "Debug from the TOOL span": ("flow", ["open AGENT", "read TOOL", "fix and re-run"]),
    "A narrow query over a table": ("flow", ["table", "narrow tool", "small result", "answer"]),
    "Retrieval is a tool": ("flow", ["question", "search", "two snippets", "cited answer"]),
    "A suite, not a demo": ("choice", "What you trust", "One demo", "can smile and still be wrong", "A suite", "a column of pass and fail"),
    "Fix, re-score, do not overfit": ("flow", ["suite", "failures", "fix", "suite again"]),
    "Frameworks wrap the same loop": ("tree", "your for-loop", ["state", "graph", "deploy helper"]),
    "An endpoint is a function with a checklist": ("flow", ["Notebook", "predict", "endpoint", "app"]),
}

PALETTE = [
    ("#EFF6FF", "#3B82F6"),
    ("#FFF1EE", "#FF3621"),
    ("#ECFDF5", "#10B981"),
    ("#FFFBEB", "#F59E0B"),
    ("#F5F3FF", "#8B5CF6"),
]


def _texts(x: int, y: int, lines: list[str], size: int, fill: str, anchor: str = "start", weight: str = "normal", gap: int | None = None) -> str:
    gap = gap or int(size * 1.35)
    weight_attr = ' font-weight="bold"' if weight == "bold" else ""
    rows = []
    for i, line in enumerate(lines):
        rows.append(
            f'<text x="{x}" y="{y + i * gap}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"{weight_attr}>{esc(line)}</text>'
        )
    return "\n".join(rows)


def _box(x, y, w, h, fill, stroke, rx=14) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>'


def _row(labels: list[str], y: int, h: int, x0: int, box_w: int, gap: int) -> str:
    parts = []
    x = x0
    for i, label in enumerate(labels):
        fill, stroke = PALETTE[i % len(PALETTE)]
        parts.append(_box(x, y, box_w, h, fill, stroke))
        chars = max(8, box_w // 11)
        lines = wrap(label, chars, 3)
        text_y = y + (h // 2 - (len(lines) - 1) * 11) 
        parts.append(_texts(x + box_w // 2, text_y, lines, 15, "#111827", anchor="middle", weight="bold", gap=22))
        if i < len(labels) - 1:
            mid = x + box_w + gap // 2
            ymid = y + h // 2
            parts.append(f'<line x1="{x + box_w + 4}" y1="{ymid}" x2="{x + box_w + gap - 4}" y2="{ymid}" stroke="#374151" stroke-width="2.5"/>')
            parts.append(_texts(mid, ymid - 10, ["->"], 13, "#111827", anchor="middle", weight="bold"))
        x += box_w + gap
    return "\n".join(parts)


def _flow_boxes(labels: list[str]) -> str:
    labels = labels[:7]
    if len(labels) <= 5:
        n = len(labels)
        margin = 36
        gap = 32
        usable = WIDTH - margin * 2
        box_w = (usable - gap * (n - 1)) // n
        return _row(labels, 196, 150, margin, box_w, gap)
    top, bot = labels[:4], labels[4:]
    gap = 24
    box_w = 196
    top_w = 4 * box_w + 3 * gap
    bot_w = len(bot) * box_w + (len(bot) - 1) * gap
    parts = [
        _row(top, 168, 108, (WIDTH - top_w) // 2, box_w, gap),
        _texts(WIDTH // 2, 300, ["then"], 13, "#6B7280", anchor="middle", weight="bold"),
        _row(bot, 316, 108, (WIDTH - bot_w) // 2, box_w, gap),
    ]
    return "\n".join(parts)


def _stack(labels: list[str]) -> str:
    labels = labels[:4]
    h = 52
    gap = 14
    y = 186
    parts = []
    for i, label in enumerate(labels):
        fill, stroke = PALETTE[i % len(PALETTE)]
        parts.append(_box(160, y, 640, h, fill, stroke, rx=12))
        parts.append(_texts(480, y + 36, wrap(label, 48, 1), 18, "#111827", anchor="middle", weight="bold"))
        if i < len(labels) - 1:
            parts.append(f'<line x1="480" y1="{y + h}" x2="480" y2="{y + h + gap}" stroke="#374151" stroke-width="2.5"/>')
        y += h + gap
    return "\n".join(parts)


def _doors(items: list[tuple[str, str]]) -> str:
    n = len(items[:3])
    gap = 24
    margin = 48
    box_w = (WIDTH - margin * 2 - gap * (n - 1)) // n
    y, h = 190, 200
    parts = []
    x = margin
    fills = [("#ECFDF5", "#10B981"), ("#FFFBEB", "#F59E0B"), ("#EFF6FF", "#3B82F6")]
    for i, (label, sub) in enumerate(items[:3]):
        fill, stroke = fills[i % 3]
        parts.append(_box(x, y, box_w, h, fill, stroke))
        parts.append(_texts(x + box_w // 2, y + 88, wrap(label, 16, 2), 22, "#111827", anchor="middle", weight="bold", gap=28))
        parts.append(_texts(x + box_w // 2, y + 150, wrap(sub, 22, 2), 14, "#374151", anchor="middle"))
        x += box_w + gap
    return "\n".join(parts)


def _bars(items: list[tuple[str, float]]) -> str:
    parts = []
    y = 200
    max_w = 640
    for i, (label, frac) in enumerate(items[:3]):
        fill, stroke = ("#FFFBEB", "#F59E0B") if i == 0 else ("#ECFDF5", "#10B981")
        parts.append(_texts(70, y + 22, [label], 16, "#111827", weight="bold"))
        parts.append(_box(70, y + 36, int(max_w * frac), 48, fill, stroke, rx=10))
        y += 110
    return "\n".join(parts)


def _tree(parent: str, children: list[str]) -> str:
    n = len(children[:5])
    gap = 16
    margin = 36
    box_w = (WIDTH - margin * 2 - gap * (n - 1)) // n
    parent_w = 280
    px = (WIDTH - parent_w) // 2
    py, ph = 168, 72
    cy, ch = 330, 96
    parts = [
        _box(px, py, parent_w, ph, "#FFF1EE", "#FF3621"),
        _texts(WIDTH // 2, py + 44, wrap(parent, 22, 1), 18, "#111827", anchor="middle", weight="bold"),
    ]
    x = margin
    for i, child in enumerate(children[:5]):
        fill, stroke = PALETTE[i % len(PALETTE)]
        parts.append(_box(x, cy, box_w, ch, fill, stroke))
        parts.append(_texts(x + box_w // 2, cy + 54, wrap(child, max(8, box_w // 11), 2), 14, "#111827", anchor="middle", weight="bold"))
        parts.append(f'<line x1="{WIDTH // 2}" y1="{py + ph}" x2="{x + box_w // 2}" y2="{cy}" stroke="#9CA3AF" stroke-width="2"/>')
        x += box_w + gap
    return "\n".join(parts)


def _choice(question: str, left_title: str, left: str, right_title: str, right: str) -> str:
    parts = [
        _box(300, 164, 360, 44, "#F9FAFB", "#E5E7EB", rx=22),
        _texts(480, 192, wrap(question, 32, 1), 16, "#111827", anchor="middle", weight="bold"),
        _box(48, 230, 420, 210, "#EFF6FF", "#3B82F6"),
        _texts(258, 274, wrap(left_title, 22, 1), 18, "#1D4ED8", anchor="middle", weight="bold"),
        _texts(72, 320, wrap(left, 32, 3), 16, "#111827"),
        _box(492, 230, 420, 210, "#ECFDF5", "#10B981"),
        _texts(702, 274, wrap(right_title, 22, 1), 18, "#047857", anchor="middle", weight="bold"),
        _texts(516, 320, wrap(right, 32, 3), 16, "#111827"),
    ]
    return "\n".join(parts)


def _lesson_picture(chunk: dict) -> str:
    spec = SPECS.get(chunk["title"])
    if not spec:
        return _flow_boxes(["You", "LLM", "Result"])
    kind = spec[0]
    if kind == "flow":
        return _flow_boxes(spec[1])
    if kind == "stack":
        return _stack(spec[1])
    if kind == "doors":
        return _doors(spec[1])
    if kind == "bars":
        return _bars(spec[1])
    if kind == "tree":
        return _tree(spec[1], spec[2])
    if kind == "choice":
        return _choice(spec[1], spec[2], spec[3], spec[4], spec[5])
    return _flow_boxes(["You", "LLM", "Result"])


def _alert(headline: str, detail: str) -> str:
    parts = [
        _box(70, 180, 820, 250, "#FEF2F2", "#EF4444", rx=18),
        _texts(480, 230, ["What breaks"], 14, "#B91C1C", anchor="middle", weight="bold"),
        _texts(110, 280, wrap(headline, 62, 3), 20, "#111827", weight="bold"),
        _texts(110, 370, wrap(detail, 70, 2), 15, "#7F1D1D"),
    ]
    return "\n".join(parts)


def _qa(front: str, back: str) -> str:
    parts = [
        _box(70, 170, 820, 130, "#FFFBEB", "#F59E0B"),
        _texts(94, 204, ["Question"], 13, "#92400E", weight="bold"),
        _texts(94, 236, wrap(front, 68, 2), 18, "#111827"),
        _box(70, 320, 820, 140, "#EFF6FF", "#3B82F6"),
        _texts(94, 354, ["Answer"], 13, "#1D4ED8", weight="bold"),
        _texts(94, 388, wrap(back, 68, 2), 18, "#111827"),
    ]
    return "\n".join(parts)


def _list(items: list[str]) -> str:
    parts = []
    y = 180
    colors = [("#EFF6FF", "#3B82F6"), ("#ECFDF5", "#10B981"), ("#FFFBEB", "#F59E0B")]
    for i, item in enumerate(items[:3]):
        fill, stroke = colors[i % 3]
        parts.append(_box(70, y, 820, 78, fill, stroke, rx=12))
        parts.append(_texts(94, y + 46, wrap(item, 78, 1), 16, "#111827"))
        y += 90
    return "\n".join(parts)


def _code(code: str) -> str:
    lines = []
    for line in code.splitlines():
        if not line.strip():
            continue
        lines.append(line if len(line) <= 100 else line[:97] + "...")
        if len(lines) == 8:
            break
    line_h = 22
    y = 188
    h = 36 + max(1, len(lines)) * line_h + 20
    parts = [_box(70, y, 820, h, "#111827", "#111827", rx=16)]
    parts.append(_texts(94, y + 32, lines or ["# see the markdown card"], 13, "#A7F3D0", gap=line_h))
    return "\n".join(parts)


def _split(left_title: str, left: str, right_title: str, right: str) -> str:
    parts = [
        _box(48, 176, 420, 280, "#FEF2F2", "#EF4444"),
        _texts(258, 220, [left_title], 16, "#B91C1C", anchor="middle", weight="bold"),
        _texts(72, 268, wrap(left, 34, 5), 15, "#111827"),
        _box(492, 176, 420, 280, "#ECFDF5", "#10B981"),
        _texts(702, 220, [right_title], 16, "#047857", anchor="middle", weight="bold"),
        _texts(516, 268, wrap(right, 34, 5), 15, "#111827"),
    ]
    return "\n".join(parts)


def _callout(label: str, text: str, fill: str, stroke: str) -> str:
    parts = [
        _box(70, 176, 820, 280, fill, stroke, rx=20),
        _texts(480, 230, [label], 14, stroke, anchor="middle", weight="bold"),
        _texts(110, 290, wrap(text, 52, 4), 22, "#111827", weight="bold", gap=34),
    ]
    return "\n".join(parts)


def render_card(chunk: dict, angle: str, body: str) -> str:
    front, back = _front_back(body)
    kind = _kind(angle)
    sentence = chunk["sentence"]
    if kind == "diagram":
        picture = _lesson_picture(chunk)
    elif kind == "alert":
        picture = _alert(front or chunk["title"], back or chunk["mistakes"][0])
    elif kind == "qa":
        picture = _qa(front or chunk["front"], back or chunk["back"])
    elif kind == "list":
        items = [line.strip("- ").strip() for line in back.splitlines() if line.strip()]
        if len(items) < 2:
            items = list(chunk["facts"][:4])
        picture = _list(items)
    elif kind == "code":
        picture = _code(chunk["code"])
    elif kind == "split":
        if "Wrong:" in back and "Right:" in back:
            left = back.split("Right:", 1)[0].replace("Wrong:", "", 1).strip()
            right = back.split("Right:", 1)[1].strip()
            picture = _split("Wrong picture", left, "Right picture", right)
        else:
            picture = _split("Wrong picture", chunk["wrong"], "Today's idea", sentence)
    elif kind == "scene":
        picture = _callout("Apply today's idea", front or sentence, "#F5F3FF", "#8B5CF6")
    else:
        picture = _callout(angle.upper(), back or sentence, "#FFFBEB", "#D97706")

    title_lines = wrap(chunk["title"], 42, 2)
    kicker = f"Video {chunk['video']}  |  {angle}"
    footer = wrap(sentence, 86, 2)
    footer_svg = _texts(480, 500 if len(footer) == 1 else 492, footer, 14, "#374151", anchor="middle")
    title_svg = _texts(48, 78, title_lines, 28, "#111827", weight="bold", gap=34)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" font-family="Helvetica, Arial, sans-serif">
  <rect width="{WIDTH}" height="{HEIGHT}" fill="#FFFFFF"/>
  <rect width="{WIDTH}" height="8" fill="#FF3621"/>
  <text x="48" y="40" font-size="13" font-weight="bold" fill="#FF3621">{esc(kicker)}</text>
  <text x="912" y="40" text-anchor="end" font-size="13" fill="#6B7280">{esc(chunk['video_title'])}</text>
  {title_svg}
  {picture}
  <line x1="48" y1="470" x2="912" y2="470" stroke="#E5E7EB" stroke-width="2"/>
  {footer_svg}
</svg>
"""
    return _ascii_only(svg)


def _ascii_only(svg: str) -> str:
    bad = [hex(ord(ch)) for ch in svg if ord(ch) > 127 or ord(ch) < 9 or ord(ch) in {11, 12}]
    if bad:
        raise ValueError("SVG is not plain ASCII: " + ", ".join(bad[:8]))
    return svg
