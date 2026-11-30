<!-- case: 03-numbers-dont-add-up | skill loaded: yes -->

**Summary**: Fatima, transcription batch B7. 30 files checked, 5 with errors. Accuracy is 83.3%.

**What went well**: 25 of the 30 files had no errors.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| F-07 | Speaker labels were swapped | Each line labelled with the speaker who actually said it [which segments or speakers] | Major |
| F-12 | An `[inaudible]` tag was missing | `[inaudible]` tag added where the audio can't be made out [timestamp] | Minor |
| F-19 | Timestamps were off by more than 1s | Timestamps within 1s of the audio [correct times] | Minor |
| F-20 | Timestamps were off by more than 1s | Timestamps within 1s of the audio [correct times] | Minor |
| F-28 | Timestamps were off by more than 1s | Timestamps within 1s of the audio [correct times] | Minor |

**Pattern**: Timestamp drift. Three of the five errors (F-19, F-20, F-28) were timestamps off by more than 1 second.

**Next steps**
1. Before you submit, play back each segment and check that the start and end times are within 1s of the audio (F-19, F-20, F-28).
2. In files with more than one speaker, check the first few labels against the voices before you continue, so a swap doesn't run through the whole file (F-07).
3. Add an `[inaudible]` tag wherever the speech can't be made out, rather than leaving the gap unmarked (F-12).

---

**Notes for the reviewer**
- **Accuracy:** your notes say 90%, but 30 checked with 5 in error gives 25 ÷ 30 = **83.3%**. I used 83.3%. If 90% is the right figure, then 3 files had errors, not 5, and the counts need changing.
- **Severity:** your notes didn't give any, so I set them myself. The swapped speaker labels are Major because they're wrong labels. The missing tag and the timestamps are Minor because they're formatting and timing errors. Change them if your rubric says otherwise.
- **Missing details:** I put brackets where I didn't have the specifics. For F-07 that's which segments or speakers were swapped, for F-12 where the `[inaudible]` tag belonged, and for F-19, F-20 and F-28 the correct times or how far off they were. Fill these in if you want the note to be more exact.
- The timestamp errors were listed as one group, so I gave all three the same correct answer.
