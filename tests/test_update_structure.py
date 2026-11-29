"""Repo-health tests for tools/update_structure.py, plus a check that README.md's map is current.
Run: uv run pytest
"""

import pytest

import update_structure as us


def test_build_tree_and_render_full():
    tree = us.build_tree(["README.md", "a/x.py", "a/b/y.py", "c/z.md"])
    text = us.render_full(tree)
    assert text.splitlines() == [
        "Matthew_Summer_Bootcamp/",
        "├── a/",
        "│   ├── b/",
        "│   │   └── y.py",
        "│   └── x.py",
        "├── c/",
        "│   └── z.md",
        "└── README.md",
    ]


def test_overview_reads_folder_summaries(tmp_path):
    (tmp_path / "module").mkdir()
    (tmp_path / "module" / "README.md").write_text("# Module\n\n> What this module is about\n", encoding="utf-8")
    tree = us.build_tree(["module/README.md", "module/demo/run.py", "pyproject.toml"])
    text = us.render_overview(tree, tmp_path)
    assert "What this module is about" in text
    assert "demo/" in text
    assert us.NOTES["pyproject.toml"] in text


def test_skipped_paths():
    assert us.is_skipped(".venv/lib/x.py")
    assert us.is_skipped("04/Backup/project.1.toe")
    assert us.is_skipped("a/.DS_Store")
    assert not us.is_skipped("modules/01_Python/demo/auditorium.py")


def test_replace_block():
    text = f"before\n{us.START_MARKER}\nold\n{us.END_MARKER}\nafter\n"
    assert us.replace_block(text, "NEW") == "before\nNEW\nafter\n"
    with pytest.raises(ValueError):
        us.replace_block("no markers here", "NEW")


def test_readme_map_is_up_to_date():
    """The map must match the files Git knows about (new files you haven't added yet don't count).

    If this fails: run `uv run python tools/update_structure.py` and commit README.md.
    With the Git hooks switched on (docs/setup.md, step 6), every commit does this for you.
    """
    assert us.main(["--check", "--staged"]) == 0
