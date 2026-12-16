# Plot-State Management

Purpose: preserve the novel's evolving story state without turning project memory into a second manuscript. This file defines how to maintain `project/PLOT_STATE.md` and how to load it efficiently.

## 1. What belongs in plot state

Track information that may affect future drafting, continuity, suspense, or author decisions:
- Future plans and unwritten events, including rough sequence and prerequisites.
- Active, paused, resolved, abandoned, or intentionally unanswered plot threads.
- Mysteries and conspiracies: suspected actors, motives, schemes, causal explanations, and competing theories.
- Setup and payoff: planted details, intended returns, payoff windows, and status.
- Open decisions: choices not yet made, options, and consequences already discussed.
- Knowledge and misbeliefs: what the reader and relevant characters know, suspect, believe, or falsely believe.
- Constraints that future developments must respect.

Do not record every brainstorm. Add an item only if it may matter later, the author asks to preserve it, or forgetting it could cause a continuity error.

## 2. Separate author intent from story-world belief

A conspiracy theory can be an author-level explanation or a character's suspicion. Label the owner explicitly.

- **AUTHOR PLAN:** author intends this to be true or to happen, but it has not appeared in the manuscript.
- **CHARACTER THEORY:** a character suspects it; it may be wrong.
- **READER THEORY:** a possible reader interpretation, not confirmed.
- **ASSISTANT OPTION:** an idea suggested by the assistant; never treat as author intent until accepted.
- **OPEN QUESTION:** no decision has been made.
- **CANON REVEAL:** established truth after author confirmation or approved manuscript evidence.

Never convert one category into another without evidence or confirmation. A planned twist is not a canon reveal. A character's theory is not objective truth. An assistant suggestion is not a plan.

## 3. Recommended compact file

Create `project/PLOT_STATE.md` only when the project has enough moving parts to benefit from it. For a short story or simple project, use a smaller section in the canon ledger instead.

```markdown
# PLOT STATE
Project:
Last updated:
Manuscript position: [latest completed chapter/scene]

## Current direction
[One to three sentences: present conflict and immediate narrative direction.]

## Author plans — not yet on-page
- [P-01] [Planned event/reveal] | Target: [chapter/phase/unknown] | Prerequisite: [...] | Status: PLANNED
  - Must remain true: [...]
  - Flexibility: fixed / flexible / tentative

## Active threads
- [T-01] [Question/conflict] | Status: active / paused / resolved / abandoned
  - Last development:
  - Possible or intended payoff:
  - Relevant characters:

## Mysteries, conspiracies, and theories
- [M-01] [Claim or hidden explanation] | Owner: author / character / reader
  - Status: THEORY / OPEN / PLANNED / CANON
  - Evidence established:
  - Evidence against / alternatives:
  - What is deliberately concealed:
  - Reveal constraints:

## Open decisions
- [D-01] [Decision still pending]
  - Options considered:
  - Trade-offs:
  - What depends on this decision:
  - Blocking next chapter? yes / no

## Setups and payoffs
- [S-01] [Seed/detail] | Introduced: [chapter] | Intended return: [...] | Status: planted / developing / paid off / dropped

## Knowledge changes
- [Character/reader] now knows / suspects / falsely believes: [...]
- Update only when knowledge changes or a secret is exposed.

## Continuity constraints
- [Only constraints that materially affect upcoming plot.]

## Recently resolved or retired
- [IDs and one-line outcome; archive or remove when no longer useful.]
```

This is a working index, not a detailed synopsis. Refer to character, world, and timeline files instead of duplicating their contents.

## 4. Update protocol

After a chapter, scene, planning discussion, or author correction:
1. Identify only new or changed information.
2. Classify each item using the categories above.
3. Add, amend, resolve, or retire the relevant ID.
4. Record the source: author statement, chapter/scene, or assistant proposal.
5. Check whether the change affects another thread, planned event, secret, character knowledge, timeline, or setup.
6. Preserve uncertainty. If the author has not decided, leave it OPEN or PROVISIONAL.
7. Keep entries concise. Prefer one factual sentence over a paragraph of speculation.

Do not update a record merely because the assistant generated an idea. Add it as ASSISTANT OPTION only when useful to preserve and clearly mark it as unapproved.

If a chapter contradicts a plan, do not silently rewrite the plan or manuscript. Mark the conflict and apply the project's precedence rules. An author-approved manuscript event may supersede an earlier plan; retain the old plan only if its history matters.

## 5. Efficient loading

When continuing, outlining, revising, or checking an ongoing plot, read `PLOT_STATE.md` if supplied. Then read only relevant canon entries and character/world/timeline records, the most recent chapter summary, and the actual manuscript passage needed for exact continuity.

For a scene that does not touch the larger plot, load only immediate continuity and relevant character facts. For a mystery reveal, also load the relevant mystery entry and knowledge states. For a timeline-sensitive sequence, load the relevant timeline segment.

Do not load the full chapter log, all character sheets, or every past chapter unless the task requires a broad audit. If no plot-state file exists, do not invent its contents. Build one from available information only when the author asks for project tracking or ongoing complexity makes it useful. Mark uncertain entries clearly.

## 6. Compact handoff

A useful new-session handoff contains: current manuscript position; current direction; relevant canon and constraints; planned events affecting the next task; active mysteries/threads relevant to it; unresolved decisions that shape or block it.

Do not paste the entire plot-state file if a small relevant extract will do.
