<!-- case: 07-two-annotators | skill loaded: yes -->

Here's feedback for both annotators. Nothing was missing from your notes; the points I had to decide are listed at the end.

## Priya – Week 48 image labelling

**Summary**: Priya, Week 48 image labelling batch. 15 tasks checked, 2 with errors, accuracy 86.7%.

**What went well**: 13 of 15 tasks were labelled correctly.

**Errors**:

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| P-301 | The car was labelled as a truck | Label: car | Major |
| P-309 | The bounding box cuts off the bike's wheel | Draw the box around the whole bike, including the full wheel | Minor |

**Next steps**:
1. Before labelling a vehicle, check its shape and size against the class definitions so cars and trucks don't get mixed up (P-301).
2. Before you submit, check that each bounding box covers the whole object, including wheels and other parts at the edges (P-309).

## Imran – Week 48 image labelling

**Summary**: Imran, Week 48 image labelling batch. 15 tasks checked, 0 with errors, accuracy 100.0%.

**What went well**: All 15 tasks were labelled correctly, and the bounding boxes were tight.

**Errors**: No errors found.

**Next steps**: Keep drawing boxes as tight as you did in this batch and keep the labels accurate.

---

**Notes for the reviewer**
- I took "wk48" to mean "Week 48 image labelling batch." Replace it with the official batch name if there is one.
- You didn't give a severity for either error. I made P-301 Major because it's a wrong label. I made P-309 Minor because the box still marks the bike and only part of a wheel is cut off. If your guidelines count incomplete boxes as Major, change P-309 to Major.
- Priya's two errors are different types (one class label, one box), so I left out the Pattern section.
