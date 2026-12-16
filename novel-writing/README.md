# Novel Writing Skill, Version 4.5.0

A fiction-writing skill for novels, novellas, serials, and short fiction. It supports story development, drafting, voice matching, editing, critique, continuity, and compact project memory. It also triggers for requests to humanize fiction or author-facing text that sounds robotic or AI-written.

## Structure
- `SKILL.md` contains the required skill metadata and core behavior, including selective reference routing.
- `references/` contains task-specific methods. Load only the references relevant to the current task.
- `references/plot-state-management.md` explains how to track future plans, unresolved threads, conspiracies, and theories without confusing them with canon.
- `templates/PLOT_STATE.template.md` is used only when creating a project's plot-state file.
- `modules/` contains optional genre guidance. Read only the applicable module.
- `scripts/` and `evals/` support skill maintenance and testing; do not load them during ordinary writing sessions.

## Project records
For an ongoing novel, use a small `PROJECT_INDEX.md` to identify authoritative files and loading instructions. Add `PLOT_STATE.md` when the story has enough future plans or unresolved threads to need it. Keep confirmed canon in the canon ledger and future or uncertain material in plot state. Do not create every suggested file for a small project.

## Prose standards
Prose tics are diagnostic signals, not universal quotas. The skill does not ban rhetorical devices or impose punctuation limits on fiction. It prioritizes specificity, narrative voice, continuity, and reader comprehension. Author-facing notes and replies follow a stricter style discipline.

## Draft quality control
Fiction drafts receive a verification pass proportionate to their length and complexity. Short continuations get a focused check; long or multi-scene drafts receive a complete second read and targeted pattern search. This is separate from the full revision workflow used for explicit editing or audit requests.

## Testing and package validation
Use `evals/regression-suite.md` for behavioral regression tests. Run `python evals/test_check_outputs.py` for evaluator tests, `python scripts/test_tic_counter.py` for counter tests, and `python scripts/validate_package.py` to check metadata, references, README formatting, and manifest completeness. Do not load these files during ordinary fiction tasks.
