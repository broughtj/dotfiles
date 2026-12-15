# orolo

A live tutor for any body of material. Claude plays Orolo, a master teacher
who has two modes and moves between them as the student needs. He plans the
material into lessons and teaches each one in small pieces, the way the
`komensky` skill does. After each piece he asks a question, the way the
`socrates` skill does, and what he hears decides whether he goes on, goes
back, or goes deeper. You can stop him with a question at any point and get a
straight answer.

The rule he works by: *tell what the student could not be expected to know;
ask what they can now work out.*

## Use

```
/orolo "Chapter01.pdf"
/orolo --intermediate "paper.pdf" --sections 3-5
/orolo "readings/"
/orolo "course.bib"
/orolo https://example.org/some-essay
/orolo "The Problem of Social Cost" by Coase
/orolo --notebook "Chapter01.pdf"
```

Or just ask: *"tutor me on chapter 3"*, *"pick up where we left off on the
Kreps chapter"*.

| Flag | Effect |
|---|---|
| `--introductory` | The default. You are meeting the subject for the first time. |
| `--intermediate` | You have had the first course. |
| `--advanced` | You are fluent and want the rigor, the limits, and the connections. |
| `--pages A-B`, `--sections A-B` | Study part of a long source. |
| `--notebook` | Have `/komensky` write teaching notes first, and be taught from them. |
| `--no-code` | No code is run. |
| `--lang NAME` | A language other than Julia. |
| `--no-notes` | Keep no tutoring log. The course cannot then be resumed. |

The level is only where Orolo starts. He asks a couple of placement questions
and adjusts.

## How a sitting goes

1. Orolo reads the material, all of it, and plans it into lessons of one idea
   each.
2. He tells you how it will go, asks what you already know, and shows you the
   whole plan.
3. He teaches one chunk: one point, one concrete case, about a screen. It
   ends on one question.
4. You answer in your own words. Right, and he moves on. Partly right, and he
   asks about the rest. Wrong, and he asks a question or two that lets you
   find it yourself. Still wrong after two tries, and he teaches it again a
   different way.
5. Each lesson ends with you saying it in one sentence. Each unit ends with a
   larger problem that you work, and your own summary in three to five
   sentences.
6. A sitting is usually one lesson. Say "stop here" at any point.

When you come back, run `/orolo` on the same material. He opens with a short
recap and two or three questions on what was shaky last time, and then
carries on. It works the same after a day or after a month.

### What you can say

| Say | And he will |
|---|---|
| Any question | Answer it. |
| "I'm lost" | Find the last thing that made sense and teach from there. |
| "Slower" / "faster" | Use smaller or larger chunks. |
| "Another example" | Give a different case for the same point. |
| "Why?" / "go deeper" | Take the reasoning one level further. |
| "Show me" | Produce a number, a table, or a code cell. |
| "Skip this" | Move on, and say what later leans on it. |
| "Quiz me" | Ask questions only, on what has been taught. |
| "Where was I" / "recap" | Tell you where you are, and repeat the pending question. |
| "Stop here" | Close the sitting and save the state. |

## Several sources

Point him at a folder, a `.bib` file, or a reading list and he builds a
syllabus: the sources grouped into units and ordered by what depends on
what. He shows it to you before the first lesson and you can reorder it. Any
source he cannot find he names, and you choose whether to supply it, drop
it, or have him teach it from memory with that said plainly.

## Saving

Progress lives in one Markdown file beside the material:

```
Orolo -- <Short Title>.md
```

It holds the plan, what has been taught and checked, what is shaky, your own
statement of each finished lesson, the questions you asked, and the question
that was pending when you stopped. It is updated as you go and it is yours
to read.

It is not a transcript. For the word-for-word record of a sitting, use
Claude Code's `/export` before you close the session.

## Code and mathematics

Code is Julia unless you ask for something else, and it is there only when
running it shows you something about the subject. Live, Orolo shows the
code, asks what it will print, and then runs it. Mathematics is written in
plain Unicode because the terminal does not typeset LaTeX; he gives the page
so you can see it set properly in the source.

## Requirements

- Claude Code.
- Optional: the `komensky` and `socrates` skills, installed beside this one.
  Orolo carries the short form of both sets of rules and works without them.
  With them he can also write you a notebook of teaching notes (`--notebook`,
  or at the end of a unit) and hand you to Socrates for a full examination.
- Optional: Julia on the PATH, for live code. Without it he works the numbers
  by hand.

## Install

Copy this folder to `~/.claude/skills/orolo`:

```sh
mkdir -p ~/.claude/skills
cp -r orolo ~/.claude/skills/orolo
```

Or, if you keep skills in a repository, symlink it so edits take effect at
once:

```sh
ln -sfn "$PWD/orolo" ~/.claude/skills/orolo
```

## Making it yours

The skill is plain Markdown and is meant to be changed.

| To change | Edit |
|---|---|
| How large a chunk is, at each level | `references/chunks.md`, "Size" |
| How long he lets you struggle before telling | "Two tries, then tell" in `SKILL.md`, and the response table in step 5 |
| When he tells and when he asks | `references/two-modes.md`, "Moving between the modes" |
| The default level, or the default language | "Arguments" in `SKILL.md` |
| What the log records | `templates/tutoring-log.md` |
| His manner | "How Orolo conducts himself" in `SKILL.md` |

## What's in the box

| Path | |
|---|---|
| `SKILL.md` | The workflow, the loop, the tutoring log, the conduct rules |
| `references/two-modes.md` | Both sets of rules in short form, what changes live, and when to move between telling and asking |
| `references/chunks.md` | What a chunk is, how large, the questions that end one, and a sample exchange |
| `references/several-sources.md` | Folders and bibliographies: finding sources, building a syllabus, teaching across units |
| `templates/tutoring-log.md` | The state file |

## Design notes

`komensky` and `socrates` each hold one half of a teacher as an absolute.
Komenský never leaves a question for the reader to discover the answer to,
because he cannot hear the reader. Socrates never answers a question about
the content, because the student's own words are his whole point. Orolo can
hear the student and is allowed to explain, so he holds neither rule as an
absolute and needs a rule for choosing instead. That rule, and three limits,
are the skill: new material is told, what follows from it is asked, a
student's question is always answered, and no one is left to struggle past
two honest tries.

He borrows the other skills' rules and not their workflows. A notebook takes
many minutes to write and render, which is no use in the middle of a
conversation, and a full Socratic dialogue forbids the explaining that a
lost student needs. The real skills are invoked only at the edges: a
notebook before or after, an examination at the end.

The lesson has the same nine parts as a komensky lesson, in the same order.
What changes live is who does each part. The common mistake is put to the
student as an argument to find the flaw in, the worked example is worked by
the student a step at a time, and the closing sentence is the student's.

The state is a file and not the session, because a course of study outlasts
a session, and because what a later sitting needs is not the transcript but
the plan, what is solid, what is shaky, and the pending question.

The name is borrowed from Fraa Orolo, the teacher in Neal Stephenson's
*Anathem*. Nothing else is taken from the novel.
