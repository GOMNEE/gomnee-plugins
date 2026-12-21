# Gomnee editorial standard

Gomnee holds one Article standard for every workspace. It blocks only what is
false, broken or not the company's to publish, and records everything else as
advice. The Article read returns the standard in force under
`proposalGuidance.standard`: the barriers in plain words, the house targets and
the brief to write. Follow that text when it differs from this page.

## What blocks approval

| Barrier                                | What to do                                                                                             |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Claims are sourced                     | Cite a retained public source for every factual claim, and publish no claim marked unsupported         |
| Tests, verification and dates are real | Never present a test, a run or a date that did not happen                                              |
| Matches the current brief              | Write the draft against the brief now applied, with its section keys in the same order                 |
| Finished text                          | Leave no placeholder, and close and label every code block                                             |
| Byline and images can be published     | Name the real author or publishing organization; confirm rights and write alt text for each image      |
| A comparison keeps its shape           | For the comparison format: a method section, a table, and the comparison written as its own typed part |

Fix a blocker in a new revision, naming the exact words from each finding's
`locations`. Where a barrier allows a waiver, only the person waives it, with
their reason, when they sign in Gomnee. Sign for the person only when they ask
you to in this conversation, with `gomnee_sign_article`, and only a draft
nothing blocks. Never waive or write a waiver reason for them. The owner's
automatic approval approves only a draft nothing blocks.

## What is advice

Search phrases, the search title and description, links, length, paragraph and
heading rhythm, planned structure, visible evidence, media and structured data.
Gomnee reports a miss as a warning. A warning never blocks and needs no waiver:
fix it where that improves the Article and leave it where it does not. The
editor's scorecard is guidance too. Weigh its notes as suggestions; a suggested
line is not an instruction.

The targets are in [house-defaults.md](house-defaults.md).

## The brief

A brief is short. Write it from the example the Article read returns.

| Field       | Write                                                                   |
| ----------- | ----------------------------------------------------------------------- |
| Title       | A working title. The draft may change it                                |
| Main phrase | Copy it from the accepted planned item. Never invent it                 |
| Format      | Explainer, tutorial, comparison or other, chosen from the reader's task |
| Reader      | Who reads it and what they need to get done                             |
| Sections    | Each with a key, a heading and its purpose, in reading order            |

Add only when they help: the sources to write from, up to six related phrases,
a target length, and notes on the angle, the voice, questions to answer and
what not to claim.

The brief carries no claims. The draft states its own claims and cites a
retained public source for each. The brief expresses the accepted Strategy: it
must not invent a new Territory, Demand, audience, offer or positioning claim.

## Every publishable Article

- **One accepted purpose.** It executes the accepted planned item and serves
  its Demand. No second strategy.
- **Explicit reader and task.** A reviewer can say who needs it and what they
  can do afterwards.
- **Honest title, early answer.** The title's promise is kept; the opening
  answers before background.
- **Useful, bounded coverage.** The reader's questions answered, limits
  visible, no padding.
- **An identifiable contribution.** Company expertise, worked reasoning, a
  tested procedure, a real local example, original evidence or a defensible
  perspective. Paraphrasing ranking pages is not a contribution.
- **Material claims supported.** Numbers, quotes, comparisons, product
  capabilities and consequential advice cite evidence; uncertainty is stated
  where it changes the answer. Connective explanation and clearly labelled
  opinion need no citation.
- **Truthful attribution.** Sources and contributors are represented
  accurately. Never invent an author, expert, customer or experience.
- **Readable and usable.** Logical headings, meaningful links, plain prose,
  usable on a phone.
- **Honest currency.** Volatile facts carry an as-of context.

A labelled hypothetical example may explain reasoning. Its invented details
need no citation, but its factual premises do, and it never establishes a
product capability, a customer result or a real test.

## Formats

| Format                | Must contain                                                                                                    | Common failure                                                      |
| --------------------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| Explainer             | Direct answer, scope, distinctions, application                                                                 | Long introduction before a simple answer                            |
| How-to                | Goal, prerequisites, ordered steps, expected result, verification, likely failures                              | Steps that need unstated inputs; untested steps presented as tested |
| Comparison            | Use case, inclusion criteria, consistent dimensions, trade-offs, conditional recommendation, disclosed interest | Undisclosed self-ranking, invented testing                          |
| Case study            | Starting point, intervention, time window, outcome, evidence, limits                                            | A percentage without a baseline; unjustified causation              |
| Examples or list      | Selection principle, each example with interpretation, synthesis                                                | A gallery with no criteria                                          |
| Opinion               | Thesis, reasoning, evidence, fair counter-argument, implication                                                 | A contrarian headline over generic prose                            |
| News or change        | What happened and when, primary source, who is affected, known versus uncertain, next action                    | Speculation presented as released                                   |
| Template or checklist | The usable artifact, instructions, example, limits                                                              | Promising a resource that is absent                                 |

Choose the format from the reader task. A table alone does not make a
comparison: comparisons evaluate actual alternatives using a disclosed method.
A tutorial written from documentation says so plainly and never presents
documentation as a run. Health, finance, legal and safety topics need
specialist review and explicit scope limits.

## Headlines and openings

- State the specific benefit or answer the reader gets. Put the search phrase
  in naturally, early when it reads well.
- Useful headline shapes: a direct answer ("How to…", "What… means for…"), a
  specific number that is real, a comparison with its criterion, or a clear
  problem statement. Avoid a curiosity gap the Article does not pay off.
- Open with the answer, the decision or the first useful step. A question,
  statistic or scenario is a good hook only when it is true and relevant.

The first section should advance the opening with reasoning, evidence or
application. Read them together and remove a repeated answer that adds nothing.

## Never

- Padding, repetitive keywords or decorative modules to reach a target.
- The exact keyword in every heading or image description.
- An FAQ, conclusion, numbered list or stock image on every Article.
- A third-party optimisation score or a self-assigned quality score.
- Invented bylines, testimonials, quotes, test results or first-person stories.
- Dates advanced without a real change.
- Near-duplicate pages for keyword variations.
- Promises of rankings, rich results, AI citations, traffic or revenue.

Adapted in part from Anthropic's marketing plugin content guidance (Apache-2.0).
See `THIRD_PARTY_NOTICES.md`.
