<!-- case: 07-two-annotators | skill loaded: yes -->

## Priya

**Summary**: Priya, Week 48 image labelling batch. 15 tasks checked, 2 with errors, accuracy 86.7%.

**What went well**: 13 of the 15 tasks were correct.

**Errors**:

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| P-301 | A car was labelled as a truck | Car | Major |
| P-309 | The bounding box cuts off the bike's wheel | A box that covers the whole bike, including the wheel | Minor |

**Next steps**:
1. Before you submit a vehicle label, check the class against the object's features, such as size, body shape and cargo bed. (P-301)
2. Make sure every bounding box covers the whole object, all the way to its outer edges, wheels included. (P-309)

## Imran

**Summary**: Imran, Week 48 image labelling batch. 15 tasks checked, 0 with errors, accuracy 100.0%.

**What went well**: All 15 tasks were labelled correctly and the bounding boxes were tight.

**Errors**: No errors found.

**Next steps**: Keep labelling this accurately and keep your bounding boxes this tight.

---

**Notes for the reviewer**
- I took the batch name "Week 48 image labelling" from "wk48". Swap in the official batch name if there is one.
- You didn't give severities, so I assigned them. P-301 is Major because it's a wrong label. P-309 is Minor because it's a box-placement slip. If your team counts box errors as Major, change P-309.
- The notes don't give a correct answer for P-309, so I wrote it as "a box that covers the whole bike."
- The notes had nothing positive about Priya's work, so her "What went well" line comes from the counts only.
