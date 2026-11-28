# Template: starting a TouchDesigner project

Copy this layout whenever you start something new, in this repo or in your thesis repo:

```text
my_installation/
├── my_installation.toe     the project (binary - commit it, but keep the logic below)
├── scripts/                Python, each file linked to a DAT (File + Sync to File)
│   ├── chopexec_*.py
│   └── show_ext.py
├── media/                  small images or sounds only (< 5 MB each; big video stays out of Git)
└── README.md               what it does, how to run it, a diagram (00_Foundations template)
```

## A network shape that stays readable

Lay the network out **left → right** in three zones, and end every zone with Nulls that have clear names:

```text
 IN                         PROCESS                          OUT
 osc_in ─► select ─► lag ─► null_hand ─► logic ... ─► null_scene ─► out_visual  (→ Window COMP / projector)
 serial1 ─► sensor_values ─► null_sensors                     null_to_arduino ─► chopexec ─► serial1
```

- `null_*` at the end of every chain; parameters and scripts point only at Nulls.
- `out_*` for final images.
- Group related parts in a **Base COMP** once a zone gets big (select the operators → right-click → *Collapse Selected*).
- Add a short **Text DAT** note ("Annotate" works too) where something is clever or fragile. Future you will forget why.

## The two script templates

| File | Use it for | Link it to |
|---|---|---|
| [`scripts/chopexec_template.py`](scripts/chopexec_template.py) | doing something when a channel changes or crosses 0 (triggers, cues, sending to the Arduino) | a **CHOP Execute DAT**: set its CHOP, switch on the triggers you use |
| [`scripts/extension_template.py`](scripts/extension_template.py) | a component with its own methods and memory, e.g. a cue list with `Next()` and `Reset()` | a Text DAT inside a **Base COMP**, used by the COMP's Extensions page |

To use one: copy it into your project's `scripts/` folder, rename it (`chopexec_keys.py`), then on the DAT's **File** page set **File** to that path and **Sync to File** On. Paths are relative to the `.toe` file's folder.

## Start-of-project checklist

- [ ] `.toe` saved inside the repo folder, with a clear name
- [ ] Preferences: *Increment Filename on Save* and *Create Link Filename on Save* off
- [ ] `scripts/` folder; every script DAT synced to a file
- [ ] in/out ports noted in the README (OSC 7000, serial 115200, …)
- [ ] first commit made, *before* it gets complicated
