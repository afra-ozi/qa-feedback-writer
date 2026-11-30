<!-- case: 02-search-rating-audit | skill loaded: yes -->

**Subject:** QA feedback: Week 47 audit

Hi Anil,

**Summary**: I audited 25 of your tasks from Week 47. 3 had errors, so your accuracy is **88.0%** (22/25).

**What went well**: 22 of the 25 tasks were rated correctly.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| 8790 | Query "jaguar price": a car dealer page was rated Fully Meets, but the page doesn't show the price. | Highly Meets | Major |
| 8801 | Query "best biryani near me", user location Pune: a Hyderabad food blog was rated Highly Meets, but the result isn't local to the user. | Slightly Meets | Major |
| 8812 | A porn result wasn't flagged. | Flag as porn | Critical |

**Pattern**: In two tasks (8790, 8801) the rating was too high because the result didn't fully answer the query. In 8790 the price was missing, and in 8801 the location didn't match.

**Next steps**
1. Before you give Fully Meets, check that the page actually contains what the query asks for, like the price for a "price" query (8790).
2. For "near me" queries, compare the result's location with the user's location. A result from another city should be rated much lower (8801).
3. Check every result for adult content and flag any porn result, whatever its rating (8812).

Thanks,
[Your name]

---

**Notes for the reviewer**
- I left out the "getting lazy" comment. The email covers only the work, which keeps it fair and easier for Anil to act on.
- The email refers to Anil as "you" because their pronouns weren't stated.
- For 8812 your notes only say the result must be flagged. If its rating was also wrong, send me the correct rating and I'll add it.
- "Week 47" is from your "wk47". Add the project or batch name if your team uses one.
- Fill in your name in the sign-off.
