<!-- case: 03-numbers-dont-add-up | skill loaded: yes -->

**Summary**: Fatima, batch B7. 30 files checked, 5 with errors. Accuracy 83.3%.

**What went well**: 25 of the 30 files had no errors.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| F-07 | Speaker labels were swapped | Swap the labels so each line goes to the right speaker [which segments] | Major |
| F-12 | Missing [inaudible] tag | Add `[inaudible]` where the audio can't be made out [timestamp] | Minor |
| F-19 | Timestamps off by more than 1s | Line up timestamps with the audio, within 1s [segments affected] | Minor |
| F-20 | Timestamps off by more than 1s | Line up timestamps with the audio, within 1s [segments affected] | Minor |
| F-28 | Timestamps off by more than 1s | Line up timestamps with the audio, within 1s [segments affected] | Minor |

**Pattern**: Timestamp drift was the most common error, in 3 of the 5 files (F-19, F-20, F-28).

**Next steps**
1. Before you submit, play back each segment boundary and check the timestamp is within 1s of the audio (F-19, F-20, F-28).
2. In files with more than one speaker, check the first few lines against the audio to confirm who is speaking before you label the rest (F-07).
3. Each time you can't make out a section, mark it with `[inaudible]` instead of leaving it blank or guessing (F-12).

---

**Notes for the reviewer**
- **Accuracy doesn't match your counts.** You wrote 90%, but 5 errors in 30 files gives 25/30 = 83.3%. I used 83.3%. 90% would mean only 3 files had errors.
- **Severity**: Your notes didn't give severities, so I set them myself. The swapped speaker labels are Major because they're a wrong label. The missing [inaudible] tag and the timestamps are Minor. If your guidelines treat a missing [inaudible] tag as a content error, change F-12 to Major.
- **Missing details**: The notes didn't say which segments or timestamps were affected in each file, so those are in [brackets]. Add them if you have them so Fatima can find each fix.
