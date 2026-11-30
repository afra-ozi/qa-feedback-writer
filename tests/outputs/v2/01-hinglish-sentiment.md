<!-- case: 01-hinglish-sentiment | skill loaded: yes -->

**Summary**: Rohit, Batch 14. 40 tasks checked, 4 had errors. Accuracy is 90.0%.

**What went well**: The work was good overall, and the other 36 tasks had no errors.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| T-1032 | Labelled Neutral, but the text is sarcastic | Negative | Major |
| T-1040 | Sarcasm missed and labelled Neutral | Negative | Major |
| T-1041 | Sarcasm missed and labelled Neutral | Negative | Major |
| T-1055 | PII not removed: the customer's phone number was left in the text | Remove the phone number from the text | Critical |

**Pattern**: Missed sarcasm (3 of 4 errors). Sarcastic text was labelled by its literal wording, not by what it actually means.

**Next steps**
1. Before giving a sentiment label, check whether the text is sarcastic. If it is, label what it really means, which is usually Negative (T-1032, T-1040, T-1041).
2. Go back over T-1032, T-1040 and T-1041 and look for the cues that show sarcasm, so you can spot them next time.
3. Check every text for PII such as phone numbers before you submit it, and remove any you find (T-1055).

---

**Notes for the reviewer**
- Your notes only say "same sarcasm miss" for T-1040 and T-1041. I assumed they were also labelled Neutral and should be Negative, like T-1032. Please change this if their original labels were different.
- You didn't give severity levels, so I used the defaults: Major for wrong labels and Critical for PII left in.
