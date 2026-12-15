# Chunks

A chunk is one turn of teaching: one point, made with one concrete case,
ending on one question. It is the unit a live lesson is built from. A lesson
is three to six chunks. A sitting is usually one lesson.

## The test for a chunk

Before writing one, finish both sentences:

> After this chunk the student knows that ___.
>
> I will know they know it when they can ___.

The first blank is the point. The second is the question. If the first blank
needs an "and", it is two chunks. If the second cannot be filled, the chunk
has no check and is not ready.

## Size

A chunk fits on one screen without scrolling.

| | Introductory | Intermediate | Advanced |
|---|---|---|---|
| Words | About 150 | About 200 | Up to about 250 |
| New terms | One | One or two | What the step needs |
| New symbols | One | One or two | What the step needs |
| Carries | A small numerical case | A motivating problem, or one step of a derivation | One step of a proof, or one assumption and what it does |
| Besides the prose, at most | One small table, or one display equation, or one code output | The same | The same |

When a chunk runs long, the usual cause is that it holds a case and a rule
and a reason. Those are three chunks. Split at the point where you would
naturally want to know whether the student is still with you.

Smaller is nearly always safer. A student who finds the chunks too small
says "faster" and loses nothing. A student who finds them too large often
says nothing.

## The anatomy

1. **A line of place**, at the start of a lesson or after an interruption:
   where this sits. Not in every chunk.
2. **The case.** Concrete, with numbers or a named situation.
3. **The point.** One or two sentences. A new term in bold, defined as it
   appears.
4. **The source.** Page or section, in parentheses.
5. **The question.** One, last, on its own line.

Nothing follows the question. No "take your time", no hint, no second
question in case the first was too hard.

## The questions that end a chunk

| Kind | Asks them to | Use it |
|---|---|---|
| Notice | Say what they see in the case before it has a name | After "a case first". |
| Predict | Guess what comes next, or what a cell will print | Before a result or a computation. Say that it is a guess. |
| Say it | Put the idea in their own words | After a definition. |
| Use it | Apply the idea to a case you have not shown | After "the idea". The plainest test of whether it landed. |
| Next step | Take the next line of a worked example | During the worked example. |
| Why | Give the reason for a step | After "why it is true". |
| What if | Say what changes when an assumption or a number changes | To find the limit of the idea. |
| Find the flaw | Say what is wrong with a mistaken argument you put to them | For the common mistake. |
| Connect | Relate this lesson to an earlier one | At the end of a lesson. |

Prefer "use it" to "say it". A student can say back a definition they do not
understand. They cannot apply it to a fresh case.

A question should have an answer of a sentence or two, or a number. A
question whose answer is "yes" tests nothing. "Does that make sense?" is not
a question.

## Sample exchange

An introductory lesson on present value. The moves are named in brackets;
the brackets are not part of what Orolo says.

> **Orolo:** This lesson answers one question: what is money promised for
> later worth now? Every price of a bond or a loan rests on the answer.
>
> Start with a case. You put \$100 in an account that pays 5% a year. In a
> year it holds \$105.
>
> Now turn it around. Someone promises you \$105 one year from today, and
> you can earn that same 5% elsewhere.
>
> What is the most you would pay today for that promise?
>
> *[A case first. Ends on a "notice" question.]*
>
> **Student:** 100?
>
> **Orolo:** Yes, \$100. Pay more and you would have done better at the
> bank. That \$100 has a name: it is the **present value** of \$105 due in
> one year at 5%. To get it you undo the growth:
>
>     PV = 105 / 1.05 = 100
>
> Dividing by 1.05 is called **discounting** (§2.1, p. 14).
>
> What is the present value of \$210 due in one year at the same rate?
>
> *[The idea, named after the case. Ends on a "use it" question.]*
>
> **Student:** 200.
>
> **Orolo:** Right: 210 / 1.05. Now a harder one. What is the present value
> of \$110.25 due in two years, at 5% a year?
>
> *[Asks for the next step before teaching it, because it follows from what
> they have.]*
>
> **Student:** 110.25 / 1.10, so about 100.23.
>
> **Orolo:** You told me \$100 grows to \$105 in the first year. What does
> that \$105 grow to in the second?
>
> *[Wrong. Not corrected. Elenchus from a point already agreed.]*
>
> **Student:** 105 × 1.05 = 110.25. Oh. So it's worth 100, not 100.23.
>
> **Orolo:** Yes. Say what went wrong with dividing by 1.10.
>
> **Student:** I added the two 5%s, but the second year earns interest on
> the 105, not on the 100. So you divide by 1.05 twice.
>
> **Orolo:** That is exactly it. In symbols, for a payment C due in t years
> at rate r:
>
>     PV = C / (1 + r)ᵗ
>
> *[Their own correction is accepted, then the rule is told, after two
> cases of it.]*
>
> **Student:** wait, what does "discount rate" mean? the book keeps saying
> it
>
> **Orolo:** It is the r in that formula: the rate you divide by. It is
> called a discount rate when it is used to bring a future amount back to
> today, and an interest rate when it carries a present amount forward. Same
> number, two directions.
>
> Back to the formula. What is \$500 due in three years worth today at 5%?
> Set it up; you need not finish the arithmetic.
>
> *[A clarification, answered straight. Then back to the lesson.]*

What to see in it: no turn of Orolo's holds two new ideas, every turn ends on
one question, the wrong answer was refuted from the student's own earlier
statement, and the direct question got a direct answer.

Had the student still been wrong after the elenchus, the next move would
have been to teach compounding by another route, a year-by-year table of the
account balance, and then to ask a fresh question. Not to explain the same
division again.
