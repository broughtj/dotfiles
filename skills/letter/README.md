# letter

Scaffold and draft a formal letter on institutional letterhead from a folder of source
material.

```
/letter "~/path/to/folder with notes and transcripts"
/letter <folder> --kind committee --like ../last-year/letter/letter.tex
/letter <folder> --scaffold-only
```

It reads the folder, creates `<folder>/letter/` with

| File | What it is |
|---|---|
| `letter.tex` | XeLaTeX `letter` class, Times New Roman, letterhead as the page background. Missing facts are `\todo{...}` and print in red. |
| `letterhead.pdf` | Two pages: first-page letterhead and continuation page. |
| `justfile` | Recipes below. |

and then drafts the body from the material.

## Recipes

| Recipe | Does |
|---|---|
| `just` | Build `letter.pdf`. |
| `just check` | Build, print the page count and every unresolved TODO. |
| `just todos` | List TODOs in the source with line numbers, without building. |
| `just pages` | Rasterize pages to `build/page-N.png` to inspect page breaks. |
| `just open` | Build and open the PDF. |
| `just draft` | Copy the PDF to the folder above as `<title> - Draft.pdf`. Refuses while TODOs remain. |
| `just clean` | Remove auxiliary files and page images. |
| `just distclean` | Also remove the PDF. |
| `just rebuild` | `distclean`, then build. |

## Two kinds of letter

- `--kind committee`: one dated signature line per signer and, with `--ombudsperson`, a
  due-process certification with its own signature line (tenure and promotion, third-year
  and annual reviews).
- `--kind single`: "Sincerely," and a signature block (recommendations, support letters,
  requests).

## The scaffolder on its own

```sh
python3 ~/.claude/skills/letter/scripts/new-letter.py --dir <folder> --kind single \
    --to "Graduate Admissions Committee" --to "Example University" \
    --salutation "Dear Members of the Admissions Committee,"
```

`--help` lists every option. It never overwrites an existing file without `--force`.

## Install

```sh
ln -sfn "$PWD/skills/letter" ~/.claude/skills/letter
```

Two files are local only and git-ignored, so each machine needs its own copies:

| File | What it holds | Also looked for at |
|---|---|---|
| `assets/letterhead.pdf` | The two-page letterhead (first page, continuation page). | `$LETTER_LETTERHEAD`, `~/.config/letter/letterhead.pdf` |
| `local.json` | Your signature block and named recipient presets. Start from `local.example.json`. | `~/.config/letter/local.json` |

Without `local.json` the scaffolder still works: the signature block and recipient become
red TODOs.

## Requirements

XeLaTeX (`letter` class, `fontspec`, `eso-pic`, `enumitem`, `xcolor`), Times New Roman,
`just`, Poppler (`pdfinfo`, `pdftotext`, `pdftoppm`), Python 3.
