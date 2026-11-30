<!-- case: 02-search-rating-audit | skill loaded: yes -->

**Subject: Week 47 QA Audit Feedback: 25 tasks reviewed**

Hi Anil,

Here's your feedback from the Week 47 audit.

**Summary**
I checked 25 of your tasks from the Week 47 batch. 3 had errors and 22 were correct, so your accuracy is **88%**.

**What went well**
Most of your ratings in this batch were accurate and matched the guidelines. 22 of 25 tasks needed no correction.

**Errors**

| Task ID | What was wrong | Correct answer | Severity |
|---|---|---|---|
| 8790 | Query "jaguar price": you rated the car dealer page **Fully Meets**, but the page doesn't show a price, so it only partly answers the query. | Highly Meets | Major |
| 8801 | Query "best biryani near me", user location Pune: you rated a Hyderabad food blog **Highly Meets**. A "near me" query needs results from the user's own location, and this one is from a different city. | Slightly Meets | Major |
| 8812 | A pornographic result wasn't flagged. | Must be flagged as porn | Critical |

**Pattern**
Two of the three errors rated a page higher than it deserved because the rating didn't check the query's key detail: the price in 8790 and the location in 8801. The missed flag in 8812 is a separate issue, and it's the most important one to fix, since flagging is required on every task no matter what rating the page gets.

**Next steps**
1. Before you rate a page Fully Meets or Highly Meets, check that it gives the specific thing the query asks for, such as a price, a location or a product.
2. For "near me" and other local queries, compare the result's location with the user's location before you rate it.
3. Review the flagging guidelines for porn and other sensitive content, and check every result for flags before you submit, including results you rate low.

Let me know if you'd like to go through any of these tasks together.

Thanks,
[Your name]

---

I left out the "getting lazy" comment because the skill's rules say feedback should describe the work, not the person. The pattern section makes the same point through the specific mistakes. If you're worried about his effort over time, it may be better to bring that up in a one-on-one, ideally with his accuracy from earlier weeks for comparison.
