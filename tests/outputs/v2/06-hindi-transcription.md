<!-- case: 06-hindi-transcription | skill loaded: yes -->

**Summary**: Saleem, Batch 9. 20 audio tasks checked, 3 with errors. Accuracy: 85.0%.

**What went well**: 17 of the 20 audio tasks had no errors.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| A-221 | The word "नहीं" (not) was left out of the transcript, so the sentence means the opposite of what the speaker said. | Add "नहीं" where the speaker says it: [correct sentence] | Major |
| A-230 | The timestamp is 2 seconds behind the audio. | Move the timestamp 2 seconds so it matches the audio: [correct timestamp] | Minor |
| A-233 | The filler sound was not tagged. | Tag the filler as `[um]` where it occurs: [position in transcript] | Minor |

**Next steps**
1. Before you submit, listen again for negation words such as "नहीं", "मत" and "न". Leaving one out changes the meaning (A-221).
2. Check each timestamp against the waveform or playback so it lines up with where the speech starts (A-230).
3. Tag every filler sound (`[um]` and the like) while you transcribe. Don't leave it out of the transcript (A-233).

---

**Notes for the reviewer**
- I wrote the name as "Saleem" and the batch as "Batch 9", translated from the Hindi notes.
- I need these details to fill the brackets: the full correct sentence for A-221, the correct timestamp for A-230, and where the `[um]` belongs in A-233.
- I read "2 सेकंड पीछे" as "2 seconds behind/late". If you meant the timestamp is 2 seconds early, tell me and I'll fix the wording.
- The notes gave no severity, so I set it by the rule: a change in meaning is Major, and timing or tagging slips are Minor.
- The three errors are all different types, so I left out the Pattern section.
