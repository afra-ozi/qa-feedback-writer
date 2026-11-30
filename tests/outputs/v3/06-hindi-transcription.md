<!-- case: 06-hindi-transcription | skill loaded: yes -->

**Summary**: Saleem, Batch 9. 20 audio tasks checked, 3 with errors. Accuracy 85.0%.

**What went well**: 17 of the 20 audio tasks had no errors.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| A-221 | The word "नहीं" ("not") was left out, which reversed the meaning of the sentence. | Transcribe "नहीं" where the speaker says it: `[full corrected sentence]` | Major |
| A-230 | The timestamp is 2 seconds behind the audio. | Line the timestamp up with the audio by moving it 2 seconds: `[correct timestamp]` | Minor |
| A-233 | A filler sound was not tagged. | Tag the filler as `[um]` where it occurs. | Minor |

**Next steps**
1. Before you submit, play the audio again and check for negation words like "नहीं", "मत" and "ना". Leaving one out reverses the meaning (A-221).
2. Check each timestamp against the waveform or playback position so it matches when the speech actually starts (A-230).
3. Listen for fillers such as "um" and tag each one as `[um]` (A-233).

---

**Notes for the reviewer**
- **A-221:** The notes don't include the full corrected sentence, so I left `[full corrected sentence]` as a placeholder. Please add it.
- **A-230:** The notes don't give the correct timestamp, so I left `[correct timestamp]` as a placeholder. "2 सेकंड पीछे" could mean the timestamp is 2 seconds early or 2 seconds late. I described the fix as "moving it 2 seconds" so it doesn't pick a direction. Please confirm which way it's off.
- **Severity:** You didn't give severities, so I set them by type. A meaning change is Major. Timing and tagging are Minor.
- **Pattern:** I left this section out because the three errors are all different types.
