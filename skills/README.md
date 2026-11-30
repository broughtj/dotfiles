# Agent skills

Portable [Agent Skills](https://agentskills.io) used with Claude Code. Each
subdirectory is one skill: a `SKILL.md` with frontmatter plus any `scripts/`,
`assets/`, `references/`, or `templates/` it needs.

## Install

Claude Code reads user-level skills from `~/.claude/skills`. Symlink each skill
there so edits in the repo take effect immediately:

```sh
mkdir -p ~/.claude/skills
for s in skills/*/; do
  s=${s%/}
  ln -sfn "$PWD/$s" ~/.claude/skills/"$(basename "$s")"
done
```

`letter` needs two local files that are git-ignored: the letterhead PDF at
`skills/letter/assets/letterhead.pdf` and `skills/letter/local.json` (signature block and
recipient presets; copy `local.example.json`). See its README.

`todoist-sync` needs a Todoist API token. Copy its `.env.template` to `.env`
beside the scripts and fill it in; `.env` files are git-ignored.

## Skills

| Skill | Purpose |
|---|---|
| `calendar-sync` | Parse markdown planning docs for deadlines, meetings, and conferences and batch-add them to Fantastical. |
| `letter` | Scaffold and draft a formal letter on institutional letterhead from a folder of notes and transcripts: `letter.tex`, letterhead, and a justfile, for committee letters and single-signer letters. |
| `reading-guide` | Produce a CliffsNotes-style reading guide to a paper or chapter, delivered as Markdown, a published Artifact, and a Quarto document. |
| `slides` | Build a lecture deck (Metropolis Beamer PDF, revealjs HTML, Typst handout) in the course theme via the `usu-slides` Quarto extension. |
| `socrates` | Run a Socratic dialogue on a reading: Claude plays Socrates and questions you until you can state the text and your analysis of it in your own words; summary and transcript saved beside the source. |
| `todoist-sync` | Scan markdown files for TODO items and sync them to Todoist. |
