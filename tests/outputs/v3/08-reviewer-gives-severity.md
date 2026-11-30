<!-- case: 08-reviewer-gives-severity | skill loaded: yes -->

**Summary**: Neha, Search Ads Batch 3. 20 tasks checked, 2 with errors. Accuracy: 90.0%.

**What went well**: 18 of the 20 tasks checked had no errors.

**Errors**:

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| AD-55 | Ad was rated Relevant, but the ad is for a different city than the one in the search | Not Relevant | Major |
| AD-61 | Comment box was left empty | Fill in the comment box with [required comment content] | Minor |

**Next steps**:
1. Before rating an ad Relevant, check that its location matches the city in the search. A city mismatch makes the ad Not Relevant (AD-55).
2. Before you submit a task, make sure the comment box is filled in (AD-61).

---

**Notes for the reviewer**
- AD-61: your notes don't say what the comment should have said, so the correct answer only says to fill in the box. If you want Neha to see the expected comment, tell me what it was and I'll add it.
- The two errors are different types, so I left out the Pattern section.
