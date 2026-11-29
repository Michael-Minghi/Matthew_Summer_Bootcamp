# Figures

> The repository's diagrams, drawn from code in one visual style

Every figure in this repository is drawn by a script, so you edit the script (or the data), never the SVG.

| Figure | Shows | Drawn by | From |
|---|---|---|---|
| [`system_map.svg`](system_map.svg) | how the pieces fit: camera → TouchDesigner → Arduino, and Python → Grasshopper → Rhino | `tools/draw_figures.py` | the layout in the script |
| [`weekly_loop.svg`](weekly_loop.svg) | a week in six steps: review, sessions, pull request, checks, review, merge | `tools/draw_figures.py` | the layout in the script |
| [`github_flow.svg`](github_flow.svg) | the GitHub pipeline between Michael and Matthew | `tools/draw_figures.py` | the layout in the script |
| [`../../planner/figures/timeline.svg`](../../planner/figures/timeline.svg) | the weeks as a Gantt chart, filled by the share of core tasks done | `tools/planner.py` | `planner/plan.json` |
| [`../../planner/figures/tracks.svg`](../../planner/figures/tracks.svg) | every task as a dot, by track and week | `tools/planner.py` | `planner/plan.json` |

```powershell
uv run python tools/draw_figures.py     # redraw the three docs figures
uv run python tools/planner.py update   # redraw the plan's two (the Git hook does this on every commit)
```

## The style

The figures follow the default skin of [diagram-design](https://github.com/cathrynlavery/diagram-design) (Cathryn Lavery, MIT licence), the diagram tool Michael uses for his PhD plan. Here it's drawn by a small kit of SVG primitives, [`tools/skin.py`](../../tools/skin.py), with the standard library only.

- **Warm paper and near-black ink,** with a faint dot grid: paper `#f5f5f5`, ink `#2d3142`, muted `#4f5d75`.
- **One accent,** burnt tangerine `#bf4520`, for the one thing each figure is about: TouchDesigner in the system map, the pull request in the weekly loop, the invitation in the pipeline, the crit in the plan.
- **Three kinds of type:** a serif for titles and captions (*Instrument Serif*), a sans for names (*Geist*), small upper-case mono for labels (*Geist Mono*). Where those fonts aren't installed, the figures fall back to Georgia, Segoe UI and Consolas, so text widths are estimated generously.
- **Right-angled connectors** with rounded turns, never diagonal and never crossing; everything on a 4 px grid.
- **Few elements:** at most about twelve nodes, or twelve bars, per figure.
- **Shape before colour:** a task's state is a filled, half-filled or open dot, so it reads in grey too.
- **Accessible:** every SVG has a title and a description, and every Markdown image has alt text that says what the figure shows.
