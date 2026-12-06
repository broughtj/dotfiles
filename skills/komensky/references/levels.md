# The three levels

`--introductory` (default), `--intermediate`, `--advanced`.

## The level names the reader, not the source

The source fixes the content. The level fixes who is being taught it, and so
where the notes start, how fast they go, how deep they go, and what they leave
out. A chapter of a graduate text can be taught at the introductory level. A
chapter of a first-year text can be taught at the advanced level. Neither is a
contradiction: the first builds the missing ground and keeps to the spine of
the chapter; the second takes the ground for granted and spends its time on
why the results hold and where they stop holding.

Before planning, write one sentence that names the reader for this run:
"someone who has had calculus and a first statistics course but has never
priced a derivative." Put that sentence in the notes' opening section. Every
later decision about what to explain is checked against it.

## What each level changes

| | Introductory | Intermediate | Advanced |
|---|---|---|---|
| **The reader** | Meeting the subject for the first time. Has general schooling in the area but not the source's own prerequisites. | Has had the first course. Knows the vocabulary and the standard results, has not seen this material. | Fluent in the field. Could read the source alone and wants what a careful second reading gives. |
| **After the notes, the reader can** | Say what each idea is and what it is for, and work a standard example. | Derive the results and apply them to a problem not in the source. | Say exactly when each result holds and why, what breaks it, and how it sits in the literature. |
| **Prerequisites** | Taught in the notes, briefly, at the point of first use. | Named, with a one-line refresher. | Named only. |
| **The case that opens a lesson** | A full numerical case, small enough to check by hand. | A motivating problem the result will solve. | The question the result answers, in a paragraph. |
| **Mathematics** | One new symbol at a time. Every formula also said in words. Every algebra step shown. | Derivations in full, routine algebra compressed. Formulas glossed when the reading is not obvious. | The source's rigor or better. Assumptions stated before results. Gaps in the source's arguments filled or flagged. |
| **Why it is true** | A plausibility argument and a numerical check. Proofs left out, and said to be left out. | The derivation. Proofs where the proof teaches a technique. | The proof, the role of each assumption in it, and a case where a dropped assumption breaks the result. |
| **Coverage** | The spine of the source. Side topics and refinements are named and deferred. | The whole source except what it marks optional. | All of it, including footnotes, technical notes, and what the source leaves as an exercise. |
| **Worked examples** | Two per idea: one worked in full, one for the reader to try with the answer at the end. Small numbers. | One per idea, of realistic size, then a variation. | Edge cases and counterexamples. Fewer routine ones. |
| **What code is for** | Making the idea visible: compute the worked example, draw the picture, simulate the claim. Every line explained. | Building the method from its parts so the parts are seen, then comparing with a library result. | Experiment: stress an assumption, check a theorem numerically, reproduce a table or figure, go one step past the source. |
| **Check questions and exercises** | Recall and routine application. Full solutions. | Application and derivation. Answers for all, full solutions for most. | Prove, extend, criticize. Hints, and solutions to a selection. |
| **Voice** | Patient. Second person. Short sentences. | Brisk. Second person. | Compressed. A colleague's register. |
| **Length** | Often longer than the part of the source it covers. | About the length of the source. | Shorter than the source, and denser. |

The shape of a lesson is the same at all three levels (SKILL.md, "The shape of
a lesson"). The level changes the size of each part, never the order. A
concrete case still comes before the abstraction at the advanced level; it is
just a paragraph instead of a page.

## Calibrating

**Find the gap.** List what the source assumes its reader knows. List what this
level's reader knows. The difference is what the notes must supply before the
source's own content can start. At the introductory level the gap is usually
the largest part of the work and the part most often skipped.

**Introductory is not shallow.** It is slower and narrower. What it covers it
covers correctly, with the real definitions and the real formulas. It never
teaches something that will have to be unlearned later. If a simplification is
used, the notes say that it is one and what the full statement adds.

**Advanced is not obscure.** It assumes more and covers more. It is written as
plainly as the introductory notes. Density comes from leaving out what the
reader already has, never from harder sentences.

**When the source is easier than the level.** Advanced notes on an elementary
chapter spend their time on what the chapter takes on trust: where its
formulas come from, which assumptions are doing the work, what the standard
treatment in the literature adds.

**When the source is harder than the level.** Introductory notes on a hard
chapter pick the spine: the three to six ideas the chapter cannot do without.
Everything else is named in "Beyond these notes" with its section and page, so
the reader knows it exists and where it is.

## Hearing the level in words

The flag may be given in words. Honor the words as readily as the flag.

| The user says | Level |
|---|---|
| "for beginners", "first time through", "for my undergraduates", "assume nothing" | introductory |
| "they've had the first course", "for master's students", "skip the basics" | intermediate |
| "for PhD students", "graduate level", "rigorous", "with the proofs" | advanced |

If the user names an audience without a level ("for my DATA 5690 students"),
look for earlier notes for the same course and match their level. If nothing
settles it, use introductory and say so in the report.

Two levels of the same source can sit side by side. The file stem carries the
level for the two non-default ones (SKILL.md, "File naming").
