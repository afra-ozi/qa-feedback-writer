# QA Feedback Writer

An AI skill that turns a QA reviewer's rough audit notes into clear, consistent feedback for an annotator. It works with shorthand, task IDs and notes in Hindi or Hinglish. It works in Claude Code, Codex and ChatGPT.

I spent years running quality checks on other people's labelling and research work and writing feedback on it. The audit notes are always messy, and the feedback always needs the same parts: what was checked, each error with the right answer, a score, and what to do next. This skill writes that feedback the same way every time, so the person can act on it straight away.

## What it does

Paste audit notes and ask for feedback. The skill returns:

- **Summary**: who, which batch, tasks checked, tasks with errors, and accuracy (worked out from the counts)
- **What went well**: based only on the notes or the numbers
- **Errors**: a table with Task ID, What was wrong, Correct answer and Severity (Critical, Major, Minor)
- **Pattern**: the error type that repeats, if any
- **Next steps**: up to three actions, each tied to an error
- **Notes for the reviewer**: anything it assumed, changed or still needs

It never invents task IDs or details. Missing facts become `[brackets]`. It uses the reviewer's own severity words when given, flags accuracy figures that don't match the counts, and drops remarks about a person's character ("lazy") so the feedback is about the work.

## Example: messy Hinglish notes in, clean feedback out

**Input** (pasted exactly like this, with no mention of the skill):

```text
rohit batch 14 audit - 40 checked
T-1032 label galat, neutral diya tha but sarcasm hai to negative hona chahiye
T-1040, T-1041 same sarcasm miss
T-1055 PII nahi hataya, customer ka phone no. text me reh gaya
baaki theek. overall acha kaam but sarcasm pe dhyan de
pls write his feedback
```

**Output** (Claude Code loaded the skill on its own from the description):

**Summary**: Rohit, Batch 14. 40 tasks checked, 4 with errors. Accuracy 90.0%.

**What went well**: Overall the work was good, and 36 of 40 tasks had no errors.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| T-1032 | Labelled Neutral, but the text is sarcastic | Negative | Major |
| T-1040 | Sarcasm missed, so the sentiment label is wrong | Negative | Major |
| T-1041 | Sarcasm missed, so the sentiment label is wrong | Negative | Major |
| T-1055 | PII not removed: the customer's phone number was left in the text | Phone number removed from the text | Critical |

**Pattern**: Sarcasm was missed in 3 tasks (T-1032, T-1040, T-1041). Each time, sarcastic text was labelled as if it meant what it literally says, not as negative.

**Next steps**
1. Before you label sentiment, check whether the text means the opposite of what it literally says. Sarcastic text should be labelled Negative (T-1032, T-1040, T-1041).
2. Before you submit each task, scan the text for PII such as phone numbers and remove all of it (T-1055).

---

**Notes for the reviewer**
- Your notes said T-1040 and T-1041 had the "same sarcasm miss" as T-1032. I gave them the same correct answer (Negative) and assumed they were also labelled Neutral. Please check this if they had a different label.
- I rated T-1055 as Critical because PII was left in, and the other three as Major because they're wrong labels. You didn't give any severities.
- I worked out the accuracy from your counts: 36 of 40 tasks without errors = 90.0%.

More inputs and outputs are in [`tests/`](tests). They include a reviewer whose accuracy figure didn't match their counts, notes in Hindi, notes with no errors, very sparse notes and notes covering two annotators. All names and task IDs in the examples are made up.

## Install

The repo itself is the skill folder: `SKILL.md` sits at the top.

**Claude Code**

```bash
git clone https://github.com/afra-ozi/qa-feedback-writer ~/.claude/skills/qa-feedback-writer
```

Restart Claude Code once, then paste your notes. You can also call it by name with `/qa-feedback-writer`. To share it with a team, clone it into a project's `.claude/skills/` folder instead.

**Codex**

```bash
git clone https://github.com/afra-ozi/qa-feedback-writer ~/.codex/skills/qa-feedback-writer
```

Call it with `$qa-feedback-writer`.

**ChatGPT**

Download `SKILL.md`, add it under **Plugins → Skills**, and call it with `@qa-feedback-writer`.

## How I tested it

`tests/run_tests.py` installs `SKILL.md` into a fresh, empty project and sends each case in `tests/cases/` to Claude Code exactly as a reviewer would type it. The skill is never named, so every run also checks that the description makes the tool load it. In all 22 runs the tool loaded the skill on its own.

```bash
python tests/run_tests.py v3      # needs the claude CLI, logged in
```

**Round 1 (6 new cases).** What slipped:
- The format changed between runs: one came out as an email with "Hi Anil … Thanks, [Your name]" and the rest didn't.
- With zero errors, it added next steps the notes never mentioned and an empty "None" row in the table.
- With very sparse notes ("2 minor mistakes"), it refused to write anything.
- Two things it got right by luck, with no rule behind them: catching an accuracy figure that didn't match the counts, and leaving out a "he is getting lazy" remark.

**Round 2.** I added rules for one fixed layout (email only when asked), "use only what the notes say", `[brackets]` for missing details, the accuracy check, using the reviewer's own severity words, and describing the work, not the person. I also added two cases it had never seen (two annotators in one note, and notes that give their own severity). Everything passed except one slip: with two annotators it added an introduction outside the layout.

**Round 3.** I added "start straight with the feedback" and "one full feedback per person". All 8 cases now follow the layout. Outputs from every round are in `tests/outputs/v1`, `v2` and `v3`.

## Files

```
SKILL.md              the skill (name, description, instructions)
tests/cases/          8 messy audit notes used for testing
tests/outputs/v1-v3/  what the skill wrote in each test round
tests/run_tests.py    re-runs the tests with the claude CLI
```

## License

MIT, © 2026 Afra Firdaus Momin
