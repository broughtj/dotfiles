# Letter conventions

## Layout (fixed by the template)

- `letter` class, 12 pt Times New Roman, margins 2.5 in top, 1.25 in bottom, 1 in sides.
- `letterhead.pdf` page 1 behind the first page, page 2 behind every later page.
- No page numbers. No `\closing`; the signature block is written out.
- Macros: `\lsection{Heading}` for a bold run-in section heading, `\sigline{Name, Role}`
  for a signature rule with a date rule beside it, `\todo{what is needed}` for anything
  unresolved.
- Itemized lists for evidence, each item opening with a bold phrase and a period:
  `\item \textbf{Course development.} She redesigned ...`
- Ranges with an en dash (`2021--2022`), percent signs escaped (`50\%`), ampersands in
  headings escaped (`Teaching \& Mentoring`).

## Committee letters (tenure and promotion, third-year, annual review)

Addressed to the department head. Signed by every committee member, chair first, then
members in the order the chair gives. If an ombudsperson attended, the certification and
the ombudsperson's signature line close the letter.

Outline:

1. **RE line**: the kind of review, the candidate, the committee.
2. **Opening paragraph**: the date the committee met, the review it conducted, the policy
   it acted under, who attended (candidate, each member, the ombudsperson by name), and
   the order of events (presentation, deliberation without the candidate, vote, meeting
   with the candidate afterward). State only what the notes or transcript show happened.
3. **Conclusion paragraph**: the committee's opinion against the role statement, the
   standard met in each area, and the vote. This comes before any detail.
4. **Overview & Feedback From the Committee**: the role statement's weights and
   standards, any credited prior service, and the general observations that frame the
   rest. Say that the role statement is the sole evaluative criterion.
5. **One section per role-statement area**, headed with its weight, for example
   `Teaching \& Mentoring (50\%)`. First sentence: the finding, in the role statement's
   own terms (excellence, effectiveness). Then the evidence as a short list. Then, where
   the committee has them, recommendations.
6. **Looking Ahead** (optional): advice for the years after this decision, when the
   candidate asked for it or the committee offered it.
7. **Conclusion & Summary**: the policy the vote was taken under, the vote, the
   recommendation restated in one or two sentences.
8. **Signature lines**, then the ombudsperson certification and signature line.

Rules:

- **Weights and standards come from the signed role statement**, not from memory or from
  another candidate's letter.
- **Policy citations** are looked up each time at the university's policy pages; section
  numbers change when policy is revised. If you cannot read the policy, write a `\todo`.
  Read what the cited section requires of the letter itself (what must be recorded, who
  receives it, by when) and say so in the report.
- **The vote**: report it as the notes record it. "Unanimous" needs every member's vote
  accounted for. Whether to list votes by name is the chair's choice; ask or leave a
  `\todo` if the policy appears to require it and the notes do not settle it.
- **External reviewers** are not named or quoted. Refer to "the external reviewers" and to
  what they concluded.
- **A third-year or annual review** looks forward: findings are "is meeting", "is on
  track", and each section ends with concrete recommendations. **A tenure decision** looks
  back: findings are "has met", and recommendations give way to a clear vote.
- **Counts and awards** in the candidate's own materials are checked against an
  independent document (the department head's letter, the prior committee letter) before
  they go in. Prefer the wording the independent source uses.
- **Length**: four to six pages including signatures.

## Single-signer letters (recommendations, support letters, requests)

1. **RE line** when the letter concerns a named person or matter.
2. **Opening**: who or what the letter is about, how the signer knows them and for how
   long, and the recommendation or request in one sentence.
3. **Body**: two to four paragraphs, each making one point with specific evidence (a
   course and the work done in it, a project and its result, a comparison to peers the
   signer can actually make).
4. **Closing**: the recommendation or request restated, and how to reach the signer.
5. "Sincerely," and the signature block.

Rules:

- One to two pages. If the last page holds only the signature block or a line of address,
  tighten the body until it does not.
- Reuse facts from earlier letters for the same person only after checking they are still
  true; add what is new for this purpose and lead with it.
- Address it to the committee or office named in the material. If none is named, use the
  unit and leave the person as a `\todo`.

## File naming

The circulation copy goes in the folder above `letter/`:

- Committee letters: `P&T Letter, First Last, <Review Type>, <Month D, YYYY> - Draft.pdf`,
  and after signing the same name ending `- Signed.pdf`.
- Other letters: `Letter, First Last, <Purpose>, <Month D, YYYY> - Draft.pdf`.

If earlier letters in the same place use a different pattern, follow theirs. Set the name
without the ` - Draft.pdf` ending as `title` in the justfile; `just draft` makes the copy
and refuses while any TODO remains.

## Review checklist before reporting

- `just check` builds with no errors.
- Every TODO still in the letter is one the material cannot resolve, and each is listed
  in the report with what would resolve it.
- The printed date is the signing day and is not after the deadline.
- Names are written uniformly throughout, including the address block and signature lines.
- Every number, title, and award traces to a document in the folder.
- No signature line is split from its text; the ombudsperson certification and signature
  line share a page; the last page is not a stray line.
