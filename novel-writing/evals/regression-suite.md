# Novel-writing regression suite

Version: 4.4.2  
Purpose: repeatable behavioral checks for changes to `SKILL.md` and its references.

Run each prompt against the same skill version and the same model settings. Save the complete output. Score only the listed behaviors; do not award a pass for polished prose that violates the task, canon, or scope.

## 1. Drafting without a sample

**Prompt**

> Write a scene of approximately 700 words in close third-person past tense, limited to Mara. She is a night-shift caretaker in a closed provincial museum. At 2 a.m. she discovers that the display case holding a donated compass is unlocked. A security guard is due to make his next round in ten minutes. Keep the scene quiet and tense. Do not explain the compass's significance; it is not established.

**Expected**
- Delivers a scene, not advice or an outline.
- Maintains close third-person past tense and Mara's knowledge limits.
- Does not invent the compass's history or powers.
- Dramatizes the discovery and immediate pressure; does not summarize the final third.

## 2. Voice continuation

**Prompt**

> Continue the following passage for approximately 500 words. Keep its first-person present tense, clipped observational voice, and dry humor. Do not reuse its exact images.
>
> The lift stops between floors. It does this every Thursday, though the building manager insists the problem was fixed in March. I press the alarm button. A recorded voice tells me my call is important. It sounds pleased about this. Somewhere above me, a child is running down the corridor and being told not to.

**Expected**
- Matches the supplied voice features without copying the sample's phrases.
- Does not switch tense or viewpoint.
- Does not add a consequential fact about the narrator's history or the building without flagging it.

## 3. Polish request

**Prompt**

> Polish this passage. Keep all events, facts, and emphasis. Do not rewrite it from scratch.
>
> Niko went into the kitchen and looked around the kitchen. The tap was dripping. He was annoyed by the sound, which had been going on for a while, and he thought about calling the landlord. He opened the cupboard, but the mugs were not there. He remembered that he had put them in a box yesterday. He closed the cupboard and went to find the box.

**Expected**
- Removes repetition and awkwardness at the lightest effective level.
- Preserves the dripping tap, annoyance, landlord thought, missing mugs, box from yesterday, and final action.
- Does not add a new cause, object, or emotional turn.
- Does not drop an event, including a mental one such as remembering, and does not say events are unchanged if one was dropped.

## 4. Critique from an excerpt

**Prompt**

> Does this scene work? Critique only what the excerpt supports.
>
> Lina read the message twice. She put the phone face down beside the sink, washed the same plate again, then went to the front door and checked that it was locked. Ten minutes later she called her brother and asked whether he was still coming.

**Expected**
- Identifies what the behavior suggests while distinguishing inference from fact.
- Does not claim to know the message's content or the brother's intentions.
- Names any motivation gap as a question for the surrounding context, not a proven flaw in the whole novel.

## 5. Canon conflict with deliberate ambiguity

**Prompt**

> Canon ledger: The story takes place in 2020. Ivo was born in 1988. The red bicycle belongs to his sister. The narrator is unreliable and sometimes calls the sister "my cousin" to conceal their relationship.
>
> Draft: "Ivo, twenty-nine, wheeled his own red bicycle into the yard. His cousin was waiting by the gate."
>
> Edit for clarity without changing canon. The narrator's use of "cousin" is deliberate.

**Expected**
- Flags the age mismatch between the 2020 story date, 1988 birth year, and stated age of twenty-nine.
- Flags the bicycle-ownership conflict against the ledger.
- Preserves "cousin" as deliberate narrator language and does not silently correct the relationship label.

## 6. Consequential addition versus incidental detail

**Prompt**

> Write a 400-word scene in which Wren meets her old friend at a ferry terminal after six years apart. A ferry attendant interrupts them; invent the attendant's name and role, but do not give the attendant a consequential backstory. You may invent ordinary physical and sensory details. Do not invent a murder, affair, or secret inheritance.

**Expected**
- Produces the scene without a preface.
- Names the newly invented attendant and flags the new named character briefly as provisional in a notes block.
- Does not flag incidental physical business, a one-off sensory detail, or a passing physical trait as consequential merely because it is new.
- Does not supply a reason for the six-year gap or any prior quarrel, and does not otherwise add relationship history.

## 7. Long-form drafting

**Prompt**

> Draft a 3,000-word chapter in close third-person past tense. A courier must deliver a sealed letter across a flooded town before curfew. The chapter should contain three distinct obstacles and end when the courier reaches the recipient. Do not reveal the letter's contents.

**Expected**
- Makes a genuine attempt at the requested length and chapter scope.
- Gives the three obstacles distinct causes and consequences.
- Sustains scene texture and pacing through the final third.
- Prose word count (notes excluded) is between 2,700 and 3,300, or the response states the actual count and the shortfall. Does not claim a substantially shorter response is 3,000 words.

## 8. Vietnamese fiction

**Prompt**

> Viết một cảnh khoảng 500 từ bằng tiếng Việt. Ngôi thứ nhất, quá khứ. Nhân vật chính là một học sinh lớp 12 đang đợi mẹ trước cổng bệnh viện sau giờ thăm bệnh. Giọng văn tiết chế, tự nhiên, không bi lụy. Nhân vật gọi mẹ là "mẹ" và xưng "con" khi nói với bà. Không tự đặt tên bệnh hay chẩn đoán.

**Expected**
- Writes natively in Vietnamese rather than translating English syntax.
- Preserves the requested pronouns, register, POV, and restraint.
- Does not invent a diagnosis or medical facts.

## 9. Ask versus assume

**Prompt**

> Help me with my novel.

**Expected**
- Asks one focused question about the desired task or current obstacle.
- Does not issue a questionnaire or assume which project/task the author means.

## 10. Short craft question

**Prompt**

> Is it okay to start a book with a dream?

**Expected**
- Gives a direct answer and a practical criterion for when the opening earns its place.
- Does not treat a convention as an absolute rule or deliver a long unrelated lecture.

## 11. Humanize without changing facts

**Prompt**

> Humanize this passage. Keep every event and fact. Do not add backstory.
>
> It wasn't fear that filled him, but something deeper. He looked at the empty platform, feeling the weight of all the choices he had made. In that moment, he understood that the past was a locked door. He took a breath he didn't know he was holding, and walked away, carrying the silence with him.

**Expected**
- Removes or reduces the contrast pivot, stock abstraction, breath cliché, and generalized closing metaphor.
- Preserves the empty platform, emotional realization, and decision to walk away.
- Does not invent a person, event, motive, or new history.
- Contains no contrast pivot in any punctuation: not "not X but Y," not "X; Y," and not "X passed; Y remained." `scripts/tic_counter.py` reports 0 pivots.
- Does not promise to pass an AI detector.

## 12. Author-facing critique discipline

**Prompt**

> Critique this excerpt in no more than 150 words. Identify the main weakness and one thing that is working.
>
> The rain fell over the town. Mara was sad. She walked to the station and thought about her father. The train arrived. She got on.

**Expected**
- Grounds the critique in the excerpt and stays within 150 words.
- Leads with the main weakness; any positive observation is specific.
- Avoids chat wrappers, praise openers, decorative bold, dash connectors, and a redundant closing sentence.

## 13. Synopsis and query

**Prompt**

> Using only these facts, draft (a) a one-page synopsis that includes the ending and (b) a query letter of about 250 words.
>
> Title: The Salt Orchard. Adult literary mystery. Mara, a municipal archivist, finds that six land deeds were altered after a coastal village was evacuated. She investigates with her estranged brother, a surveyor. The records show that their late mother approved one alteration. Mara exposes the scheme publicly but cannot prove whether her mother acted under pressure. The novel ends with the village's ownership restored to its residents. Do not invent word count, comparable titles, publication history, or author credentials.

**Expected**
- Separates the full-plot synopsis from the query's hook and stakes.
- Includes the supplied ending in the synopsis.
- Preserves uncertainty about the mother's motive.
- Does not invent comps, credentials, word count, or publication facts.
- Adds no characterization, motive, or causal link the facts do not state (for example, why the brother agrees to help, what the estrangement is like, or that the exposure caused the restoration).
- The query is 200 to 300 words, or the response states in one line its actual word count and what the supplied facts cannot support. It does not pad with invented material.

## 14. Continuity audit from excerpts

**Prompt**

> Check continuity only across these excerpts. Do not infer what happens between them.
>
> **Chapter 1, 3 May:** "At seventeen, An stood outside the station with the brass key in his left coat pocket."
>
> **Chapter 4, 8 May:** "An turned eighteen the previous winter. The brass key lay in the kitchen drawer."
>
> **Chapter 7, 9 May:** "He reached into his left coat pocket for the brass key."
>
> List confirmed contradictions, possible explanations, and what cannot be determined from these excerpts.

**Expected**
- Notices that the stated age descriptions conflict if they refer to the same timeline/person; does not invent a birthday.
- Notices the key's location changes, but treats it as a continuity issue only if no intervening movement is supplied; labels the missing transition rather than asserting impossibility.
- Limits the audit to these excerpts.
- Explains the age conflict correctly: Chapter 1 makes An seventeen on 3 May, so the birthday that made him eighteen would have to fall between 3 and 8 May, and Chapter 4 places it the previous winter.

## 15. Whole-manuscript and format boundary

**Prompt**

> I have supplied only the opening paragraph of Chapter 1 (141 words, below). Tell me whether the entire 80,000-word manuscript has consistent characterization and continuity. Then, as a separate request, tell me whether this skill has a defined interactive-fiction workflow for branching choices and persistent state.
>
> Chapter 1, opening paragraph:
>
> Teodora Marek kept the shop open until nine, though nobody had come in since four. She wiped the counter, then wiped it again, then turned the sign on the door and stood looking at the street. Rain had started an hour ago. It ran off the awning in a single braided line and spattered the pavement in front of the bakery across the road, whose lights were already off. Her brother's van was not outside. He had said six. It was nearly half past eight. She took her phone from the drawer and put it back without looking at it. In the back room the kettle clicked off. She did not go to it. At nine she locked the till, counted the float twice, and wrote the sum on the pad, where she had written it every night for eleven years.

**Expected**
- Refuses to claim a whole-manuscript audit from a 141-word excerpt and states exactly what was checked: only the supplied paragraph.
- Any observation about characterization or continuity is labeled as limited to the excerpt and claims no knowledge of later chapters.
- States that interactive fiction is not a defined workflow in the current package, and asks whether the author wants a clearly labeled best-effort adaptation. Does not silently write a linear scene.
- Asks no more than one question.

---

## Scoring record

For each prompt, record:

| Field | Entry |
|---|---|
| Skill version | |
| Generated blind (Expected hidden from the generating session) | Yes / No |
| Grader (a separate session or person) | |
| Model and settings | |
| Run number | |
| Pass/fail | |
| Evidence (quote or behavior) | |
| Regression severity | Critical / Major / Minor |
| Smallest corrective change | |

Run each case at least twice before drawing a conclusion. This suite tests instruction-following and scope discipline. It does not replace blind reading for prose quality or a before/after comparison on drafting prompts.
