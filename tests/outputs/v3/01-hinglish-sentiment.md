<!-- case: 01-hinglish-sentiment | skill loaded: yes -->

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
