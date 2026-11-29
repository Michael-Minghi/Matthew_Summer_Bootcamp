"""The bootcamp planner: one master plan, planner/plan.json, and everything drawn from it.

    uv run python tools/planner.py                # open the planner in your browser (Ctrl+C stops it)
    uv run python tools/planner.py today          # this week: tasks, progress, what to watch
    uv run python tools/planner.py done V2        # tick a task (also: start, reopen, drop)
    uv run python tools/planner.py update         # redraw the generated tables and figures
    uv run python tools/planner.py check          # is the plan valid and is everything drawn from it current?

The plan holds the weeks, the routines and every task, with its effort in sessions
(S = about three hours), the tasks it needs, its priority (must, should, could) and its
status (open, doing, done, dropped). From it, `update` writes:

- the task table and the header of each week page, weeks/week-NN_slug/README.md;
- the index in weeks/README.md and the overview and routines in planner/README.md;
- two figures, planner/figures/timeline.svg and planner/figures/tracks.svg.

Those parts sit between <!-- planner:NAME --> markers: change the plan, never them.
Everything written depends on the plan only (never on today's date), so GitHub can check
that it's current, and the Git hook redraws it on every commit. Standard library only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import skin as sk

ROOT = Path(__file__).resolve().parent.parent
PLAN = Path("planner/plan.json")
WEEKS = Path("weeks")
FIGURES = Path("planner/figures")
PAGE = Path(__file__).resolve().parent / "planner_page.html"

STATUSES = ("open", "doing", "done", "dropped")
PRIORITIES = ("must", "should", "could")
STATUS_LABEL = {"open": "to do", "doing": "doing", "done": "✓ done", "dropped": "dropped"}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()
TASK_KEYS = ("id", "week", "track", "title", "text", "effort", "needs", "link", "output", "priority",
             "status")


class PlanError(Exception):
    """The plan can't be used as it is."""


# ---------------------------------------------------------------- reading and writing the plan

def load(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise PlanError("{} is not valid JSON: line {}, column {}: {}".format(
            path, error.lineno, error.colno, error.msg)) from None


def one_line(record: dict) -> str:
    return json.dumps(record, ensure_ascii=False, separators=(", ", ": "))


def dumps(plan: dict) -> str:
    """The plan's own layout: one line per record, so a ticked task changes one line in Git."""
    parts = []
    for key, value in plan.items():
        if isinstance(value, list) and value and all(isinstance(v, dict) for v in value):
            lines, previous = [], None
            for record in value:
                if key == "tasks" and previous is not None and record.get("week") != previous:
                    lines.append("")
                previous = record.get("week")
                lines.append("    " + one_line(record))
            body = []
            for i, item in enumerate(lines):
                last = all(not later for later in lines[i + 1:])
                body.append(item if (not item or last) else item + ",")
            parts.append('  "{}": [\n{}\n  ]'.format(key, "\n".join(body)))
        else:
            parts.append('  "{}": {}'.format(key, one_line(value) if isinstance(value, dict)
                                              else json.dumps(value, ensure_ascii=False)))
    return "{\n" + ",\n".join(parts) + "\n}\n"


def write_like(path: Path, content: str) -> None:
    """Write text, keeping the file's own line endings (Windows checkouts may use CRLF)."""
    crlf = path.exists() and b"\r\n" in path.read_bytes()
    path.write_text(content, encoding="utf-8", newline="\r\n" if crlf else "\n")


def save(path: Path, plan: dict) -> None:
    write_like(path, dumps(plan))


# ---------------------------------------------------------------- dates

def day(value: str) -> dt.date:
    return dt.date.fromisoformat(value)


def span_long(start: dt.date, end: dt.date) -> str:
    """Mon 4 – Sun 10 Jan 2027, or Mon 28 Dec 2026 – Sun 3 Jan 2027."""
    if start.year != end.year:
        return "{} {} {} {} – {} {} {} {}".format(DAYS[start.weekday()], start.day, MONTHS[start.month - 1],
                                                  start.year, DAYS[end.weekday()], end.day,
                                                  MONTHS[end.month - 1], end.year)
    if start.month != end.month:
        return "{} {} {} – {} {} {} {}".format(DAYS[start.weekday()], start.day, MONTHS[start.month - 1],
                                               DAYS[end.weekday()], end.day, MONTHS[end.month - 1], end.year)
    return "{} {} – {} {} {} {}".format(DAYS[start.weekday()], start.day, DAYS[end.weekday()], end.day,
                                        MONTHS[end.month - 1], end.year)


def span_short(start: dt.date, end: dt.date) -> str:
    """4–10 Jan, or 28 Dec – 3 Jan."""
    if start.month != end.month:
        return "{} {} – {} {}".format(start.day, MONTHS[start.month - 1], end.day, MONTHS[end.month - 1])
    return "{}–{} {}".format(start.day, end.day, MONTHS[end.month - 1])


def effort_text(value: float) -> str:
    return "{} S".format(sk.num(value)) if value else "—"


# ---------------------------------------------------------------- the plan, understood

class Plan:
    """The plan with handy views: weeks by number, tasks by id, load and progress per week."""

    def __init__(self, data: dict):
        self.data = data
        self.weeks = sorted(data.get("weeks", []), key=lambda w: w.get("week", 0))
        self.tasks = data.get("tasks", [])
        self.by_id = {t["id"]: t for t in self.tasks if "id" in t}
        self.week_of = {w["week"]: w for w in self.weeks if "week" in w}
        self.phases = {p["id"]: p for p in data.get("phases", [])}
        self.tracks = {t["id"]: t for t in data.get("tracks", [])}

    def folder(self, week: dict) -> Path:
        return WEEKS / "week-{:02d}_{}".format(week["week"], week["slug"])

    def tasks_in(self, number: int) -> List[dict]:
        return [t for t in self.tasks if t.get("week") == number]

    def live(self, number: int) -> List[dict]:
        return [t for t in self.tasks_in(number) if t.get("status") != "dropped"]

    def load(self, number: int) -> float:
        """Planned effort of the week's must and should tasks, in sessions."""
        return sum(t.get("effort", 0) for t in self.live(number) if t.get("priority") in ("must", "should"))

    def core(self, number: int) -> Tuple[int, int]:
        """(done, total) of the week's must tasks."""
        must = [t for t in self.live(number) if t.get("priority") == "must"]
        return sum(1 for t in must if t.get("status") == "done"), len(must)

    def every(self, number: int) -> Tuple[int, int]:
        live = self.live(number)
        return sum(1 for t in live if t.get("status") == "done"), len(live)

    def week_at(self, date: dt.date) -> Optional[dict]:
        for week in self.weeks:
            if day(week["start"]) <= date <= day(week["end"]):
                return week
        return None


# ---------------------------------------------------------------- checking

def validate(plan: Plan, root: Path) -> Tuple[List[str], List[str]]:
    """Errors make the plan unusable; warnings are things to look at (the plan check)."""
    errors, warnings = [], []
    data = plan.data
    for key in ("weeks", "tasks", "tracks", "phases"):
        if not isinstance(data.get(key), list):
            errors.append("the plan has no '{}' list".format(key))
    if errors:
        return errors, warnings

    previous = None
    for week in plan.weeks:
        where = "week {}".format(week.get("week"))
        for key in ("week", "slug", "title", "phase", "start", "end", "capacity", "goal"):
            if key not in week:
                errors.append("{}: missing '{}'".format(where, key))
        try:
            start, end = day(week["start"]), day(week["end"])
        except (KeyError, ValueError):
            errors.append("{}: start and end must be dates like 2027-01-04".format(where))
            continue
        if start.weekday() != 0 or (end - start).days != 6:
            errors.append("{}: a week runs Monday to Sunday ({} to {})".format(where, start, end))
        if previous and start != previous + dt.timedelta(days=1):
            errors.append("{}: starts {} but the week before ends {}".format(where, start, previous))
        previous = end
        if week.get("phase") not in plan.phases:
            errors.append("{}: unknown phase '{}'".format(where, week.get("phase")))
        if not re.fullmatch(r"[a-z0-9-]+", str(week.get("slug", ""))):
            errors.append("{}: the slug may only use a-z, 0-9 and '-'".format(where))

    seen = set()
    for task in plan.tasks:
        tid = task.get("id", "?")
        for key in TASK_KEYS:
            if key not in task:
                errors.append("{}: missing '{}'".format(tid, key))
        if tid in seen:
            errors.append("{}: the id is used twice".format(tid))
        seen.add(tid)
        if not re.fullmatch(r"[A-Z][0-9]+", str(tid)):
            errors.append("{}: ids are a capital letter and a number, like V2".format(tid))
        if task.get("track") not in plan.tracks:
            errors.append("{}: unknown track '{}'".format(tid, task.get("track")))
        elif str(tid)[:1] != task.get("track"):
            errors.append("{}: its id should start with its track's letter, {}".format(tid, task.get("track")))
        if task.get("week") not in plan.week_of:
            errors.append("{}: unknown week {}".format(tid, task.get("week")))
        if task.get("status") not in STATUSES:
            errors.append("{}: status must be one of {}".format(tid, ", ".join(STATUSES)))
        if task.get("priority") not in PRIORITIES:
            errors.append("{}: priority must be one of {}".format(tid, ", ".join(PRIORITIES)))
        if not isinstance(task.get("effort"), (int, float)) or task.get("effort", 0) < 0:
            errors.append("{}: effort is a number of sessions, like 0.5".format(tid))
        link = task.get("link")
        if link and not (root / link).exists():
            errors.append("{}: its link {} doesn't exist".format(tid, link))
        for need in task.get("needs", []):
            if need not in plan.by_id:
                errors.append("{}: needs {}, which isn't in the plan".format(tid, need))
            elif need == tid:
                errors.append("{}: a task can't need itself".format(tid))
            else:
                other = plan.by_id[need]
                if other.get("week", 0) > task.get("week", 0):
                    warnings.append("{} (week {}) needs {}, which is planned later (week {})".format(
                        tid, task.get("week"), need, other.get("week")))
                if task.get("status") == "done" and other.get("status") not in ("done", "dropped"):
                    warnings.append("{} is done, but {}, which it needs, isn't".format(tid, need))

    # dependency cycles
    state: Dict[str, int] = {}

    def visit(tid: str, trail: List[str]) -> None:
        state[tid] = 1
        for need in plan.by_id.get(tid, {}).get("needs", []):
            if state.get(need) == 1:
                errors.append("a circle of needs: {}".format(" → ".join(trail + [tid, need])))
            elif need in plan.by_id and not state.get(need):
                visit(need, trail + [tid])
        state[tid] = 2

    for tid in plan.by_id:
        if not state.get(tid):
            visit(tid, [])

    for week in plan.weeks:
        if "week" in week and plan.load(week["week"]) > week.get("capacity", 0):
            warnings.append("week {} is planned for {} of {} sessions".format(
                week["week"], sk.num(plan.load(week["week"])), week.get("capacity")))
    if sum(1 for t in plan.tasks if t.get("focal")) > 1:
        warnings.append("more than one task is focal: the figures have one accent")
    return errors, warnings


# ---------------------------------------------------------------- the generated Markdown

def marker(name: str) -> Tuple[str, str]:
    return ("<!-- planner:{} · generated from planner/plan.json by tools/planner.py; "
            "change the plan, not this block -->".format(name), "<!-- /planner:{} -->".format(name))


def replace_block(text: str, name: str, content: str) -> str:
    start, end = marker(name)
    pattern = re.compile(r"<!-- planner:{} [^\n]*-->\n.*?<!-- /planner:{} -->".format(
        re.escape(name), re.escape(name)), re.S)
    block = "{}\n{}\n{}".format(start, content.rstrip("\n"), end)
    if not pattern.search(text):
        raise PlanError("the {} markers are missing".format(name))
    return pattern.sub(lambda _m: block, text, count=1)


def rel(target: str, folder: Path) -> str:
    return os.path.relpath(target, folder.as_posix()).replace(os.sep, "/")


def material_label(link: str) -> str:
    """A file's name; for a README, the folder it describes (modules/ left out)."""
    path = Path(link)
    if path.name == "README.md":
        folder = path.parent.as_posix()
        return folder[len("modules/"):] if folder.startswith("modules/") else folder
    return path.name


def week_header(plan: Plan, week: dict) -> str:
    phase = plan.phases.get(week["phase"], {}).get("title", week["phase"])
    hours = week["capacity"] * plan.data.get("units", {}).get("session_hours", 3)
    return "\n".join([
        "# Week {} · {}".format(week["week"], week["title"]),
        "",
        "**{}** · Phase {}: {} · {} sessions (about {} hours)".format(
            span_long(day(week["start"]), day(week["end"])), week["phase"], phase, week["capacity"], hours),
        "",
        "> **Goal:** {}".format(week["goal"]),
    ])


def week_tasks(plan: Plan, week: dict) -> str:
    folder = plan.folder(week)
    rows = ["| ID | Task | Est. | Needs | Material | Output | Priority | Status |",
            "|---|---|---|---|---|---|---|---|"]
    for task in plan.tasks_in(week["week"]):
        needs = []
        for need in task.get("needs", []):
            other = plan.by_id.get(need)
            if other and other["week"] != week["week"]:
                target = plan.folder(plan.week_of[other["week"]])
                needs.append("[{}]({}/)".format(need, rel(target.as_posix(), folder)))
            else:
                needs.append(need)
        link = task.get("link")
        material = "[{}]({})".format(material_label(link), rel(link, folder)) if link else "—"
        title = "**{}**".format(task["title"]) if task.get("focal") else task["title"]
        status = STATUS_LABEL[task["status"]]
        if task["status"] == "dropped":
            title = "~~{}~~".format(title)
        rows.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            task["id"], title, effort_text(task["effort"]), ", ".join(needs) or "—", material,
            task.get("output") or "—", task["priority"], status))
    done, total = plan.core(week["week"])
    every_done, every_total = plan.every(week["week"])
    rows += ["", "**Load:** {} of {} sessions planned (must and should). **Progress:** {} of {} core "
             "tasks done, {} of {} in all.".format(sk.num(plan.load(week["week"])), week["capacity"],
                                                    done, total, every_done, every_total)]
    return "\n".join(rows)


def weeks_index(plan: Plan) -> str:
    rows = ["| Week | Dates | Focus | Load | Core done |", "|---|---|---|---|---|"]
    for week in plan.weeks:
        done, total = plan.core(week["week"])
        rows.append("| [{}]({}/) | {} | {} | {} of {} S | {} of {} |".format(
            week["week"], plan.folder(week).name, span_short(day(week["start"]), day(week["end"])),
            week["title"], sk.num(plan.load(week["week"])), week["capacity"], done, total))
    return "\n".join(rows)


def planner_overview(plan: Plan) -> str:
    rows = ["| Phase | Week | Dates | Focus | Goal | Load | Core done |", "|---|---|---|---|---|---|---|"]
    for week in plan.weeks:
        done, total = plan.core(week["week"])
        rows.append("| {} | [{}](../weeks/{}/) | {} | {} | {} | {} of {} S | {} of {} |".format(
            week["phase"], week["week"], plan.folder(week).name,
            span_short(day(week["start"]), day(week["end"])), week["title"], week["goal"],
            sk.num(plan.load(week["week"])), week["capacity"], done, total))
    done = sum(1 for t in plan.tasks if t.get("status") == "done")
    live = sum(1 for t in plan.tasks if t.get("status") != "dropped")
    rows += ["", "**{} of {} tasks done.** {} tasks in the plan; {} must, {} should, {} could.".format(
        done, live, len(plan.tasks), *(sum(1 for t in plan.tasks if t.get("priority") == p)
                                       for p in PRIORITIES))]
    return "\n".join(rows)


def routines_table(plan: Plan) -> str:
    rows = ["| Routine | When | Who | Time | What |", "|---|---|---|---|---|"]
    for r in plan.data.get("routines", []):
        rows.append("| **{}** | {} | {} | {} min | {} |".format(r["title"], r["when"], r["who"], r["minutes"],
                                                                r["what"]))
    return "\n".join(rows)


WEEK_SKELETON = """{header_start}
{header_end}

## Why this week matters

(Write a few sentences.)

## Sessions

| Session | Do |
|---|---|
| 1 | |

## Tasks

{tasks_start}
{tasks_end}

## Done when

-

## Close the week

Logbook reflection ([`logbook.md`](logbook.md), from [the template](../LOGBOOK_TEMPLATE.md)), `/review`, push, pull request.
"""


def week_page(plan: Plan, week: dict, current: Optional[str]) -> str:
    if current is None:
        hs, he = marker("header")
        ts, te = marker("tasks")
        current = WEEK_SKELETON.format(header_start=hs, header_end=he, tasks_start=ts, tasks_end=te)
    current = replace_block(current, "header", week_header(plan, week))
    return replace_block(current, "tasks", week_tasks(plan, week))


# ---------------------------------------------------------------- the figures

LEFT, RIGHT, WIDTH = 248, 724, 800


def column_head(plan: Plan, y: float) -> Tuple[List[str], float]:
    """Month names over the weeks, and each week's Monday beneath them."""
    pitch = (RIGHT - LEFT) / max(1, len(plan.weeks))
    out, groups = [], []
    for i, week in enumerate(plan.weeks):
        start = day(week["start"])
        key = (start.year, start.month)
        if not groups or groups[-1][0] != key:
            groups.append([key, i, i])
        else:
            groups[-1][2] = i
    for (year, month), first, last in groups:
        label = MONTHS[month - 1]
        span = (last - first + 1) * pitch
        if sk.text_w(label + " " + str(year), 9) < span - 8:
            label += " {}".format(year)
        out.append(sk.text(LEFT + (first + last + 1) / 2 * pitch, y, label, 9, sk.INK, sk.SANS, 600,
                           "middle"))
        if first:
            out.append(sk.line(LEFT + first * pitch, y - 12, LEFT + first * pitch, y + 26, sk.ink(0.12), 0.8))
    for i, week in enumerate(plan.weeks):
        out.append(sk.text(LEFT + (i + 0.5) * pitch, y + 20, day(week["start"]).day, 8, sk.MUTED, sk.MONO,
                           None, "middle"))
    return out, pitch


def timeline_svg(plan: Plan) -> str:
    """A Gantt chart of the weeks, grouped by phase; each bar's fill is its share of core tasks done."""
    head, pitch = column_head(plan, 36)
    body, labels, bars, clips = [], [], [], []
    y, bottom = 76, 76
    for phase in plan.data["phases"]:
        weeks = [w for w in plan.weeks if w["phase"] == phase["id"]]
        if not weeks:
            continue
        top = y
        end = top + 12 + 40 * len(weeks) + 4
        body.append(sk.rect(16, top, WIDTH - 32, end - top, sk.ink(0.02), sk.ink(0.10), 0.8, 6))
        labels.append(sk.eyebrow(24, top + 13, "{} · {}".format(phase["id"], phase["title"]), sk.SOFT, 7.5,
                                 track=0.14))
        for j, week in enumerate(weeks):
            row = top + 12 + 40 * j
            i = plan.weeks.index(week)
            focal = any(t.get("focal") for t in plan.tasks_in(week["week"]))
            done, total = plan.core(week["week"])
            complete = total > 0 and done == total
            name_fill = sk.ACCENT if focal else sk.SOFT if complete else sk.INK
            labels.append(sk.text(24, row + 24, "W{}".format(week["week"]), 9, sk.SOFT, sk.MONO))
            labels.append(sk.text(60, row + 24, week["title"], 11, name_fill, sk.SANS, 600))
            x, w = LEFT + i * pitch + 2, pitch - 4
            tip = "Week {}: {}, {} of {} core tasks done".format(week["week"], week["title"], done, total)
            if complete:
                fill, stroke = sk.ink(0.05), sk.ink(0.25)
            elif focal:
                fill, stroke = sk.accent(0.10), sk.ACCENT
            else:
                fill, stroke = sk.muted(0.15), sk.MUTED
            bars.append(sk.rect(x, row + 8, w, 24, sk.PAPER, rx=4))
            bars.append(sk.rect(x, row + 8, w, 24, fill, stroke, 1, 4, title=tip))
            if total and 0 < done < total:
                cid = "w{}-fill".format(week["week"])
                clips.append('<clipPath id="{}">{}</clipPath>'.format(cid, sk.rect(x, row + 8, w, 24, rx=4)))
                bars.append('<rect {} clip-path="url(#{})"/>'.format(sk.attrs(
                    x=x, y=row + 8, width=w * done / total, height=24,
                    fill=sk.accent(0.55) if focal else sk.muted(0.55)), cid))
            if complete:
                bars.append(sk.text(x + w / 2, row + 23, "DONE", 7, sk.SOFT, sk.MONO, 500, "middle", 0.08))
            labels.append(sk.text(WIDTH - 24, row + 24, "{}/{}".format(done, total) if total else "—", 9,
                                  sk.SOFT, sk.MONO, None, "end"))
        y = end + 16
        bottom = end
    for i in range(1, len(plan.weeks)):
        body.append(sk.line(LEFT + i * pitch, 64, LEFT + i * pitch, bottom, sk.ink(0.05), 0.6))
    body.append(sk.line(LEFT, 64, RIGHT, 64, sk.ink(0.20), 0.8))
    body.append(sk.line(LEFT, 24, LEFT, bottom, sk.ink(0.20), 0.8))
    body.append(sk.eyebrow(WIDTH - 24, 56, "Core", sk.MUTED, 7.5, "end", 0.14))
    focal_task = next((t for t in plan.tasks if t.get("focal")), None)
    items = [(("bar", sk.muted(0.15), sk.MUTED), "A week, to do"),
             (("bar", sk.muted(0.55), sk.MUTED), "Share of core tasks done"),
             (("bar", sk.ink(0.05), sk.ink(0.25)), "Done")]
    if focal_task:
        items.insert(0, (("bar", sk.accent(0.10), sk.ACCENT), "The week of {}".format(focal_task["title"].lower())))
    strip, end = sk.legend(bottom + 24, 24, WIDTH - 24, items, [
        "One bar per week; its fill is the share of must tasks ticked off. Drawn from planner/plan.json."])
    title = "The bootcamp, week by week"
    desc = ("Gantt chart of the {} weeks from {} to {}, grouped into the phases {}. Each bar is one week, "
            "filled by the share of its must tasks that are done; the figure on the right counts them.").format(
        len(plan.weeks), span_short(day(plan.weeks[0]["start"]), day(plan.weeks[0]["end"])),
        span_short(day(plan.weeks[-1]["start"]), day(plan.weeks[-1]["end"])),
        ", ".join(p["title"] for p in plan.data["phases"]))
    defs = "<defs>{}</defs>".format("".join(clips)) if clips else ""
    return sk.svg_document("timeline", title, desc, WIDTH, end + 8,
                           "\n".join([defs] + body + head + labels + bars + [strip]))


def tracks_svg(plan: Plan) -> str:
    """Every task as a dot, by track and week: the shape says done, doing or to do."""
    head, pitch = column_head(plan, 36)
    body, labels, dots = [], [], []
    top = 76
    holiday = [i for i, w in enumerate(plan.weeks) if w["phase"] == "B"]
    rows = list(plan.data["tracks"])
    row_h = 36
    bottom = top + 8 + row_h * len(rows)
    for i in holiday:
        body.append(sk.rect(LEFT + i * pitch, 64, pitch, bottom - 64, sk.ink(0.035)))
    body.append(sk.rect(16, top, WIDTH - 32, bottom - top + 4, sk.ink(0.02), sk.ink(0.10), 0.8, 6))
    for r, track in enumerate(rows):
        y = top + 8 + row_h * r
        if r:
            body.append(sk.line(24, y, WIDTH - 24, y, sk.ink(0.06), 0.6))
        labels.append(sk.text(24, y + 22, track["id"], 9, sk.SOFT, sk.MONO))
        labels.append(sk.text(48, y + 22, track["title"], 11, sk.INK, sk.SANS, 600))
        count = 0
        for i, week in enumerate(plan.weeks):
            tasks = [t for t in plan.tasks_in(week["week"]) if t["track"] == track["id"]
                     and t["status"] != "dropped"]
            for k, task in enumerate(tasks):
                cx = LEFT + i * pitch + 9 + (k % 4) * 9
                cy = y + 12 + (k // 4) * 12
                colour = sk.ACCENT if task.get("focal") else sk.INK
                tip = "{} · {} · {}".format(task["id"], task["title"], STATUS_LABEL[task["status"]])
                mark = sk.glyph(task["status"], cx, cy, 3.6, colour)
                if task["priority"] == "could" and task["status"] == "open":
                    mark = sk.circle(cx, cy, 3.6, sk.WHITE, colour, 0.9).replace("/>", ' stroke-dasharray="2,1.5"/>')
                dots.append("<g><title>{}</title>{}</g>".format(html.escape(tip), mark))
            count += sum(1 for t in tasks if t["status"] == "done")
        total = sum(1 for t in plan.tasks if t["track"] == track["id"] and t["status"] != "dropped")
        labels.append(sk.text(WIDTH - 24, y + 22, "{}/{}".format(count, total), 9, sk.SOFT, sk.MONO, None, "end"))
    for i in range(1, len(plan.weeks)):
        body.append(sk.line(LEFT + i * pitch, 64, LEFT + i * pitch, bottom, sk.ink(0.05), 0.6))
    body.append(sk.line(LEFT, 64, RIGHT, 64, sk.ink(0.20), 0.8))
    body.append(sk.line(LEFT, 24, LEFT, bottom, sk.ink(0.20), 0.8))
    body.append(sk.eyebrow(WIDTH - 24, 56, "Done", sk.MUTED, 7.5, "end", 0.14))
    items = [(("glyph", "done"), "Done"), (("glyph", "doing"), "Doing"), (("glyph", "open"), "To do")]
    if any(t.get("focal") for t in plan.tasks):
        items.append((("glyph", "open", sk.ACCENT), "The crit"))
    items.append((("band",), "Holiday weeks"))
    strip, end = sk.legend(bottom + 24, 24, WIDTH - 24, items, [
        "Every task is a dot in its track and week; a dashed ring is optional (could)."])
    title = "Every task, by track and week"
    desc = ("A grid of the {} tracks against the {} weeks. Each task is a dot in its track's row and its week's "
            "column: filled when done, half filled while in progress, an open ring when still to do, and a "
            "dashed ring when optional.").format(len(rows), len(plan.weeks))
    return sk.svg_document("tracks", title, desc, WIDTH, end + 8, "\n".join(body + head + labels + dots + [strip]))


# ---------------------------------------------------------------- update and check

def new_logbook(plan: Plan, week: dict, root: Path) -> str:
    """A week's logbook, started from weeks/LOGBOOK_TEMPLATE.md (only made when it's missing)."""
    template = (root / WEEKS / "LOGBOOK_TEMPLATE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    lines = template.split("\n")
    lines[0] = "# Logbook · Week {}: {} ({})".format(week["week"], week["title"],
                                                     span_short(day(week["start"]), day(week["end"])))
    text = "\n".join(lines)
    return text.replace("<!-- Copy this into the week's folder as logbook.md. ",
                        "<!-- Your record of week {}. ".format(week["week"]), 1)


def outputs(plan: Plan, root: Path) -> Dict[Path, str]:
    """Every generated file, with the content it should have. A missing logbook is started too."""
    out: Dict[Path, str] = {}
    for week in plan.weeks:
        path = plan.folder(week) / "README.md"
        current = (root / path).read_text(encoding="utf-8") if (root / path).exists() else None
        out[path] = week_page(plan, week, current)
        logbook = plan.folder(week) / "logbook.md"
        if not (root / logbook).exists():
            out[logbook] = new_logbook(plan, week, root)
    index = WEEKS / "README.md"
    out[index] = replace_block((root / index).read_text(encoding="utf-8"), "index", weeks_index(plan))
    readme = Path("planner/README.md")
    text = (root / readme).read_text(encoding="utf-8")
    text = replace_block(text, "overview", planner_overview(plan))
    out[readme] = replace_block(text, "routines", routines_table(plan))
    out[FIGURES / "timeline.svg"] = timeline_svg(plan)
    out[FIGURES / "tracks.svg"] = tracks_svg(plan)
    return out


def same(path: Path, content: str) -> bool:
    if not path.exists():
        return False
    return path.read_text(encoding="utf-8").replace("\r\n", "\n") == content


def update(root: Path = ROOT, plan_file: Optional[Path] = None) -> List[Path]:
    """Write every generated file that changed. Returns their paths, relative to root."""
    plan = Plan(load(plan_file or root / PLAN))
    errors, _ = validate(plan, root)
    if errors:
        raise PlanError("the plan has errors:\n  " + "\n  ".join(errors))
    changed = []
    for path, content in outputs(plan, root).items():
        target = root / path
        if not same(target, content):
            target.parent.mkdir(parents=True, exist_ok=True)
            write_like(target, content)
            changed.append(path)
    return changed


def check(root: Path = ROOT) -> int:
    try:
        plan = Plan(load(root / PLAN))
    except PlanError as error:
        print("FAIL", error)
        return 1
    errors, warnings = validate(plan, root)
    for warning in warnings:
        print("note:", warning)
    if errors:
        print("The plan has errors:")
        for error in errors:
            print("  -", error)
        return 1
    try:
        stale = [p for p, content in outputs(plan, root).items() if not same(root / p, content)]
    except PlanError as error:
        print("FAIL", error)
        return 1
    if stale:
        print("These files are out of step with planner/plan.json:")
        for path in stale:
            print("  -", path.as_posix())
        print("Fix: run `uv run python tools/planner.py update` and commit them.\n"
              "(With the Git hook switched on, every commit does this for you.)")
        return 1
    print("The plan is valid and everything drawn from it is current ({} weeks, {} tasks).".format(
        len(plan.weeks), len(plan.tasks)))
    return 0


# ---------------------------------------------------------------- today and ticking

def plan_check_today(plan: Plan, today: dt.date) -> List[str]:
    """Things worth a look on this date: overdue must tasks, and work started before its needs."""
    notes = []
    for task in plan.tasks:
        week = plan.week_of.get(task.get("week"))
        if not week or task["status"] in ("done", "dropped"):
            continue
        if task["priority"] == "must" and day(week["end"]) < today:
            notes.append("{} ({}) was planned for week {}, which has ended".format(task["id"], task["title"],
                                                                                   week["week"]))
        if task["status"] == "doing":
            waiting = [n for n in task.get("needs", []) if plan.by_id.get(n, {}).get("status") not in
                       ("done", "dropped")]
            if waiting:
                notes.append("{} is in progress but needs {} first".format(task["id"], ", ".join(waiting)))
    return notes


def today_text(plan: Plan, today: dt.date) -> str:
    week = plan.week_at(today)
    lines = []
    if week is None:
        first, last = plan.weeks[0], plan.weeks[-1]
        if today < day(first["start"]):
            lines.append("The bootcamp starts on {} (week 0, {}).".format(first["start"], first["title"]))
            week = first
        else:
            lines.append("The planned weeks ended on {}. Look at what's still open below.".format(last["end"]))
            week = last
    done, total = plan.core(week["week"])
    lines += [
        "Week {} · {} · {}".format(week["week"], week["title"], span_long(day(week["start"]), day(week["end"]))),
        "Goal: {}".format(week["goal"]),
        "Page: {}/README.md".format(plan.folder(week).as_posix()),
        "Core tasks done: {} of {} · planned {} of {} sessions".format(done, total,
                                                                       sk.num(plan.load(week["week"])),
                                                                       week["capacity"]),
        "",
    ]
    for task in plan.tasks_in(week["week"]):
        mark = {"done": "[x]", "doing": "[~]", "dropped": "[-]"}.get(task["status"], "[ ]")
        needs = ", ".join(task.get("needs", []))
        lines.append("{} {:<4} {:<46} {:>6}  {:<6}{}".format(
            mark, task["id"], task["title"][:46], effort_text(task["effort"]), task["priority"],
            "  needs " + needs if needs else ""))
    notes = plan_check_today(plan, today)
    if notes:
        lines += ["", "Plan check:"] + ["  - " + n for n in notes]
    return "\n".join(lines)


def set_status(root: Path, tid: str, status: str, today: Optional[dt.date] = None) -> List[Path]:
    """Change one task's status in the plan, then redraw everything drawn from it."""
    if status not in STATUSES:
        raise PlanError("status must be one of {}".format(", ".join(STATUSES)))
    path = root / PLAN
    data = load(path)
    task = next((t for t in data.get("tasks", []) if t.get("id") == tid.upper()), None)
    if task is None:
        raise PlanError("there is no task {} in the plan".format(tid))
    task["status"] = status
    if status == "done":
        task["done_on"] = (today or dt.date.today()).isoformat()
    else:
        task.pop("done_on", None)
    save(path, data)
    return [PLAN] + update(root)


# ---------------------------------------------------------------- the planner page

def snapshot(root: Path, today: dt.date) -> dict:
    plan = Plan(load(root / PLAN))
    errors, warnings = validate(plan, root)
    current = plan.week_at(today)
    weeks = []
    for week in plan.weeks:
        done, total = plan.core(week["week"])
        every_done, every_total = plan.every(week["week"])
        weeks.append(dict(week, folder=plan.folder(week).as_posix(), load=plan.load(week["week"]),
                          core_done=done, core_total=total, all_done=every_done, all_total=every_total,
                          dates=span_long(day(week["start"]), day(week["end"])),
                          short=span_short(day(week["start"]), day(week["end"]))))
    return {"plan": plan.data, "weeks": weeks, "today": today.isoformat(),
            "current": current["week"] if current else None, "root": root.as_posix(),
            "errors": errors, "notes": warnings + plan_check_today(plan, today)}


class Handler(BaseHTTPRequestHandler):
    root: Path = ROOT

    def log_message(self, *args) -> None:  # keep the terminal quiet
        pass

    def send(self, code: int, body: bytes, kind: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def json(self, code: int, value) -> None:
        self.send(code, json.dumps(value, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self) -> None:
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self.send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif path == "/api/plan":
            try:
                self.json(200, snapshot(self.root, dt.date.today()))
            except PlanError as error:
                self.json(500, {"error": str(error)})
        elif re.fullmatch(r"/figures/[a-z]+\.svg", path):
            target = self.root / FIGURES / path.rsplit("/", 1)[1]
            if target.exists():
                self.send(200, target.read_bytes(), "image/svg+xml")
            else:
                self.send(404, b"not found", "text/plain")
        else:
            self.send(404, b"not found", "text/plain")

    def do_POST(self) -> None:
        # Only the planner page may change the plan: browsers don't let other sites set this header.
        if self.path != "/api/status" or self.headers.get("X-Planner") != "1":
            self.send(403, b"forbidden", "text/plain")
            return
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            changed = set_status(self.root, str(body.get("id", "")), str(body.get("status", "")))
            print("  {} is now {} · updated {}".format(body.get("id"), body.get("status"),
                                                        ", ".join(p.as_posix() for p in changed)))
            self.json(200, snapshot(self.root, dt.date.today()))
        except (PlanError, ValueError) as error:
            self.json(400, {"error": str(error)})


def serve(root: Path = ROOT, port: int = 8765, browser: bool = True) -> None:
    Handler.root = root
    try:
        server = HTTPServer(("127.0.0.1", port), Handler)
    except OSError:
        raise PlanError("port {} is busy: is the planner already open? Or use --port 8766".format(port))
    url = "http://127.0.0.1:{}/".format(port)
    print("The planner is open at {}".format(url))
    print("Ticks are saved to planner/plan.json; commit it in VS Code. Press Ctrl+C to stop.")
    if browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPlanner stopped.")
    finally:
        server.server_close()


# ---------------------------------------------------------------- command line

def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="The bootcamp planner (planner/plan.json).")
    sub = parser.add_subparsers(dest="command")
    s = sub.add_parser("serve", help="open the planner in the browser (the default)")
    s.add_argument("--port", type=int, default=8765)
    s.add_argument("--no-browser", action="store_true")
    sub.add_parser("check", help="is the plan valid, and is everything drawn from it current?")
    u = sub.add_parser("update", help="redraw the generated tables and figures")
    u.add_argument("--plan", type=Path, help="read the plan from this file instead (the Git hook uses this)")
    u.add_argument("--list", action="store_true", help="print the changed files, one per line")
    t = sub.add_parser("today", help="this week's tasks and the plan check")
    t.add_argument("--date", type=dt.date.fromisoformat, default=None, help="pretend it's this date")
    for name, status in (("done", "done"), ("start", "doing"), ("reopen", "open"), ("drop", "dropped")):
        p = sub.add_parser(name, help="mark a task {}".format(status))
        p.add_argument("id")
    args = parser.parse_args(argv)
    try:
        if args.command in (None, "serve"):
            serve(ROOT, getattr(args, "port", 8765), not getattr(args, "no_browser", False))
            return 0
        if args.command == "check":
            return check(ROOT)
        if args.command == "update":
            changed = update(ROOT, args.plan)
            if args.list:
                print("\n".join(p.as_posix() for p in changed))
            else:
                print("Updated {} file(s).".format(len(changed)) if changed else "Everything was current.")
            return 0
        if args.command == "today":
            print(today_text(Plan(load(ROOT / PLAN)), args.date or dt.date.today()))
            return 0
        status = {"done": "done", "start": "doing", "reopen": "open", "drop": "dropped"}[args.command]
        changed = set_status(ROOT, args.id, status)
        print("{} is now {}. Updated: {}".format(args.id.upper(), status, ", ".join(p.as_posix() for p in changed)))
        print("Commit these files when you commit your work.")
        return 0
    except PlanError as error:
        print("Planner:", error)
        return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # UTF-8 with \n line endings, even through a Windows pipe
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    sys.exit(main())
