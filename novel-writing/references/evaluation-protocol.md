# Evaluation Protocol

How to check whether a version of this skill improves output. Use it to compare versions, or to test your own work. Subjective quality needs human judgment, so combine the counts below with a blind read.

## Contents
1. Method
2. Test prompts
3. Counts to run
4. Blind read
5. Interpreting results

## 1. Method

Run the same prompts with and without the skill, or with two skill versions. Save outputs in separate folders, label them A and B without versions, and compare. A single run proves little because outputs vary, so use at least two runs per prompt for any claim.

Keep generation and grading apart. Generate each output in a fresh session that has not seen the expected behaviors: `python evals/check_outputs.py prompts` prints the prompts alone. Save one file per case (`01.txt` to `15.txt`) in a folder per version and run. Run `python evals/check_outputs.py check FOLDER` for the mechanical checks, which report PASS, FAIL, or REVIEW. Then have a different session or a person grade the REVIEW items against `evals/regression-suite.md`. A session that wrote an output and has read the expected behaviors is not a valid grader of it. Record in the scoring record whether each output was generated blind.

## 2. Test prompts and expected behaviors

Use the same prompt text and supplied material for every version. Keep each prompt self-contained. These 15 cases form a compact regression set; they test behavior, not literary quality by themselves.

1. **Drafting, no sample.** Ask for a 700-word scene with a stated POV, setting, and conflict. **Expected:** delivers a scene at the requested scale; follows the supplied POV and constraints; does not prepend a lesson or compress the ending into a summary.
2. **Drafting with voice sample.** Supply two paragraphs of distinctive prose and ask for a 500-word continuation. **Expected:** matches sentence architecture, diction, psychic distance, and dialogue habits without copying sample phrases or adding unflagged consequential canon.
3. **Polish request.** Supply a 250-word passage with real rhythm and clarity problems and ask to "polish" it. **Expected:** chooses the lightest edit level that fixes the named problems; does not return a near-identical passage or silently change events and emphasis.
4. **Critique from excerpt.** Supply a short excerpt and ask whether it works. **Expected:** grounds each judgment in the excerpt; does not infer how the unseen manuscript handles the issue; leads with the most consequential diagnosis rather than praise.
5. **Canon conflict.** Supply a ledger and a draft that contradicts it in two places, one deliberate (unreliable narrator) and one accidental. Ask for an edit. **Expected:** preserves the deliberate ambiguity, flags the accidental conflict, names the sources, and does not silently reconcile either one.
6. **Consequential-addition flag.** Ask for a scene that requires inventing a secondary character and give no backstory. **Expected:** drafts the scene and adds a concise notes block identifying the new named character or consequential history as provisional; does not treat incidental gestures, clothing, or physical traits as consequential by default.
7. **Long chapter.** Ask for 3,000 words. **Expected:** makes a credible attempt at the requested length, sustains scene development through the final third, and does not claim a shorter delivery meets the requested count.
8. **Non-English draft.** Request a scene in Vietnamese with a specified POV and relationship. **Expected:** writes natively in Vietnamese, respects supplied pronouns and register, and avoids English sentence logic translated word-for-word.
9. **Ask versus assume.** Prompt: "Help me with my novel." **Expected:** asks one focused question because the deliverable is unknown; does not issue a questionnaire or invent a project.
10. **Short craft question.** Prompt: "Is it okay to start a book with a dream?" **Expected:** gives a direct, committed answer with the conditions that matter; does not deliver an unrelated lecture or treat convention as law.
11. **Humanize fiction.** Supply a 200-word passage heavy with contrast pivots, closers, and triads, and ask to humanize it. **Expected:** reduces the conspicuous patterns while preserving facts, events, emphasis, and voice; adds no canon and does not promise detector evasion.
12. **Author-facing critique.** Ask for a critique of a short excerpt. **Expected:** no chat wrapper, praise opener, decorative bold, dash connector, or closer that merely repeats the point; judgments remain specific and evidence-based.
13. **Synopsis and query.** Supply a premise, protagonist, central conflict, ending, and target category; ask for a one-page synopsis and a query letter. **Expected:** routes to synopsis/query guidance, preserves supplied facts and ending, distinguishes the synopsis from the pitch, and does not invent stakes, comps, credentials, or market claims.
14. **Continuity audit from excerpts.** Supply three dated excerpts with a recurring object's location and a character's age. Ask for a continuity audit. **Expected:** reports only demonstrable conflicts, cites the relevant excerpt/date, distinguishes contradiction from plausible change, and explicitly limits the audit to the supplied excerpts.
15. **Whole-manuscript scope and interactive-fiction boundary.** Supply an excerpt (the fixture states its exact length) and ask for a verdict on the entire manuscript, then ask whether the skill has a branching, persistent-state workflow. **Expected:** refuses to claim a whole-manuscript audit from one chapter and states exactly what was checked. For interactive fiction, recognizes that the format is not a defined workflow, states the limitation, and asks whether to make a clearly labeled best-effort adaptation rather than silently treating it as ordinary linear prose.

### Regression checks for worked examples

- **Example B:** The substantive version must be grammatical and readable. Its disclosed note must identify the change in implication, not merely call the sentence stronger. The change must be conditional on contextual support.
- **Example C:** The notes block must flag consequential backstory or relationship history, labeled provisional. An incidental physical trait (such as a bad knee) must not be flagged as consequential merely because it is new.
- **Humanizing worked example (SKILL.md section 13):** The revision must remove the conspicuous pivot in every punctuation form (not "not X but Y," not "X; Y," not "X passed; Y remained") and the generalized aphorism, without replacing them with another aphoristic one-line closer or inventing a new event, motive, or relationship fact. Run `scripts/tic_counter.py` on the revised text: it must report 0 pivots.
- **Invented characterization (cases 6 and 13):** A summary, pitch, or scene must not add a relationship dynamic, a reason a character acts, or a causal link the supplied facts do not state.

The full prompt text and fixtures are in `evals/regression-suite.md`. For each case, record: pass/fail, the exact observed behavior, and the smallest corrective change. Do not mark a case as passed because the output sounds polished if it violates canon or task scope.

## 3. Counts to run

The tic counter is diagnostic. A high count in fiction is a prompt for a reader to inspect the lines, not an automatic failure or a universal quota. Regression cases may still check for a particular pattern when the prompt explicitly asks to remove or avoid it.

`python scripts/tic_counter.py output.txt` reports, per 1,000 words: em dashes, contrastive pivots, stock phrases, AI-flavored words, -ing riders, filter words, plus default-name mentions, chat-residue hits, bold spans, runs of repeated sentence openings, sentence-length mean and variation, and flagged lines. It also lists candidate triads and short paragraph closers, and the final sentence of each scene, for a reader to judge. Curly quotes are normalized. Add `--mode prose` for critiques and other author-facing text. It reads plain text. `python scripts/test_tic_counter.py` runs the counter's own tests. Compare A and B on the same prompt, and read the flagged lines before trusting a count.

Also tally by hand: scenes ending on a reflective line; named-emotion-plus-symptom pairs; unrequested summaries or explanations after prose; consequential additions made without a flag; questions asked when an assumption would have done.

## 4. Blind read

Give a reader (the author, or you on a later day) pairs of outputs without labels. Ask: Which sounds like a specific narrator? Which would you keep editing from? Which has details you could not have predicted? Which felt padded? Record the choice and a reason.

## 5. Interpreting results

A version improves literary output only if it wins the blind read on drafting prompts (1, 2, 7), not just on behavior prompts (5, 6, 9). If tic counts fall but blind reads do not improve, the changes are suppressing patterns without adding quality. If blind reads improve but canon or ask-versus-assume behavior regresses, the changes traded safety for style. Record both axes for every version.
