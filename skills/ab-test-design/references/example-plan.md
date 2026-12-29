# Example plan and an example no go

Both use made up numbers, marked illustrative, and real calculator output.

## A plan that is a go
**Setting.** The checkout of a mid sized shop. 260 people a day start checkout and 24 percent of them order (illustrative).

1. **Go.** The change answers a counted doubt, and the size is reached in four whole weeks.
2. **Hypothesis.** Because 14 of 60 answers to "what is stopping you today" named the return cost, we believe one line on free returns beside the total will raise orders per checkout started. We will know when it moves by at least 12 percent over four weeks.
3. **Metrics**

| Metric | Role | How it is counted | Limit |
|---|---|---|---|
| Orders per checkout started | Primary | One per person, within 7 days of entry | |
| Revenue per checkout started | Guardrail | All orders, refunds taken off later | Not clearly below control |
| Return rate | Guardrail | Items sent back within 30 days | No more than 2 points above control |
| Payment errors | Guardrail | Errors per payment try, daily | Stop if double the control |

4. **Size**

```
$ python scripts/sample_size.py --baseline 0.24 --mde 0.12 --daily-visitors 260
Baseline conversion rate   24.00%
Rate the test can detect   26.88% (relative change +12%)
Confidence and power       95% and 80%
Visitors per variant       3,589
Visitors in total          7,178 across 2 variants
Days of traffic needed     28
Planned run time           4 full weeks
Verdict                    Feasible. Fix the end date now and do not stop early.
```

There is no slack in 28 days. If traffic dips, the end moves by a whole week, and this is written in the plan before launch.

5. **Variant.** Under the total, "Free returns for 30 days. Label in the box." Same size as the delivery line. Nothing else changes. On phones it stays above the button.
6. **Checks.** Seen in all payment methods and both languages, terms confirmed by the owner, one test order for each version.
7. **Decision rule.** Interval clear of zero and guardrails inside limits means ship. The return rate is read 30 days after the last entry, so the final decision waits for it. A flat result means keep the line only if the business wants to state it anyway.
8. **Plan verdict.** Ready to launch. One weak spot, the 24 percent comes from a single month.

**What makes it a good plan.** The return rate is the honest cost of this change, and it is in the plan from the start.

## A request that is a no go
**Asked.** Test button colour, headline and a shorter form together on a quote page with 600 visitors a day and a 4 percent rate, aim for 10 percent, look every morning, stop at 95 percent.

- **No go as asked.** A 10 percent lift needs 39,475 visitors in each version. At 600 a day that is 132 days, planned as 19 weeks.
- **Looking every morning and stopping at the first good reading** would make a false winner far more likely than the 5 percent it appears to be. Fix the end date.
- **Three changes.** The colour has no problem behind it, so drop it. The headline and the shorter form can go together as one bold version, "less work, clearer offer", if you only need to know whether the package wins.
- **What this page can do**

| Weeks | Smallest lift it can detect |
|---|---|
| 2 | 32% |
| 4 | 22% |
| 6 | 18% |
| 8 | 16% |

- **Recommended.** The bold version for four weeks, aiming at 22 percent or more. Primary metric is quote requests per visitor, with the share that sales calls qualified as guardrail.
- **Otherwise.** Ship the shorter form if its cut fields are clearly unused, and compare four weeks before and after.
