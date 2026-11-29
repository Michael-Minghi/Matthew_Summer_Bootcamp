"""Repo-health tests for the planner (tools/planner.py) and the plan (planner/plan.json).

They change nothing in the repository: anything that writes works on a copy in a
temporary folder. Run: uv run pytest
"""

import copy
import datetime as dt
import json
import re
import shutil
import threading
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from http.server import HTTPServer
from pathlib import Path

import pytest

import planner

ROOT = Path(__file__).resolve().parent.parent


def plan_data():
    return planner.load(ROOT / planner.PLAN)


@pytest.fixture
def repo_copy(tmp_path):
    """A copy of the repository (without .git and caches) to write into."""
    target = tmp_path / "repo"
    shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(
        ".git", ".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "node_modules"))
    return target


# ---------------------------------------------------------------- the plan itself

def test_plan_is_valid_and_everything_drawn_from_it_is_current():
    """If this fails: run `uv run python tools/planner.py check` and follow what it says."""
    assert planner.check(ROOT) == 0


def test_plan_is_kept_in_its_own_layout():
    """One record per line, so ticking a task changes one line. `planner.py update` keeps it so."""
    text = (ROOT / planner.PLAN).read_text(encoding="utf-8").replace("\r\n", "\n")
    assert text == planner.dumps(json.loads(text))


def test_week_folders_match_the_plan():
    plan = planner.Plan(plan_data())
    expected = {plan.folder(w).name for w in plan.weeks}
    found = {p.name for p in (ROOT / "weeks").iterdir() if p.is_dir()}
    assert found == expected


def test_one_focal_task_and_every_week_fits_its_capacity():
    plan = planner.Plan(plan_data())
    assert sum(1 for t in plan.tasks if t.get("focal")) == 1
    for week in plan.weeks:
        assert plan.load(week["week"]) <= week["capacity"], week["week"]


def test_task_ids_named_in_the_module_tables_exist():
    """The modules' exercise tables name the planner task of each exercise (V2, T7...)."""
    ids = set(planner.Plan(plan_data()).by_id)
    for readme in (ROOT / "modules").glob("*/exercises/README.md"):
        rows = [r for r in readme.read_text(encoding="utf-8").splitlines() if r.startswith("|")]
        if not rows:
            continue
        header = [c.strip() for c in rows[0].strip("|").split("|")]
        if "Task" not in header and "Tasks" not in header:
            continue
        col = header.index("Task" if "Task" in header else "Tasks")
        for row in rows[2:]:
            cell = row.strip("|").split("|")[col]
            for tid in re.findall(r"\b[A-Z]\d+\b", cell):
                assert tid in ids, "{} names {}, which isn't in the plan".format(readme, tid)


# ---------------------------------------------------------------- checking catches mistakes

def errors_for(change):
    data = copy.deepcopy(plan_data())
    change(data)
    errors, _ = planner.validate(planner.Plan(data), ROOT)
    return " | ".join(errors)


def test_validate_catches_the_usual_mistakes():
    def task(data, tid):
        return next(t for t in data["tasks"] if t["id"] == tid)

    assert "isn't in the plan" in errors_for(lambda d: task(d, "V2")["needs"].append("Z9"))
    assert "status must be" in errors_for(lambda d: task(d, "V2").update(status="finished"))
    assert "priority must be" in errors_for(lambda d: task(d, "V2").update(priority="urgent"))
    assert "used twice" in errors_for(lambda d: d["tasks"].append(dict(task(d, "V2"))))
    assert "circle of needs" in errors_for(lambda d: task(d, "V1")["needs"].append("V2"))
    assert "Monday to Sunday" in errors_for(lambda d: d["weeks"][3].update(start="2026-12-22"))
    assert "doesn't exist" in errors_for(lambda d: task(d, "V2").update(link="modules/nowhere.py"))
    assert "should start with its track" in errors_for(lambda d: task(d, "V2").update(track="T"))


# ---------------------------------------------------------------- ticking, on a copy

def test_ticking_a_task_changes_one_line_and_redraws(repo_copy):
    plan_file = repo_copy / planner.PLAN
    before = plan_file.read_text(encoding="utf-8").splitlines()
    changed = planner.set_status(repo_copy, "f1", "done", today=dt.date(2026, 12, 1))
    after = plan_file.read_text(encoding="utf-8").splitlines()

    assert len(before) == len(after)
    diff = [(a, b) for a, b in zip(before, after) if a != b]
    assert len(diff) == 1 and '"id": "F1"' in diff[0][1]
    assert '"status": "done"' in diff[0][1] and '"done_on": "2026-12-01"' in diff[0][1]

    paths = {p.as_posix() for p in changed}
    assert "weeks/week-00_setup/README.md" in paths
    assert "planner/figures/timeline.svg" in paths
    page = (repo_copy / "weeks/week-00_setup/README.md").read_text(encoding="utf-8")
    assert "1 of 2 core tasks done" in page
    assert planner.check(repo_copy) == 0

    planner.set_status(repo_copy, "F1", "open")
    assert plan_file.read_text(encoding="utf-8").splitlines() == before


def test_update_can_read_the_plan_from_another_file(repo_copy, tmp_path):
    """The Git hook redraws from the plan being committed, which it passes with --plan."""
    data = planner.load(repo_copy / planner.PLAN)
    next(t for t in data["tasks"] if t["id"] == "V2")["status"] = "doing"
    staged = tmp_path / "staged.json"
    staged.write_text(planner.dumps(data), encoding="utf-8")
    changed = {p.as_posix() for p in planner.update(repo_copy, staged)}
    assert "weeks/week-05_computer-vision/README.md" in changed
    page = (repo_copy / "weeks/week-05_computer-vision/README.md").read_text(encoding="utf-8")
    assert "| V2 | Colour tracking (ex02) |" in page and "| doing |" in page


def test_a_missing_logbook_is_started_from_the_template(repo_copy):
    logbook = repo_copy / "weeks/week-07_arduino-and-sound/logbook.md"
    logbook.unlink()
    assert planner.check(repo_copy) == 1
    planner.update(repo_copy)
    text = logbook.read_text(encoding="utf-8")
    assert text.startswith("# Logbook · Week 7: Arduino and sound (18–24 Jan)")
    assert "## Sessions" in text


# ---------------------------------------------------------------- today

def test_today_before_during_and_after():
    plan = planner.Plan(plan_data())
    assert "starts on 2026-11-30" in planner.today_text(plan, dt.date(2026, 11, 29))
    during = planner.today_text(plan, dt.date(2027, 1, 6))
    assert "Week 5 · Computer vision" in during and "V2" in during
    late = planner.today_text(plan, dt.date(2026, 12, 20))
    assert "F1 (Install and check every tool) was planned for week 0, which has ended" in late
    assert "planned weeks ended" in planner.today_text(plan, dt.date(2027, 3, 1))


# ---------------------------------------------------------------- the figures

@pytest.mark.parametrize("name", ["timeline.svg", "tracks.svg"])
def test_plan_figures_are_well_formed_and_accessible(name):
    root = ET.parse(ROOT / planner.FIGURES / name).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    assert root.find(ns + "title").text and root.find(ns + "desc").text
    assert root.get("role") == "img"


def test_drawing_is_deterministic():
    plan = planner.Plan(plan_data())
    assert planner.timeline_svg(plan) == planner.timeline_svg(plan)
    assert planner.tracks_svg(plan) == planner.tracks_svg(plan)


# ---------------------------------------------------------------- the planner page's server

@pytest.fixture
def server(repo_copy):
    planner.Handler.root = repo_copy
    httpd = HTTPServer(("127.0.0.1", 0), planner.Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield "http://127.0.0.1:{}".format(httpd.server_address[1]), repo_copy
    httpd.shutdown()
    httpd.server_close()
    planner.Handler.root = ROOT


def request(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method="POST" if data else "GET")
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()


def test_server_serves_the_page_the_plan_and_the_figures(server):
    url, _ = server
    status, body = request(url + "/")
    assert status == 200 and b"<title>Planner" in body
    status, body = request(url + "/api/plan")
    snapshot = json.loads(body)
    assert status == 200 and len(snapshot["weeks"]) == 11 and snapshot["errors"] == []
    status, body = request(url + "/figures/timeline.svg")
    assert status == 200 and body.startswith(b"<svg")
    assert request(url + "/figures/../plan.json")[0] == 404


def test_server_ticks_only_with_its_own_header(server):
    url, repo = server
    body = json.dumps({"id": "F1", "status": "done"}).encode()
    assert request(url + "/api/status", body, {"Content-Type": "application/json"})[0] == 403
    status, reply = request(url + "/api/status", body, {"Content-Type": "application/json", "X-Planner": "1"})
    assert status == 200
    assert next(t for t in json.loads(reply)["plan"]["tasks"] if t["id"] == "F1")["status"] == "done"
    saved = planner.load(repo / planner.PLAN)
    assert next(t for t in saved["tasks"] if t["id"] == "F1")["status"] == "done"
    bad = json.dumps({"id": "F1", "status": "finished"}).encode()
    assert request(url + "/api/status", bad, {"X-Planner": "1"})[0] == 400
