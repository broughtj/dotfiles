# The Quarto notebook

One `.qmd`, executed at render time, two outputs: a self-contained HTML page
and a Typst PDF. The YAML in `templates/notes.qmd` is the house style used by
the existing course notes. Copy it; do not re-derive it.

The constructs in the table below and gotchas 1 to 11 were checked on Quarto
1.10 with the `julia-1.12` Jupyter kernel, rendering to both formats.

## The kernel

Julia cells run on a Jupyter kernel through IJulia. Find the name:

```bash
jupyter kernelspec list | grep -i julia
```

Put that name in the YAML (`jupyter: julia-1.12`). If earlier notes in the
same folder or repository name a kernel, use the same one. If there is more
than one Julia kernel and nothing to match, use the newest.

The kernel's Julia version can differ from the `julia` on the PATH, and each
version has its own package environment. When checking whether a package is
installed, check the kernel's version (`julia +1.12 -e 'using Plots'`).

If there is no Julia kernel, stop and tell the user what is missing
(`julia -e 'using Pkg; Pkg.add("IJulia")'` installs one). Do not install it
yourself. Offer to write the notes with `execute: enabled: false` in the
meantime, and say plainly that in that state no cell has been run.

If the notes carry no code, delete the `jupyter:` and `execute:` keys. Quarto
then needs no kernel at all.

## Where the file goes

1. `--out DIR` if given.
2. Otherwise, if the source sits in a repository that already keeps notes as
   `notes/<stem>/<stem>.qmd`, do the same: a new folder under `notes/`.
3. Otherwise a folder beside the source: `<source folder>/<stem>/<stem>.qmd`.

One folder per notebook keeps the `.qmd`, its two renders, and any data file
together. Look at the target before writing. If a file of that name exists,
read it: revise it in place if it is an earlier run of this skill on the same
source at the same level, and otherwise choose another stem and say so.

If the repository has a `justfile` with a `notes := "..."` list and a `note`
recipe, append the new stem to the list and render with `just note <stem>`.
Do not create a justfile where there is none.

## Constructs that work in both formats

| Construct | Use it for |
|---|---|
| `# Heading {#sec-slug}` | Numbered lessons. Refer to them with `@sec-slug`. |
| `# Heading {.unnumbered #sec-slug}` | Front and back matter. Refer to them with `[text](#sec-slug)`. |
| `::: {#def-slug}` with a `## Title` line inside | A definition. Renders as "Definition 1 (Title)". Refer with `@def-slug`. |
| `::: {#thm-slug}` | A stated result. Also `#prp-`, `#lem-`, `#cor-`. |
| `::: {#exr-slug}` | A numbered exercise. Refer with `@exr-slug`, including from the answers. |
| `$$ ... $$ {#eq-slug}` | A numbered display equation. Refer with `@eq-slug`. |
| `#| label: fig-slug` and `#| fig-cap: "..."` in a cell | A numbered figure from code. Refer with `@fig-slug`. |
| `: Caption {#tbl-slug}` under a pipe table | A numbered table. |
| `` `{julia} expr` `` | A computed value in a sentence. |
| `.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-important` | Boxes. Always with `title="..."`. |

```markdown
::: {#def-sample-mean}
## Sample mean
The sample mean of $x_1, \dots, x_n$ is their sum divided by $n$.
:::

$$
\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i
$$ {#eq-sample-mean}
```

## What each callout is for

Fixed titles, so the reader learns the furniture once.

| Callout | Title | Holds |
|---|---|---|
| `.callout-important` | `In one sentence` | The takeaway that closes every lesson. |
| `.callout-warning` | `A common mistake` | The error a learner at this level makes, and the correction. |
| `.callout-note` | `Check yourself` | Two or three questions at the end of a lesson. Answers go in the Answers section. |
| `.callout-tip` | `Try it` | An invitation to change a number in the cell above and rerun. |
| `.callout-tip` | `Beyond the source` | Anything the notes add that the source does not contain. |

## Gotchas

**1. `@sec-` does not resolve to an unnumbered section.** Quarto warns
"Unable to resolve crossref" and prints the raw key. Use a plain link:
`[the answers](#sec-answers)`.

**2. Do not put a worked example in `#exm-`.** Typst sets the body of every
theorem-like block in italics. That is fine for a two-line definition and
unreadable for a page of worked arithmetic. Worked examples are a `###`
heading ("Worked example: pricing a one-year forward") followed by ordinary
prose. For the same reason keep `#def-`, `#thm-`, and `#exr-` blocks short,
and never put a code cell inside one.

**3. Escape the dollar sign in prose.** `\$40`, not `$40`. A bare `$40 ... at
time $T$` pairs the first `$` with the next and swallows the sentence into
math. Inside code cells `$` is literal.

**4. Math goes in math mode.** `$\mu$`, `$n \to \infty$`, `$\approx$`. Greek
typed as bare Unicode in prose is at the mercy of the text font. Unicode in
Julia code cells is fine in both formats.

**5. Escape backslashes in `fig-cap`.** The caption is a YAML string inside a
cell option: `"drift $\\mu$"`, two backslashes.

**6. Collapsible callouts do not collapse in the PDF.** `collapse="true"`
works in HTML and is ignored by Typst, so an answer "hidden" that way is
printed in full on the page under its question. That is why answers go in
their own section at the end.

**7. Inline code is evaluated where it stands.** `` `{julia} x` `` reads `x`
as it is at that point in the document. Put the sentence after the cell that
computes the value. Round inside the expression; a raw `Float64` prints
sixteen digits.

**8. A fenced `{julia}` cell inside an HTML comment still runs.** Quarto
finds cells before Pandoc sees the comment. To park a cell, change its fence
to plain `julia` or delete it.

**9. Code lines over about 85 characters wrap in the PDF.** Break a long
expression into named intermediates, which usually reads better anyway.
Check with:

```bash
awk '/^```\{julia\}/{c=1;next} /^```$/{c=0} c && length($0)>85' <stem>.qmd
```

**10. Give pipe tables left alignment and real widths.** With bare `|---|`
separators the PDF centers and justifies every cell and splits a formula
across lines. Use `|:------|:------------|` and make the dash counts
proportional to the widths you want. A column that holds a formula needs the
most.

**11. The table of contents lists lessons only.** Every lesson repeats the
same subheadings, so `toc-depth: 1` (the template's setting) keeps the
contents to one line per lesson.

**12. Keep to the constructs above.** Raw HTML tags and tabsets are HTML-only
and have no counterpart in the Typst PDF.

## Render and check

```bash
cd "<notes folder>" && quarto render <stem>.qmd
```

Both formats build from one command. A cell that throws stops the render with
the error and the cell's label; fix the cell, never the settings (no
`error: true`). Then:

```bash
# no unresolved cross-references, no warnings
quarto render <stem>.qmd 2>&1 | grep -iE 'warn|error|unable'

# the html is self-contained (expect no output)
grep -oE 'src="https?://[^"]+"' <stem>.html | sort -u

# the text as the reader gets it, for the read-through
pdftotext -layout <stem>.pdf - | less
```

**Always look at pages.** Rasterize the pages that carry figures and the
densest page of mathematics, and read them:

```bash
pdftoppm -png -r 80 -f 3 -l 3 <stem>.pdf "$SCRATCH/pg"
```

A figure with unreadable labels, a table that runs off the page, or an
equation that failed to typeset shows up only there.

Leave the `.qmd`, `.html`, and `.pdf`. Remove nothing else the user did not
ask to have removed; Quarto's own `.quarto/` scratch folder can stay.
