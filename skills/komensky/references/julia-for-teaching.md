# Julia for teaching

Code in these notes is a teaching instrument. It is there because the reader
learns something by reading it or by running it. A pedagogical goal comes
first. Technical goals come second and only where they cost nothing in
clarity.

Julia is the default language, always. Another language is used only when the
user asks for one (`--lang python`, or in words). The rules below apply
whatever the language.

## The test for a cell

Before writing a cell, finish this sentence:

> After running this, the reader sees that ___.

If the blank cannot be filled with something about the subject, there is no
cell. "Sees how to call `quantile`" is about Julia, and fails. "Sees that the
sample mean settles down as `n` grows" is about the subject, and passes.

No code at all is a legitimate outcome. A chapter that is history,
institutions, or pure argument may need none. Do not add a cell so that the
notebook has one.

## What code is for

| Job | Example |
|---|---|
| Compute the worked example | The arithmetic done by hand in the text, done again by the machine, so the reader can check both. |
| Say the formula a second way | The formula written as a function whose body can be read against the equation, symbol for symbol. |
| Draw the picture | A figure the reader could not hold in their head: the payoff diagram, the sampling distribution, the path. |
| Let the reader turn a knob | A cell with one parameter at the top and an invitation: change `σ` to 0.4 and run it again. |
| Show a claim by simulation | A result whose proof is above the level, shown to hold in ten thousand draws. |
| Build the method from its parts | The algorithm written out step by step, so that each step in the text has a line in the code. |

What code is not for: showing off the language, building a reusable library,
speed, completeness, or covering inputs the notes never use.

## Rules

**Names follow the text.** Use the source's symbols, in Unicode where the math
uses Greek: `μ`, `σ`, `x̄`, `β̂`. Where the text uses words, use the words:
`strike`, `initial_margin`. A reader should be able to lay the code beside the
equation and match them without a key.

**Code mirrors the math.** If the formula is a sum over `i`, write a loop over
`i` or `sum(x[i] for i in 1:n)`. If the derivation has three steps, the code
has three lines with three names. Clarity beats idiom, and idiom beats
cleverness. A broadcast or a one-liner is fine when it reads like the formula
and wrong when it hides the step being taught.

**Do not call a library for the thing being taught.** If the lesson is least
squares, compute `(X'X) \ (X'y)`. Afterwards, where it helps, show that the
library gives the same number. Libraries are for everything that is not the
lesson: plotting, random draws, reading data.

**Small first.** The first run of anything uses numbers the reader can check by
hand: five observations before ten thousand, two periods before two hundred.
Then scale up.

**One idea per cell.** About fifteen lines at most. If a cell needs a comment
block to explain its sections, it is two cells.

**Prose on both sides.** The paragraph before a cell says what the cell does
and what to watch for. The paragraph after says what came out and what it
means for the idea. A cell never follows another cell without a sentence
between them, and a figure is never left to speak for itself.

**Structure only when the structure is the idea.** No types, structs, multiple
dispatch, macros, or modules unless the shape of the code is itself the thing
being taught (a type hierarchy that mirrors a classification in the text, for
instance). When structure is used, the notes say why in a sentence.

**Technical goals yield.** No type annotations for speed, no preallocation,
no `@inbounds`, no `@views`, no error handling, no argument checking, no
generic programming for inputs the notes never use. If something technical is
needed for the cell to run at all, it gets one line and, at the introductory
level, one sentence.

**Reproducible.** `Random.seed!(n)` once, in the setup cell, with a sentence
saying that it makes every run give the same numbers. Nothing in the notes
depends on the time, the machine, or the network.

**Few packages.** The standard library (`Random`, `Statistics`,
`LinearAlgebra`) and `Plots` cover most notes. `Distributions` when
distributions are the subject. Anything more needs a reason. Check that a
package is installed in the kernel's environment before relying on it:

```bash
julia +1.12 -e 'using Distributions' 2>&1 | tail -1     # match the kernel's version
```

Do not `Pkg.add` inside the notebook, and do not install packages on the
user's machine without asking. If a package is missing, do without it or ask.

**One setup cell.** All `using` lines and the seed go in one cell at the top
of the first lesson that needs code, with a sentence on what each package is
for. Data files, if any, are read with a path relative to the notebook.

**Show the answer, not the array.** End a cell on the value the reader should
look at. Round for display (`round(x, digits = 4)`). Print with a label when
there is more than one number. Never dump a long vector; show the first few,
or summarize.

**Numbers in prose come from cells.** A number that a cell computed is quoted
in the prose with an inline expression, so the prose cannot drift from the
code:

```markdown
The sample mean is `{julia} round(x̄, digits = 2)`.
```

Numbers the source gives (a table value, a worked example's answer) are typed
as the source prints them, and a cell reproduces them. If the cell and the
source disagree, do not paper over it: see "When the numbers disagree."

**Figures.** Labelled axes in the text's own symbols and units. One message per
figure. A caption that says what to see, not what was plotted ("The estimate
settles near 0.5 after about 1,000 draws", not "Running mean versus n"). A
label so the prose can refer to it:

````markdown
```{julia}
#| label: fig-running-mean
#| fig-cap: "The running mean settles near $\\mu = 0.5$ after about 1,000 draws."
plot(running_mean, xlabel = "n", ylabel = "mean of first n draws", label = "")
hline!([0.5], linestyle = :dash, label = "μ")
```
````

Do not copy a figure out of the source PDF. If the source's figure teaches,
redraw it in Julia from its data or its description, and say which figure of
the source it follows.

**Translate.** If the source's code is Python, R, MATLAB, or pseudocode, the
notes carry Julia. Say once, where the first cell appears, what the source
uses. Translate the idea, not the syntax: the result should read as Julia
written for this lesson.

## By level

| | Introductory | Intermediate | Advanced |
|---|---|---|---|
| Julia assumed | None. The first use of each construct gets a clause: what `.` before an operator does, what `for i in 1:n` means. | Can read a loop and a function. | Fluent. |
| Typical cell | Compute the example; draw the picture. | Build the method by hand; compare with the library. | Run an experiment; break an assumption. |
| Explanation | Line by line, the first time a pattern appears. | By block. | Only what is not obvious. |
| Reader's task | Change one number and rerun. | Modify the function for a variant. | Design the next experiment. |

## When the numbers disagree

Reproducing the source's worked examples is part of the job. When a cell and
the source disagree:

1. Check the cell first. Most disagreements are the notes' own mistake:
   a convention (annual or continuous compounding, `n` or `n − 1`), a rounding
   rule, a misread table.
2. If the source rounds intermediate results and the cell does not, say so in
   a sentence and show both.
3. If the disagreement survives, the notes use the correct value, say in a
   short "A note on the source" section what the source prints and what the
   computation gives, and the final report to the user leads with it.

Never adjust a computation to match a number that looks wrong.
