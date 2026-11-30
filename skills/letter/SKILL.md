---
name: letter
description: Scaffold and draft a formal letter on the user's institutional letterhead from a folder of source material (meeting notes, transcripts, dossiers, earlier letters, emails). Creates a letter/ folder beside the material holding letter.tex (XeLaTeX letter class, Times New Roman, letterhead as page background), letterhead.pdf, and a justfile (build, check, todos, pages, open, draft, clean, distclean, rebuild), then drafts the body from the material with a red TODO wherever a fact is missing. Handles committee letters with dated signature lines and an ombudsperson certification (tenure and promotion, third-year and annual reviews) and ordinary single-signer letters (recommendations, support letters, requests). Use for "/letter <directory>", "scaffold a letter from these notes", "draft the committee letter", "write this up on letterhead", or "same format as the last letter".
allowed-tools: Read, Write, Edit, Bash, Grep, Glob, AskUserQuestion
---

# Letter

Base directory: `~/.claude/skills/letter`

## Purpose

The user points this at a folder of material. You leave them a letter that builds, reads
as finished wherever the material supports it, and shows in red every place it does not.
Their job is to read, correct, and send, never to face a blank page or a LaTeX preamble.

Who the user is, their signature block, and their usual recipients are not in this skill.
They are in `~/.claude/skills/letter/local.json` (or `~/.config/letter/local.json`), which
is never committed. Read it at the start if it exists.

## When to activate

- `/letter <directory> [options]`
- "scaffold a letter from the notes in ...", "draft the committee letter for ...",
  "put this on letterhead", "same format as the last one"

## Arguments

| Form | Meaning |
|---|---|
| `<directory>` | Folder holding the material: notes, transcripts, PDFs, earlier letters, emails. Required. |
| `--kind committee\|single` | `committee`: several dated signature lines, optional ombudsperson certification. `single`: one signer with a signature block. Default: infer from the material; `single` if unclear. |
| `--out DIR` | Where the letter goes. Default: `<directory>/letter`. |
| `--like FILE` | An earlier `letter.tex` or PDF whose structure and tone to follow. Without it, look for one in sibling and parent folders and say which you used. |
| `--scaffold-only` | Stop after step 3. The body stays as TODOs. |

## Workflow

### 1. Read the material completely

List the folder, then read everything in it that bears on the letter: text and Markdown
directly, PDFs with `pdftotext` into the session scratchpad (never into the material
folder), zip archives by listing first and extracting only into the scratchpad. Audio and
video cannot be read: say so and ask for a transcript instead of guessing at the content.

Look one level up and across for an earlier letter of the same kind (last year's letter
for the same person, the same kind of letter for someone else). It sets structure, tone,
and length; it supplies no facts.

The material is often confidential (personnel files, external review letters, student
records). Keep extracts in the scratchpad, quote sparingly, and send none of it to an
outside service.

### 2. Settle the frame

From the material, work out: the kind of letter, the recipient with title and unit, the
salutation, the RE line, the printed date, the signers in signing order with their roles,
and for a committee letter whether an ombudsperson attended.

- **Date**: the day the letter will be signed and delivered, not the nominal deadline. If
  a deadline is known, the date must not fall after it.
- **Names**: write every name the same way. Drop middle initials unless everyone has one;
  keep a leading initial that is part of how the person is known.
- **Pronouns**: use the ones the material uses for the person. If it uses none, write
  around them.

Ask **one** `AskUserQuestion` (at most three questions) only for what the material cannot
answer and the scaffold cannot proceed without, typically the meeting date, the committee
membership, or the recipient. Anything else that is missing becomes a `\todo{...}`.

### 3. Scaffold

```
python3 ~/.claude/skills/letter/scripts/new-letter.py --dir "<directory>" --kind committee \
    --to "Dr. Name, Department Head" --to "<Department>" --to "<School or College>" \
    --salutation "Dear Dr. Name," --re "<subject line>" --date "<Month D, YYYY>" \
    --title "<circulation file name>" \
    --signer "Dr. First Last, Committee Chair" --signer "Dr. First Last, Committee Member" \
    --ombudsperson "Dr. First Last"
```

Each `--to` is one address line. `--recipient NAME` fills the address and salutation
from a preset in `local.json` instead (for example the user's department head). For
`--kind single`, omit `--signer` to get the signature block from `local.json`, or pass
one `--signer` per line of a different block. Arguments are plain text; the script
escapes `&`, `%`, `#`, `_` and `$`.

The script writes `letter.tex`, `justfile`, and `letterhead.pdf` into the letter folder
and never overwrites an existing file without `--force`. If `letter.tex` is already
there, do not force it: read it and continue from step 4, because it may hold the user's edits.

`--title` is the name `just draft` gives the circulation copy. Match the naming of
earlier letters in the same place; see `references/conventions.md`.

### 4. Draft the body

Unless `--scaffold-only`, replace the skeleton TODOs with prose, following
`references/conventions.md`. The rules that matter most:

- **Only what the material supports.** Every number, title, date, and award comes from a
  document you read. Nothing is filled in from general knowledge of the person.
- **Check the subject's own claims.** Where a fact rests only on the person's own
  statement (an award, a count, a title), look for an independent document that confirms
  it: a supervisor's letter, last year's review, a transcript. If the two disagree or
  nothing confirms it, use the wording the independent source supports and list it in the
  report.
- **Unknown means `\todo{...}`.** A policy citation, a vote count, a date, a name you
  could not find: write `\todo{what is needed}`. It prints in red and blocks `just draft`.
  Never write a plausible value.
- **The decision first.** The recipient should know the recommendation by the end of the
  second paragraph. Sections after that give the finding for each area, then its evidence.
- **Plain, specific sentences.** No stock praise. A claim of excellence is followed by the
  evidence for it.
- **Do not name or quote confidential reviewers** unless told the recipient may see them.

### 5. Build and check

```
cd "<letter folder>" && just check
just pages
```

`just check` builds and prints the page count and every unresolved TODO. `just pages`
rasterizes each page to `build/page-N.png`: read the last two pages and confirm that no
signature line is separated from the text it belongs to, that the ombudsperson
certification and its signature line share a page, and that the last page holds more than
a stray line. Fix by tightening prose, not by shrinking margins or fonts. Finish with
`just clean`.

### 6. Report

Say, briefly: where the letter is and how many pages; each remaining TODO and what would
resolve it; any fact you could not confirm independently; every judgment call (structure
borrowed from which earlier letter, date chosen, names normalized). Do not commit, email,
or run `just draft` unless asked: the circulation copy is the user's call.

## Later requests in the same folder

- "Rebuild", "I made edits": `just check`, then report pages and TODOs. Read the file
  again before editing; the user edits it by hand.
- "Make the copy for circulation": `just draft`. If the date or subject changed, update
  `title` in the justfile first.
- "Draft the email to go with it": write it as text in the reply, naming the deadline and
  what you need back from each recipient. Do not send it.

## Files

| Path | Role |
|---|---|
| `assets/letter.tex.template` | Preamble (letter class, letterhead background, `\lsection`, `\sigline`, `\todo`) with `@@PLACEHOLDERS@@`. |
| `assets/justfile.template` | The justfile copied beside each letter. |
| `assets/letterhead.pdf` | Two pages: first-page letterhead and continuation page. Local only, git-ignored. |
| `local.json` | The user's signature block and recipient presets. Local only, git-ignored. `local.example.json` shows the shape. |
| `scripts/new-letter.py` | The scaffolder (step 3). |
| `references/conventions.md` | Structure for committee and single-signer letters, wording rules, file naming, review checklist. |

## Requirements on the machine

XeLaTeX with the `letter` class, `fontspec`, `eso-pic`, `enumitem`, `xcolor`; Times New
Roman as a system font; `just`; Poppler (`pdfinfo`, `pdftotext`, `pdftoppm`); Python 3.
