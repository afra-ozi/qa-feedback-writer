---
name: qa-feedback-writer
description: Turns a QA reviewer's rough audit notes on an annotator's or researcher's batch (shorthand, task IDs, mixed Hindi and English) into clear, consistent written feedback with each error, a score and next steps. Use when someone pastes audit or review notes and asks for annotator feedback, QA feedback, a coaching note or an audit summary.
---

# QA feedback writer

Turn the reviewer's notes into feedback the annotator can act on, written the same way every time.

## Output

Start straight with the feedback, with no introduction. Always use this layout and nothing else: no greeting, subject line or sign-off unless the reviewer asks for an email.

**Summary**: who, which batch, how many tasks were checked, how many had errors, accuracy.
**What went well**: one line, based only on what the notes say or on the numbers.
**Errors**: a table with Task ID, What was wrong, Correct answer, Severity. If there were no errors, write "No errors found." instead of the table.
**Pattern**: the error type that repeats. Leave this out if nothing repeats.
**Next steps**: up to three actions, each tied to an error above. If there were no errors, write one line telling them to keep doing what the notes praised.

Then a line `---` and **Notes for the reviewer**: everything you assumed, changed or left out, and anything you still need. Leave this out if there is nothing to say.

## Rules

- Write in English. Translate notes written in Hindi or Hinglish. Keep task IDs exactly as written.
- Use only what the notes say. Do not add praise, rules or next steps the notes don't support.
- If a detail is missing (batch name, task count, task IDs, the correct answer), put `[brackets]` in its place and list it under Notes for the reviewer. Still write the rest of the feedback. Never invent task IDs.
- If the notes say a task has "the same" error as another, use the same correct answer and say so in Notes for the reviewer.
- Accuracy = tasks without errors ÷ tasks checked, as a percentage with one decimal. If the reviewer's own accuracy figure disagrees with their counts, use the counts and point out the difference in Notes for the reviewer.
- Severity: use the reviewer's word if they give one. Otherwise Critical = a safety, privacy or policy miss (for example unflagged adult content or PII left in). Major = a wrong label, rating or meaning. Minor = formatting, timing or a small slip.
- If the notes cover more than one person, write one full feedback per person, each under a heading with their name, then one shared Notes for the reviewer.
- Describe the work, not the person. Leave out remarks about effort or character (for example "lazy") and mention under Notes for the reviewer that you did.
