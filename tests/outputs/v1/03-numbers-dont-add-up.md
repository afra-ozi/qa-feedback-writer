<!-- case: 03-numbers-dont-add-up | skill loaded: yes -->

**QA Feedback: Fatima, Transcription Batch B7**

**Summary**
30 files checked in batch B7. 5 had errors and 25 were clean, so accuracy is **83.3%**.

**What went well**
Most of the batch (25 of 30 files) had no errors. Transcription quality was consistent across those files.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| F-07 | Speaker labels swapped | Each turn labelled with the speaker who actually said it | Major |
| F-12 | Unclear audio not tagged | Add an `[inaudible]` tag where speech can't be made out | Minor |
| F-19 | Timestamp off by more than 1s | Timestamp within 1s of the actual audio | Minor |
| F-20 | Timestamp off by more than 1s | Timestamp within 1s of the actual audio | Minor |
| F-28 | Timestamp off by more than 1s | Timestamp within 1s of the actual audio | Minor |

**Pattern**
Timestamp drift is the error that repeats. It shows up in 3 of the 5 files with errors (F-19, F-20, F-28).

**Next steps**
1. Before submitting, play back the start of each segment and check its timestamp, especially in longer files where drift builds up.
2. Once a file is done, read through the speaker labels to confirm who says each turn, mainly in files with two or more speakers.
3. Whenever audio is unclear, add an `[inaudible]` tag instead of skipping it or guessing.

---

**Before you send this:**
- **Accuracy:** your notes say 90%, but 25 clean files out of 30 is 83.3%, so I used 83.3%. 90% would only hold if 3 files had errors. If F-19, F-20 and F-28 are the same issue and you meant to count them once, tell me and I'll change it.
- **Severity:** I rated the missing `[inaudible]` tag and the timestamp errors as Minor, as small slips. If your project's guidelines count timestamp accuracy as a core requirement, change those to Major.
