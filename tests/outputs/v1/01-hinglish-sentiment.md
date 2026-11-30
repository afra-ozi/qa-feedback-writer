<!-- case: 01-hinglish-sentiment | skill loaded: yes -->

**Summary**: Rohit, Batch 14. 40 tasks checked, 4 with errors. Accuracy: **90%** (36/40).

**What went well**: Most of the batch was labeled correctly, and the work was good overall.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| T-1032 | Labeled Neutral, but the text is sarcastic | Negative | Major |
| T-1040 | Sarcasm missed, sentiment labeled wrong (same issue as T-1032) | Negative | Major |
| T-1041 | Sarcasm missed, sentiment labeled wrong (same issue as T-1032) | Negative | Major |
| T-1055 | PII not removed: the customer's phone number was left in the text | Phone number redacted | Critical |

**Pattern**: 3 of the 4 errors came from missing sarcasm. The sentiment was read from the literal words, not from what the text actually means.

**Next steps**
1. Before giving a sentiment label, check for sarcasm. Look for praise that clashes with a bad experience, exaggeration, or phrases like "great, just great." When the text is sarcastic, label what it really means (usually Negative).
2. Before you submit each task, scan the text for PII (phone numbers, emails, addresses, names) and make sure all of it is removed.
3. Look at T-1032, T-1040 and T-1041 again to compare them with your labels, and use them as reference examples for later batches.

---

Your notes didn't say what labels T-1040 and T-1041 had, so I only called them "sarcasm missed" and gave Negative as the correct answer, the same as T-1032. If they had a different label, I can add it.
