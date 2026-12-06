# komensky

Teaching notes on any reference, as an executable Quarto notebook. Claude
plays Jan Amos Komenský (Comenius) and teaches the content of a chapter,
paper, or set of files didactically: in order, from the known to the unknown,
a concrete case before every rule, worked examples, figures, questions to
check yourself, and exercises with answers.

It is the counterpart of `socrates`. Socrates asks and never tells. Komenský
tells, shows, and then has you practice.

## Use

```
/komensky "Chapter01.pdf"
/komensky --intermediate "Chapter01.pdf"
/komensky --advanced "paper.pdf" --sections 3-5
/komensky "ch04.pdf" "ch05.pdf"
/komensky "ch04.pdf" "ch05.pdf" --each
/komensky "notes.md" --no-code
/komensky https://example.org/some-essay
```

Or just ask: *"write teaching notes on chapter 3 for beginners"*.

| Flag | Effect |
|---|---|
| `--introductory` | The default. The reader is meeting the subject for the first time. |
| `--intermediate` | The reader has had the first course. |
| `--advanced` | The reader is fluent and wants the rigor, the limits, and the connections. |
| `--pages A-B`, `--sections A-B` | Teach part of a long source. |
| `--out DIR`, `--stem NAME` | Where the notebook goes and what it is called. |
| `--each` | Several files: one notebook per file instead of one for all. |
| `--no-code` | Prose, mathematics, and tables only. |
| `--lang NAME` | A language other than Julia. |

Say them in words if you prefer: "for my undergraduates", "with the proofs".

## The levels

The level names the reader, not the source. A graduate chapter can be taught
at the introductory level; the notes then build the missing ground and keep to
the spine of the chapter.

| | Introductory | Intermediate | Advanced |
|---|---|---|---|
| The reader | First meeting with the subject | Has had the first course | Fluent in the field |
| Prerequisites | Taught | Refreshed | Named |
| Why it is true | Plausibility and a numerical check | The derivation | The proof and its assumptions |
| Coverage | The spine | The whole source | All of it, footnotes included |
| Code is for | Making the idea visible | Building the method from its parts | Experiment |

## What comes out

```
<stem>/
  <stem>.qmd      the notebook; Julia cells run when it is rendered
  <stem>.html     self-contained, no sidecar folder
  <stem>.pdf      Typst
```

In a repository that keeps notes as `notes/<stem>/<stem>.qmd` the folder goes
under `notes/`. Otherwise it goes beside the source. The intermediate and
advanced versions add the level to the stem, so all three can sit together.

Every set of notes has the same sections: where we are going, what you need
first, the whole in brief, five to nine lessons, putting it together, what to
remember, exercises, answers, and what was left out. Every lesson has the same
shape: the question, a case first, the idea, why it is true, a worked example,
a figure or computation, a common mistake, check yourself, and the takeaway in
one sentence.

## Code

Julia, always, unless you ask for something else. Code is in the notes only
when the reader learns something about the subject by running it. Each cell
has to pass one test: *after running this, the reader sees that ___.* Clarity
comes before speed, generality, and idiom. Names follow the source's notation
and the code mirrors the mathematics line for line. A chapter that needs no
code gets none.

The source's worked examples are recomputed in cells. If a computation and a
printed number disagree, the notes say so and the report leads with it.

## Requirements

- Quarto 1.4 or later (inline `{julia}` expressions and the Typst format).
- A Julia Jupyter kernel: `julia -e 'using Pkg; Pkg.add("IJulia")'`.
- `Plots` in that kernel's environment, and `Distributions` for notes on
  probability or statistics.
- `pdftotext` and `pdftoppm` (poppler) for the render checks.

## Install

Symlink this folder so edits take effect at once:

```sh
ln -sfn "$PWD/komensky" ~/.claude/skills/komensky
```

Or copy it: `cp -r komensky ~/.claude/skills/komensky`.

## What's in the box

| Path | |
|---|---|
| `SKILL.md` | The workflow, the shape of a lesson, the conduct rules |
| `references/didactic-principles.md` | Twelve rules from Comenius's *Great Didactic*, in Keatinge's wording, with what each means on the page |
| `references/levels.md` | What each level changes and how to calibrate |
| `references/julia-for-teaching.md` | The test for a cell and the rules for teaching code |
| `references/quarto.md` | Kernel, placement, portable constructs, gotchas, render checks |
| `templates/notes.qmd` | The notebook skeleton and house YAML |

## Design notes

The skill is built as the mirror of `socrates`. That one has a private map of
the reading and a rule never to reveal it. This one has the same map and a
rule to lay it out in the best order for a learner. Farnsworth's rules of
engagement govern the first; Comenius's principles of facility and
thoroughness govern the second.

The level is a property of the reader and not of the source, which is why it
is a flag and not something inferred from the file. The same chapter can be
run three times.

Answers sit in their own section at the end, not in collapsed boxes under each
question, because a collapsed box is printed open in the PDF.

Pairs with `socrates` (run it on the same source afterwards to find out what
stuck), `reading-guide` (about the text itself: its argument, its weak points,
its errata), and `slides` (a deck from the same source, or from these notes).
