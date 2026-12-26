---
name: ab-test-analysis
description: Read A/B test results and decide ship, drop or run again, with a sample ratio check, the lift with its confidence interval, statistical significance, guardrail metrics, cautions on segments and a plain write up of what was learned. Use when asked to analyse or interpret an A/B test or split test, whether a result is statistically significant, how to calculate significance or a p value, whether a test can be stopped early, what an inconclusive test means, why a winning test did not raise revenue, sample ratio mismatch, or how to write up an experiment. Use it whenever test numbers are shared, even when the sums look easy to do by hand, because it runs the validity checks and the significance calculator script.
metadata:
  version: 1.1.0
---

# A/B test analysis

A test result is a range, not a single number, and it only counts if the test itself was sound. This skill checks the test first, reads the result second, and ends with a decision and a record the next person can learn from.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/reading-results.md](references/reading-results.md) holds the causes of a failed split, the plain wording for each number, answers to the questions bosses ask, and the write up template.
- [references/result-checks.md](references/result-checks.md) holds every check on the run, people, counting, result, guardrails, segments and wording, each with its fault and fix. Run groups 1 to 3 at step 2 and the rest as you reach each step.
- [references/statistics.md](references/statistics.md) holds what each script assumes, with worked examples. Open it for small counts, segments, a changed split, money, or an argument about a number.
- `scripts/ab_significance.py` reads a conversion rate and checks the split.
- `scripts/money_test.py` reads revenue per visitor.
- `scripts/before_after.py` compares weeks before and after a change that was never split.

## Ground rules
- **Done without asking.** Running the scripts, reading exports, writing the log entry as a draft.
- **Asked first.** Switching a version on or off, extending a run, sharing the write up outside the team.
- **Never done.**
  - Reading the lift before the validity checks are written down.
  - Calling a segment a winner when it was picked after the fact.
  - Swapping the primary metric for one that moved.
  - Forecasting yearly revenue by multiplying the measured lift.
  - Hiding a loss or a flat result.

## Where the numbers come from
1. Raw counts of people and orders per version, exported at the planned end.
2. The testing tool's report. Note which statistics it uses, because its "chance to win" is not a p value.
3. A summary typed by someone, marked "as reported".

When the tool and the order system disagree, compare the gap in each version. The same gap in both means the lift is still readable. A gap in one version only is a tracking fault and voids the reading. Report both sets and never average them.

## Step 1. Restate the test and pick the case
Restate in four lines. The hypothesis with primary metric and guardrails *as written before launch*, the counts and the planned split and sample, the dates, and anything unusual in the period. With no written plan, say the reading is weaker because the metric may have been chosen after the result.

| Case | Do |
|---|---|
| One control, one variant, a rate | Steps 2 to 7 |
| Several variants | Compare each with the control, and divide 0.05 by the number of variants for `--alpha` |
| Revenue or order value | Steps 2 to 7, with `money_test.py` for the money |
| No split, change shipped to all | `before_after.py`, and the word "test" stays out of the report |
| Still running | Validity checks and harm only. Give the end date and stop |
| Popup or email against a held back group | Same method, with the planned share in `--split` |
| Tool reports Bayesian or sequential figures | Read them by that tool's rule. Use the scripts for the split check and as a cross check |

**Ask only when the answer changes the work.** Default in brackets.
- What was the planned sample? (Work out the size the test needed and judge against that.)
- Are the counts people or visits? (Assume visits if the tool does not say, and warn that repeat visits make results look surer than they are.)

## Step 2. Check the test before the result
| Check | Look for | If it fails |
|---|---|---|
| Sample | Planned visitors reached in *each* version | Unfinished. Give the date it will be reached |
| Time | Whole weeks, at least two, planned end kept | Weekday mix may be uneven. Say so, lower the confidence |
| Split | Script ratio check, p of 0.001 or more | **Void.** Find the cause, run again |
| Counting | One conversion per person, same rule in both | Recount before reading |
| Changes | No edit to variant, split, metric or price | Split the run at the change, usually void |
| Outside events | Sale, outage, press, stock out | Both groups met it equally in a true split. Note it, and doubt how far the result carries over |
| Overlap | Another test on the same people | Check that both groups had an equal share of it |
| Display | Errors and load time similar | A slower variant was tested on speed as well as on the idea |

```
python scripts/ab_significance.py --visitors-a 10480 --conversions-a 314 --visitors-b 10391 --conversions-b 372
```

The table is the short form. Mark every line of groups 1 to 3 in [references/result-checks.md](references/result-checks.md) before going on.

Use `python3` where `python` is not found. Add `--split 0.6` when the control was meant to get 60 percent, and `--alpha 0.025` for two variants against one control.

When the split check fails, stop. No lift, no interval and no "but it looks good" goes in the report. The likely causes are in the reference file.

## Step 3. Read the primary metric
- Give both rates, the relative lift, the interval in points and the p value.
- Turn the interval into relative terms by dividing each end by the control rate. That is the range to plan with.
- Compare the low end with the smallest improvement worth shipping from the plan.
- Lifts above about 30 percent on a small change are more often a tracking fault than a triumph. Check the counting in both versions again.

| Interval | Meaning | Say |
|---|---|---|
| Wholly above the smallest useful lift | Clear and worthwhile | "Better, by at least X" |
| Above zero, low end under the useful lift | Better, size uncertain | "Better, possibly by very little" |
| Crosses zero, both ends small | No difference that matters | "Makes no practical difference" |
| Crosses zero, an end is large | Not enough information | "We do not know yet" |
| Wholly below zero | Worse | "Worse, by at least X" |

## Step 4. Read the guardrails
Take each one with its written limit. For money run

```
python scripts/money_test.py --n-a 10480 --orders-a a.txt --n-b 10391 --orders-b b.txt
```

Each file holds one value per line, the total for one buyer. Add up several orders by one person first. Without order data, two averages alone cannot be tested. Say `skipped: revenue test (needs each order value or the standard deviation)` and do not claim that revenue rose, fell or held.

- Orders up and revenue per visitor flat usually means smaller baskets, more discount use, or noise. Compare average order value and discount share.
- One huge order can decide a revenue test. Read it with and without.
- Leads up and quality down is a loss. Wait until sales has qualified both groups equally.
- Refunds and cancellations arrive late. Set a date to check them.

## Step 5. Look at segments last, for ideas only
- Read only splits named in the plan, normally device and new or returning.
- A gap between segments matters only when the *difference between the two lifts* is larger than chance. One segment being significant and the other not is no proof that they differ. The sum and an example are in the statistics file.
- With 20 segments, about one will look significant at 0.05 with no real effect.
- Write each as a hypothesis for the next test. Never ship to one device because of it, unless the other is clearly harmed by a fault you can reproduce.

## Step 6. Decide
| What you see | Decision |
|---|---|
| Split or counting check fails | **Void.** Fix the cause, run again |
| Before the planned sample | **Unfinished**, whatever the number says. Stop only for harm |
| B ahead, interval clear of zero, guardrails inside limits | **Ship B.** Watch for four weeks |
| B ahead, guardrail unknown or untested | **Ship with a condition**, or hold until it is known, depending on what a loss there would cost |
| B ahead, guardrail beyond its limit | **Do not ship.** Find what was damaged |
| Narrow interval around zero | **No difference.** Choose on cost and simplicity |
| Wide interval across zero | **Undecided.** Bolder test, or drop the idea |
| B behind, interval clear of zero | **Keep A.** Record why the idea failed |

Confidence in the decision is **high** when every check in step 2 passed on raw counts, **medium** when one is unknown, **low** when two or more are unknown or no plan existed. State it beside the decision.

## Step 7. Say what it is worth, honestly
- Give a range from the low end to the middle of the interval, for the page and period tested.
- Do not add up past winners or multiply to a year. Picking winners favours lucky results, so shipped effects tend to come in below what was measured.
- To know the lasting effect of an important change, keep 5 to 10 percent of visitors on the old version for a few more weeks.

## When there was no split
```
python scripts/before_after.py weeks.csv
```

One row per week with `period,visitors,conversions`. The script widens the range by the normal weekly swing. A change beyond that range fits the timing. It does not prove the cause, so list everything else that changed. Season, campaigns, price, stock and tracking.

## Step 8. Write it up and log it
Use the template in the reference file. Before handing over, check that
- every line of the result checks is marked, and each fault is mended or stated
- the validity table comes before the result
- every figure can be traced to pasted script output
- the primary metric is the one in the plan
- segments are labelled as ideas
- the decision, its confidence and one next step are stated
- a reader who stops after the first line knows what to do.

## Output
Written parts are short bullets. Checks and results are tables.
1. **Decision** in one sentence, with confidence.
2. **Validity table.** `Check | Found | Pass, fail or unknown`
3. **Result table.** `Version | Visitors | Conversions | Rate | Lift | Interval | p value`, with script output.
4. **Guardrail table.** `Metric | A | B | Limit | Reading`
5. **What to tell others.** Two sentences with the low end figure.
6. **What we learned about the visitor.**
7. **Next step**, with owner and date.
8. **Log entry.** `Date | Hypothesis | Result with interval | Decision | Learned | Link`

## Illustration
**A streaming sign up page, Netflix used only as a familiar setting.** All numbers illustrative.
- **Numbers.** 10,480 visitors and 314 sign ups on A, 10,391 and 372 on B.
- **Reading.** 3.00 percent against 3.58 percent, a lift of 19.5 percent, p 0.018, split check passed. The interval is +0.10 to +1.07 points, about +3 to +36 percent in relative terms.
- **Headline somebody wants.** "Sign ups up by a fifth."
- **Honest line.** "The new page gets more sign ups. Plan for a gain of a few percent, and check after the first billing date whether these people stay."

## Hand-offs
| Next | Skill | Give it |
|---|---|---|
| A follow up idea | `ab-test-design` | The segment idea or bolder version |
| A surprising loss | `conversion-research` | The question "why did B put people off" |
| Log and queue | `experiment-roadmap` | The log entry |
| A win from pressure or missing information | `dark-pattern-check` | The variant wording |

## Limits
Say whether a written plan existed, where the counts came from, whether they are people or visits, that the rate test is two sided and read once, and which guardrails could not be tested.
