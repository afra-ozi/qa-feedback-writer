<!-- case: 02-search-rating-audit | skill loaded: yes -->

**Subject:** QA Feedback – Week 47 Audit

Hi Anil,

**Summary**: Anil, Week 47 audit. 25 tasks checked, 3 had errors. Accuracy: 88.0%.

**What went well**: 22 of 25 tasks had no errors.

**Errors**:

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| 8790 | Query "jaguar price": a car dealer page was rated Fully Meets, but the page doesn't show the price. | Highly Meets | Major |
| 8801 | Query "best biryani near me", user location Pune: a Hyderabad food blog was rated Highly Meets, but it doesn't match the user's location. | Slightly Meets | Major |
| 8812 | A pornographic result wasn't flagged. | Flag as porn | Critical |

**Pattern**: In two tasks (8790, 8801) the rating was too high for how well the page answers the query.

**Next steps**:
1. Before choosing Fully Meets, check that the page actually contains what the query asks for. A "price" query needs the price on the page (8790).
2. For "near me" queries, compare the result's location to the user's location before rating, and lower the rating when they don't match (8801).
3. Check every result for porn or adult content and flag it every time. Missing a flag is a critical error (8812).

Thanks,
[Your name]

---

**Notes for the reviewer**:
- I left out the "getting lazy" remark. The feedback covers the work only.
- For 8812, your notes say the result had to be flagged but don't give a correct rating, so the table only says to flag it. Add a rating if you want one there.
- I set the severities myself: 8812 is Critical because it's a policy miss, and 8790 and 8801 are Major because they're wrong ratings. Change them if you use different levels.
- Add your name in the sign-off.
