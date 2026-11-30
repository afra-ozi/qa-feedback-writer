<!-- case: 06-hindi-transcription | skill loaded: yes -->

**Summary**: Saleem, Batch 9. 20 audio tasks checked, 3 with errors. Accuracy: 85% (17/20).

**What went well**: 17 of 20 transcriptions were correct with no issues. Overall transcription quality in this batch is solid.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| A-221 | The word "नहीं" was left out, which reversed the meaning of the sentence. | Transcribe "नहीं" exactly where the speaker says it, so the sentence keeps its intended (negative) meaning. | Major |
| A-230 | The timestamp is 2 seconds behind the audio. | Line the timestamp up with the moment the speech actually starts. | Minor |
| A-233 | The filler "um" was not tagged. | Mark the filler with the `[um]` tag where it occurs. | Minor |

**Pattern**: No error type repeats. All three are small misses in precision: one missing word, one timing offset, one missing tag.

**Next steps**
1. Before submitting, replay each segment once, paying close attention to negations such as "नहीं", "न" and "मत", since dropping one reverses the meaning.
2. Check that each timestamp's start time matches the start of the speech in the waveform.
3. On the final pass, listen for fillers (um, uh, etc.) and confirm each one has its tag.

---

Your notes didn't include the exact sentence for A-221 or the correct time for A-230, so the "Correct answer" column describes the fix instead of quoting it. You can add those details if you have them. Under the skill's rules, timestamp errors count as "Minor". If your project treats a 2-second offset as more serious, change A-230 to "Major".
