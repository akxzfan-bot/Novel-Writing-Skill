# Changelog

## v4.5.0: Diagnostic accuracy, package validation, and TOC alignment

- `scripts/tic_counter.py`: fixed `words()` so markdown rules (`---`) and standalone `--` are not counted as words; fixed `scene_endings()` to skip italicized or bolded `*Notes*` / `**Change note**` blocks; added `prose_words` (excluding trailing notes blocks) to support the 1,500-word draft count check; added `paragraph_length_mean` and `paragraph_length_variation` to diagnose uniform-paragraph pacing. Added 4 unit tests in `scripts/test_tic_counter.py`.
- `scripts/validate_package.py`: added cross-file version consistency checks (`SKILL.md`, `README.md`, `MANIFEST.md`), frontmatter description length validation (<= 1,024 chars), `## Contents` TOC consistency checks in `references/`, and package-wide internal file path verification.
- `SKILL.md` and `references/`: removed the leftover "Example E" label in `SKILL.md` section 13 and updated `references/evaluation-protocol.md`; fixed the section 2 TOC mismatch and stale `em dash count` phrasing in `references/prose-craft.md`; added missing section 10 to the TOC in `references/humanize-prose.md`.

## v4.4.1: Mandatory second-pass verification

- Added a mandatory two-pass drafting procedure to `SKILL.md`: draft first, then re-read the complete generated fiction to verify continuity, causality, POV, character knowledge, scene clarity, pacing, dialogue, prose quality, and scene purpose.
- Added targeted correction and post-correction checks, while explicitly protecting effective passages and authorial voice from unnecessary rewriting.
- Clarified that this focused drafting check is not the full nine-pass revision workflow; comprehensive passes remain for explicit editing, revision, and audit tasks.
- Added second-pass verification items to `references/chapter-checklist.md` and clarified the distinction in `references/revision-and-quality-control.md`.

## v4.3: Corrections from regression run 1 of v4.2

Each item names the finding in the v4.2 run and where it is fixed.

- Example E (SKILL.md) had gained a contrast pivot in v4.2 ("The anger had passed; the older hurt remained."), which the counter missed and which also asserted that anger existed when the original says it did not. The revision now keeps "not angry" as a plain statement, has no pivot in any punctuation, and says what was dropped. v4.1's Example E did not have this pivot, so v4.2 regressed it. `references/evaluation-protocol.md` and case 11 now test for pivots in every punctuation form.
- Example C says "Introduced" instead of "Established," matching its "provisional" label.
- `scripts/tic_counter.py`: curly quotes and apostrophes are normalized before matching (v4.2 missed "wasn’t" and "couldn’t help but"); pivot patterns now cover semicolon and colon forms, "was/is not X; it was Y," and "X passed; Y remained"; one pivot found by two patterns counts once; triad candidates, short paragraph closers, and the final sentence of each scene are listed for a reader to judge. Two false positives found while testing ("did not happen. That is..." and "does not answer: it records...") were narrowed. `scripts/test_tic_counter.py` adds 23 tests.
- `SKILL.md` section 3 and `references/long-form-drafting.md`: count the prose with a tool before delivering a draft of 1,500 words or more and revise if more than 10 percent off; do not state a word count you did not count. Run 1 delivered a first draft 14 percent short of 3,000 words without noticing.
- `SKILL.md` section 2, `references/humanize-prose.md`, `references/synopsis-and-query.md`: never supply characterization, motive, or causal links the material does not state; when the supplied facts do not support the requested length, deliver the length they support and say so. Run 1's query letter invented a relationship dynamic.
- `references/scope-and-boundaries.md`: new section on interactive and branching fiction (no dedicated workflow; say so once, ask, then label a best-effort adaptation and keep a visible state ledger). v4.2 had no such text, so case 15 passed only on the model's honesty about what it could see.
- `references/multilingual-fiction.md`: one Vietnamese bullet on collective reference ("hai mẹ con") and on complements for borrowed verb phrases, from two phrasing defects in run 1. Not reviewed by a native reader.
- `evals/regression-suite.md`: case 15 now supplies the 141-word excerpt it refers to (v4.2's prompt said Chapter 1 was supplied and attached nothing). New expectations: case 3 keeps mental events; case 6 adds no relationship history; case 7 states the prose count; case 11 has no pivot in any punctuation; case 13 adds no characterization and discloses a shortfall from 250 words; case 14 explains the age conflict correctly. The scoring record adds fields for blind generation and grader.
- `references/evaluation-protocol.md`: generation and grading are kept apart (fresh sessions that never see Expected, separate grader); Example C and E checks updated; new invented-characterization check.
- `evals/check_outputs.py` and `evals/test_check_outputs.py`: print prompts without Expected; run mechanical checks on saved outputs (PASS, FAIL, REVIEW); 14 tests check that it fails known-bad outputs.
- No genre modules or other references were changed.

## v4.2: Worked-example corrections and regression cases

- Example B now uses a grammatical substantive edit and explicitly discloses its change from reluctance to deliberate postponement, with a condition that the surrounding scene must support it.
- Example C now demonstrates flagging consequential relationship history, not an incidental physical trait. Its note labels the addition provisional rather than canon.
- Example E removes the contrast pivot and generalized aphorism without ending on a replacement aphorism or adding a new event.
- `references/evaluation-protocol.md` now describes 15 regression cases; `evals/regression-suite.md` supplies the exact prompts, fixtures, expected behaviors, and a scoring record.
- Targeted checks cover Examples B, C, and E.
- No genre modules, reference methods, or scripts were removed.


## v4.1: Humanizer integration

- New `references/humanize-prose.md` adapts the Humanizer skill's 26 patterns to fiction and to author-facing text. It adds a pattern-by-pattern table (fiction treatment versus author-facing treatment), fiction-only additions, a seven-step humanize procedure, and guidance on keeping voice, avoiding over-humanizing, and not promising detector evasion.
- Conflicts between the two skills are resolved in the table: dashes (3 per 1,000 words of narration in fiction, none in author-facing text, a sample overrides), contrast pivots (1 per 1,000 in fiction, none elsewhere), return format (revised text plus a three-line change note for fiction), facts (no new canon when editing the author's text), and quote style (follow the author).
- SKILL.md gains a routing row and trigger words for humanize requests, a second-pass search in the drafting check, stricter rules for author-facing text, a humanize edit level, a prompt-injection rule for pasted manuscripts, a no-chat-residue rule, and Example E.
- `scripts/tic_counter.py` adds AI-flavored words, -ing riders, chat-residue hits, bold spans, repeated-opening runs, and `--mode prose` for author-facing text. A dash that marks cut-off speech no longer counts in fiction mode.
- `evaluation-protocol.md` adds a humanize test and an author-facing-text test.
- Decorative bold was removed from the explanatory text of the v4 files, in line with the Humanizer's own rules. Version 3 files that v4 did not touch keep their original formatting.
- `NOTICE.md` carries the Humanizer attribution and MIT license.

# Changelog: v3 to v4

v4 responds to an audit of v3. Each item names the finding and where it was fixed.

## Prose quality (the main goal)

| Finding in v3 | Change in v4 |
|---|---|
| Prose guidance was about 4% of the package and had no mechanism | New `references/prose-craft.md`: standard, numeric tripwires, stock-phrase and default-name lists, structural tics, scene versus summary, five exemplars, silent self-check |
| Positive-only rebalancing likely weakened suppression of machine-prose habits | Section 4 of SKILL.md now states firm defaults with per-1,000-word limits, while any author sample or instruction overrides them |
| No voice-matching procedure | New `references/voice-capture.md`: voice sheet, match features not phrases, no-sample fallback, multi-voice, drift control |
| Only two before/after examples, both stock | Five varied exemplars, each with its mechanism, plus an overcorrection warning |
| No cross-genre technique (psychic distance, dialogue, openings) | New `references/pov-dialogue-openings.md` |
| Genre modules diagnosed but did not help generate | Every module gained a "Drafting techniques" section |
| No long-form drafting guidance | New `references/long-form-drafting.md`: length budgeting, segment protocol, rush-to-end control |
| Over-hedged craft advice | Principle 9 ("Decide and commit"), firm defaults, and a tighter Preference test |

## Contradictions fixed

| Finding | Fix |
|---|---|
| Flag consequential additions versus no notes after prose versus post-chapter summaries | One protocol: a short notes block (three lines at most) only when needed; ledger bookkeeping only when a ledger exists or the author asks |
| Example A critiqued a scene from a one-line summary | Example A now supplies an excerpt and grounds the critique in it |
| Three different revision orders | One canonical order in `revision-and-quality-control.md`; pipeline refers to it |
| Two ask thresholds | One ask-or-assume rule in SKILL.md section 1; manuscript-management refers to it |
| SKILL.md used the contrast pattern it warned against; Vietnamese note imposed a style | SKILL.md rewritten to follow its own tripwires; Vietnamese guidance moved to `multilingual-fiction.md` and made sample-driven |
| Fantasy module pushed against genre contract | Module now allows familiar structure and asks for distinctive execution |
| Manifest count included itself but did not list itself | Manifest lists all files |

## Weak instructions strengthened

- "Consequential" and "approved" are defined (section 2). New status: Working text. Precedence order added.
- A routing table makes reading references a step of the task.
- Edit levels are defined, and "polish" maps to the lightest level that fixes named problems, never to near-identical output.
- Critique may include one labeled illustrative line.
- Critique scores have anchors, and qualitative words are the default when scores are not requested.
- Originality guidance no longer implies Claude can verify novelty.
- Session recaps have explicit triggers, a short form, and an authority order.

## Added functionality

- `references/scope-and-boundaries.md`: short fiction, novellas, serials, fan work, "in the style of," adaptation, real people, mature material, authorship.
- `references/multilingual-fiction.md`: Vietnamese expanded, general method, starting points for other languages.
- `references/environment-and-deliverables.md`: project storage, deliverable format, no false claims of saving.
- `references/evaluation-protocol.md` and `scripts/tic_counter.py`: a way to test whether a version improves output.
- Description widened to novellas and short fiction.

## Not changed

Development pipeline stages, plot, scene, character, worldbuilding, series, and synopsis references, and both checklists keep their v3 content, apart from the edits listed above.


## v4.4: Reader-first prose and plot-state management

- Rewrote `SKILL.md` to reduce repeated process instructions, remove mechanical prose quotas, and make reference loading selective.
- Reframed prose tics as diagnostic signals rather than rules. Effective contrast, punctuation, fragments, repetition, and lyrical language are retained when they serve the scene and voice.
- Added `references/plot-state-management.md` for future author plans, unwritten events, active threads, mysteries, conspiracies, character/reader theories, setup/payoff, and undecided choices.
- Added explicit distinctions between AUTHOR PLAN, CHARACTER THEORY, READER THEORY, ASSISTANT OPTION, OPEN QUESTION, and CANON REVEAL.
- Updated manuscript management and canon-ledger templates to avoid duplicating plot state and keep each fact in one authoritative place.
- Added selective-loading guidance: do not load unrelated references, modules, evals, scripts, or complete project records by default.
- Updated README and manifest.

## v4.4.2: Restore compatibility and align quality controls

- Restored YAML frontmatter (`name` and `description`) and the humanize / de-AI trigger phrases from v4.3.
- Restored the source-fidelity safeguard across summaries, synopses, pitches, queries, critiques, continuity reports, and edits: do not invent characterization, motive, relationship dynamics, or causal links unsupported by the source.
- Restored the 1,500-word counting threshold and the ±10 percent revision tolerance; restored the three-line notes-block cap and the rule against returning near-identical edits when meaningful problems exist.
- Restored stricter author-facing response discipline and the explicit prohibition on promising AI-detector outcomes.
- Restored Worked Example E for humanizing a passage without adding facts.
- Replaced unconditional full-length second-pass review with a length- and complexity-proportionate verification procedure. Long drafts retain a full reread and targeted search for surviving patterns.
- Reconciled evaluation behavior with the prose policy: tic counts in fiction are diagnostic reviews, not universal pass/fail thresholds. Specific humanize tasks and author-facing constraints retain targeted checks.
- Updated the tic counter to report dash connectors separately and removed obsolete numerical default limits and scene-ending quotas.
- Corrected section cross-references, README line breaks, and all manifest descriptions; added a package validation script.
