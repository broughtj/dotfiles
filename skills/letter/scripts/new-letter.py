#!/usr/bin/env python3
"""Scaffold a letter on institutional letterhead.

    python3 ~/.claude/skills/letter/scripts/new-letter.py --dir <materials folder> \
        --kind committee|single \
        --to "Dr. Jane Doe, Department Head" --to "Department of Examples" \
        --salutation "Dear Dr. Doe," [--re "Third-Year Review of Dr. ..."] \
        [--recipient department_head] \
        [--date "November 30, 2026"] [--title "P&T Letter, ..., November 30, 2026"] \
        [--signer "Dr. A Person, Committee Chair" ...] [--ombudsperson "Dr. B Person"] \
        [--out DIR] [--letterhead FILE] [--force]

Writes into --out (default: <dir>/letter):
  letter.tex       preamble, address, RE line, a body skeleton of red TODOs, signature block
  letterhead.pdf   copied from --letterhead, $LETTER_LETTERHEAD, the skill's assets/, or
                   ~/.config/letter/letterhead.pdf (first one found)
  justfile         build, check, todos, pages, open, draft, clean, distclean, rebuild, help

--kind committee  one dated signature line per --signer, and with --ombudsperson a
                  due-process certification with its own signature line, kept on one page.
--kind single     "Sincerely," and a signature block. With no --signer the block comes from
                  `signer_block` in the local file; otherwise each --signer is one line.

Personal details live in a local file that is never committed: local.json beside this
skill's SKILL.md, or ~/.config/letter/local.json. Copy local.example.json to start. It
holds `signer_block` (lines of the default signature block) and `recipients` (named
presets with `to` lines and a `salutation`, chosen with --recipient NAME).

Plain text arguments are escaped for LaTeX (& % # _ $). Existing files are never
overwritten unless --force.
"""
import argparse, datetime, json, os, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent.parent
ASSETS = HERE / "assets"

LOCAL_FILES = [HERE / "local.json", pathlib.Path.home() / ".config" / "letter" / "local.json"]


def load_local():
    """Personal details (signature block, usual recipients) from the uncommitted local file."""
    for f in LOCAL_FILES:
        if f.is_file():
            try:
                return json.loads(f.read_text())
            except json.JSONDecodeError as e:
                sys.exit(f"{f} is not valid JSON: {e}")
    return {}

CERTIFICATION = ("I certify that due process was followed during the committee meeting "
                 "and discussion and that the ombudsperson checklist was followed.")

BODY = {
    "committee": r"""
\todo{Opening paragraph: when the committee met, under what authority, who attended, and what it did.}

\todo{Second paragraph: the committee's conclusion, stated plainly.}

\lsection{Overview \& Feedback From the Committee}

\todo{What the committee evaluated against, and the observations that frame the rest.}

\lsection{\todo{Section heading}}

\todo{Finding for this area, then the evidence for it.}

\lsection{Conclusion \& Summary}

\todo{The recommendation and the vote.}
""",
    "single": r"""
\todo{Opening paragraph: who or what the letter concerns, how you know them, and what you are recommending or asking.}

\todo{Body paragraphs: the specific evidence, one point per paragraph.}

\todo{Closing paragraph: the recommendation or request restated, and how to reach you.}
""",
}


def tex(s):
    """Escape the LaTeX specials that turn up in names, titles and addresses."""
    return re.sub(r"(?<!\\)([&%#_$])", r"\\\1", s.strip())


def safe_title(s):
    """A title that is safe inside double quotes in a shell recipe and as a file name."""
    return re.sub(r'["$`\\/:]', "", s).strip()


def find_letterhead(arg):
    candidates = [arg, os.environ.get("LETTER_LETTERHEAD"), ASSETS / "letterhead.pdf",
                  pathlib.Path.home() / ".config" / "letter" / "letterhead.pdf"]
    for c in candidates:
        if c and pathlib.Path(c).expanduser().is_file():
            return pathlib.Path(c).expanduser()
    sys.exit("No letterhead.pdf found. Pass --letterhead FILE, set $LETTER_LETTERHEAD, or put "
             f"the two-page letterhead at {ASSETS / 'letterhead.pdf'} (it is git-ignored).")


def signature_block(kind, signers, ombudsperson, local):
    lines = [r"\vspace{1.0em}", r"\noindent Sincerely,", ""]
    if kind == "committee":
        if not signers:
            signers = [r"\todo{Name, Committee Chair}"]
            lines += [r"\sigline{" + signers[0] + "}"]
        else:
            lines += [r"\sigline{" + tex(s) + "}" for s in signers]
        if ombudsperson:
            lines += ["", r"\vspace{2.0em}",
                      "% Keep the certification and the ombudsperson's signature line on the same page",
                      r"\noindent\begin{minipage}{\textwidth}",
                      r"\noindent " + CERTIFICATION, "",
                      r"\sigline{" + tex(ombudsperson) + ", University Ombudsperson}",
                      r"\end{minipage}"]
    else:
        block = [tex(s) for s in (signers or local.get("signer_block") or [])]
        if not block:
            block = [r"\todo{Signer name}", r"\todo{Title and unit}"]
        lines += [r"\vspace{2.5em}",
                  r"\noindent " + (" \\\\\n".join(block))]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True, help="folder holding the notes, transcripts and other material")
    ap.add_argument("--out", help="where the letter goes (default: <dir>/letter)")
    ap.add_argument("--kind", choices=["committee", "single"], default="single")
    ap.add_argument("--to", action="append", default=[], help="one address line; repeat for each line")
    ap.add_argument("--recipient", default="", help="named preset from `recipients` in the local file")
    ap.add_argument("--salutation", default="")
    ap.add_argument("--re", dest="re_line", default="", help="subject line, printed bold after 'RE:'")
    ap.add_argument("--date", default="", help='printed date, e.g. "November 30, 2026" (default: today)')
    ap.add_argument("--title", default="", help="circulation file name used by `just draft`, without extension")
    ap.add_argument("--signer", action="append", default=[], help="repeatable; see --kind")
    ap.add_argument("--ombudsperson", default="", help="committee letters: adds the due-process certification")
    ap.add_argument("--letterhead", default="")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    src = pathlib.Path(a.dir).expanduser().resolve()
    if not src.is_dir():
        sys.exit(f"not a directory: {src}")
    out = pathlib.Path(a.out).expanduser().resolve() if a.out else src / "letter"
    out.mkdir(parents=True, exist_ok=True)

    local = load_local()
    if a.recipient:
        preset = (local.get("recipients") or {}).get(a.recipient)
        if not preset:
            known = ", ".join(sorted(local.get("recipients") or {})) or "none defined"
            sys.exit(f"no recipient preset '{a.recipient}' in the local file (known: {known})")
        a.to = a.to or list(preset.get("to", []))
        a.salutation = a.salutation or preset.get("salutation", "")

    today = datetime.date.today()
    date = a.date or f"{today:%B} {today.day}, {today.year}"
    title = safe_title(a.title or f"Letter, {src.name}, {date}")

    address = " \\\\ ".join(tex(line) for line in a.to) if a.to else r"\todo{Recipient name, title} \\ \todo{Unit}"
    salutation = tex(a.salutation) if a.salutation else r"\todo{Dear ...,}"
    re_block = ""
    if a.re_line:
        re_block = "\n\\vspace{-0.5em}\n\\noindent\\textbf{RE: " + tex(a.re_line) + "}\n"

    sub = {
        "DESCRIPTION": (a.re_line or title).replace("\n", " "),
        "TODAY": today.isoformat(),
        "SOURCE": src.name,
        "DATE": date,
        "ADDRESS": address,
        "SALUTATION": salutation,
        "RE_BLOCK": re_block,
        "BODY": BODY[a.kind].strip("\n"),
        "SIGNATURE_BLOCK": signature_block(a.kind, a.signer, a.ombudsperson, local),
        "TITLE": title,
    }

    def fill(text):
        for k, v in sub.items():
            text = text.replace("@@" + k + "@@", v)
        return text

    written, kept = [], []
    for name, template in (("letter.tex", "letter.tex.template"), ("justfile", "justfile.template")):
        target = out / name
        if target.exists() and not a.force:
            kept.append(name)
            continue
        target.write_text(fill((ASSETS / template).read_text()))
        written.append(name)

    lh = out / "letterhead.pdf"
    if lh.exists() and not a.force:
        kept.append("letterhead.pdf")
    else:
        shutil.copyfile(find_letterhead(a.letterhead), lh)
        written.append("letterhead.pdf")

    print(f"letter folder: {out}")
    if written:
        print("wrote: " + ", ".join(written))
    if kept:
        print("kept (already there; --force to replace): " + ", ".join(kept))
    if (out / "Makefile").exists():
        print("note: an older Makefile is also in this folder; the justfile replaces it")
    if not local:
        print("note: no local.json found, so no default signature block or recipient presets "
              f"(copy {HERE / 'local.example.json'} to {HERE / 'local.json'})")
    print(f"next: cd '{out}' && just check")


if __name__ == "__main__":
    main()
