---
name: ab-test-design
description: Design an A/B test that can give a trustworthy answer, with a written hypothesis, one primary metric, guardrail metrics, the sample size and run time worked out before launch, a brief for the variant and a launch checklist. Use when asked to plan, set up or run an A/B test, a split test or an experiment, write a test hypothesis, work out sample size or how long to run a test, decide whether there is enough traffic to test, choose between A/B and multivariate testing, or test a landing page, headline, button, price display or checkout change. Use it before any test is launched, even when the plan looks simple, because it runs the sample size calculator script.
metadata:
  version: 1.1.0
---

# A/B test design

A test is only worth running if it can tell a real change from noise. That is decided before launch, by the hypothesis, the metric and the sample size. This skill writes the plan and says plainly when the traffic is too low to test at all.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/setup-and-quality.md](references/setup-and-quality.md) holds the launch checks, the tracking checks, the variant brief template and the tool quirks.
- [references/example-plan.md](references/example-plan.md) shows a full plan and a no go answer. Open it before writing the output.
- [references/plan-checks.md](references/plan-checks.md) holds every check on the plan with its fault and fix, with a block for each kind of test. Run it at step 6 and judge the plan from it in step 8.
- [references/statistics.md](references/statistics.md) holds each formula with what it assumes, and what to do with uneven splits, partial reach, groups and "no worse than" questions. Open it at step 5.
- `scripts/sample_size.py` gives visitors and run time for a chosen lift.
- `scripts/detectable_lift.py` turns it round. It shows the lift a page can detect in each number of weeks, and sizes money metrics.
- `scripts/peeking.py` shows how often a test with no real difference gives a false winner when it is read several times.

## Ground rules
- **Done without asking.** Running the calculators, writing the plan, checking a preview link.
- **Asked first.** Anything that puts a version in front of visitors, any price or terms change, any test that touches payment, login or consent.
- **Never done.**
  - Rounding a sample size down to make a test look possible.
  - Changing the metric, split, end date or variant after launch and calling it the same test.
  - Designing a variant that wins by pressure or by hiding a cost.
  - Inventing a baseline. No rate means no size, and the plan says which number is needed.
- The plan is a proposal. The person confirms it and launches it.

## Where the numbers come from
1. The testing tool's own count of people entering the page or step in recent whole weeks.
2. The order or lead system for conversions.
3. Analytics, when the first two are missing. Use users, not sessions, and the same page and audience the test will use.
4. A figure the person remembers, marked "from memory".

If two sources give different baselines, size the test on the lower rate, note both, and ask which system will decide the test. Use at least four recent weeks without a sale or outage.

## Step 1. Restate the job and pick the case
Restate in five lines. The change and its evidence, the page and daily visitors who will enter, the current rate, the smallest improvement worth shipping, and the tool and builder.

| Case | What changes in the plan |
|---|---|
| Lead form | Count qualified leads, not sends. Allow for the days sales needs to qualify |
| Store page | Primary is orders per visitor. Revenue per visitor is a guardrail with its own size |
| Sign up or trial | Primary may be accounts, but the decision waits for first use, and for payment when price or card is involved |
| Checkout or payment | Error rate and failed payments are guardrails. Test every method first |
| Pages that rank in search | Same URL or a canonical to the original, temporary redirects, test code removed at the end |
| Email or ad creative | Split by person once. One send is one test, and opens are not a trustworthy metric |
| Returning customers | Watch for a novelty effect and run longer |
| Two sided product, shared stock or referrals | One group's behaviour can affect the other. Split by region or period and get specialist help |

**Ask only when the answer changes the work.** Default in brackets.
- What is the smallest lift worth the build? (20 percent for a page change, unless the business case says less.)
- Is anything else launching in the period? (Assume no, and list it as a risk.)

## Step 2. Decide whether to test at all
Work down the list and stop at the first match.

| Condition | Decision |
|---|---|
| Something is broken, false or unlawful | Fix it. No test |
| You would ship it whatever the result | Ship it. No test |
| Nobody can say what problem it solves | Back to `conversion-research` |
| Run time above about eight weeks | No go as designed. Use step 5 |
| Fewer than about 100 expected conversions per version | No go. The rate is too unsteady to read |
| Two teams would test the same people on the same metric | Queue one |
| Evidence exists, run time is 2 to 8 weeks, tracking is sound | Go |

## Step 3. Write the hypothesis
"Because we saw **(evidence with a count)**, we believe **(change)** for **(audience)** will **(effect)**. We will know when **(primary metric)** moves by at least **(amount)** over **(weeks)**."

| Check | Fault | Fix |
|---|---|---|
| Evidence is specific | "Best practice" | A count, a recording tally or a quoted doubt |
| It names a reason people behave differently | "Green stands out" | The doubt or task the change removes |
| It could be wrong | "Will improve the experience" | A metric and an amount |
| One idea | Colour, headline and form at once | One idea, even when it touches several elements |

**Several ideas at once.** Combine them in one bold variant when they serve one idea and you want to know whether the package works. Test them apart only when traffic allows and you need to know which part did it. Testing every combination multiplies the traffic needed. Three elements with two options each make eight versions.

## Step 4. Choose the metrics
- **One primary metric.** The closest to money that the change can move and that arrives within the test. Clicks on the changed button are nearly always the wrong choice.
- **Two to four guardrails**, each with the drop that would stop a release, written before launch.

| Change to | Primary | Guardrails |
|---|---|---|
| Lead form | Qualified leads per visitor | Reply rate, leads per source, errors |
| Offer or price display | Orders per visitor | Revenue per visitor, refunds, support contacts |
| Checkout | Orders per checkout started | Failed payments, average order, page errors |
| Sign up | Accounts reaching first use | Trials that pay, support contacts |
| Popup | Orders per visitor against a held back group | Bounce, unsubscribes |
| Any page | As above | Load time and script errors, by device |

Write down how each is counted. Who enters (everyone who *could* see the change, from the moment they could), one conversion per person or many, and how many days after entry still count.

## Step 5. Work out the size and run time
```
python scripts/sample_size.py --baseline 0.03 --mde 0.20 --daily-visitors 1500
python scripts/detectable_lift.py --baseline 0.04 --daily-visitors 600
python scripts/detectable_lift.py --mean 2.41 --sd 18.5 --daily-visitors 1500 --mde 0.10
```

Use `python3` where `python` is not found. `--baseline` is a fraction. `--mde` is the smallest *relative* lift worth detecting. `--daily-visitors` counts everyone entering per day. `--variants 3` means two versions against one control and raises the size to allow for the extra comparison. For money metrics, `--sd` must include the visitors who spent nothing.

Visitors needed in each version at 95 percent confidence and 80 percent power.

| Current rate | Lift of 10% | Lift of 20% | Lift of 30% | Lift of 50% |
|---|---|---|---|---|
| 1% | 163,095 | 42,693 | 19,827 | 7,750 |
| 2% | 80,682 | 21,109 | 9,798 | 3,826 |
| 3% | 53,211 | 13,914 | 6,455 | 2,518 |
| 5% | 31,234 | 8,158 | 3,780 | 1,471 |
| 10% | 14,751 | 3,841 | 1,774 | 686 |

A lift of 20 percent on 3 percent means 3.6 percent.

- Count only visitors who reach the changed part. If the change sits low on the page and a third see it, trigger entry there and size on that third.
- Round up to whole weeks, at least two, so each weekday counts evenly. Add the time a typical buyer takes to decide.
- Look up the case in the statistics file when the split is uneven, only some visitors reach the change, accounts are assigned instead of people, or the aim is "no worse than today". The table above does not cover those.
- Above eight weeks, people clear cookies and seasons shift, so the two groups blur.

**When the run time is too long,** pick one and say which.

| Situation | Choose |
|---|---|
| The idea could be made bolder | A stronger version aimed at a lift of 30 to 50 percent |
| The same doubt appears on a busier page | Test there |
| The primary metric is rare but a strong earlier step exists | Use the earlier step (checkout started) and say the reading is weaker |
| A clear fix with low risk | Ship it and compare four weeks before with four after, using `ab-test-analysis` |
| A costly or risky change | A user test with five people on each version, then a staged release |

## Step 6. Brief the variant and check the setup
Go through [references/plan-checks.md](references/plan-checks.md) for the plan. Then fill the variant brief and run every launch check in [references/setup-and-quality.md](references/setup-and-quality.md). The ones that ruin most often if skipped.
- The same person sees the same version on return.
- The conversion fires once in each version, on the main phones and browsers.
- The original does not flash before the variant appears.
- Both versions carry the same tracking and load at a similar speed.
- Nobody on the team is counted.

## Step 7. Write the decision rule now
| Result at the planned end | Decision |
|---|---|
| Split check fails | Void. Find the cause and run again |
| Primary up, interval clear of zero, guardrails inside their limits | Ship |
| Primary up, a guardrail beyond its limit | Do not ship. Find what the variant damaged |
| Interval crosses zero and is narrow | Ship only if it is cheaper or simpler to keep |
| Interval crosses zero and is wide | Undecided. Bolder version or drop |
| Primary down, interval clear of zero | Keep the original and record why |

**Stop early only for harm.** A broken variant, a jump in errors or failed payments, a legal problem. A good looking number is never a reason. Checking daily and stopping at the first significant reading turns noise into winners. With 14 daily readings, about 22 in 100 tests with no real difference would announce one (`scripts/peeking.py --looks 14`). If the testing tool uses sequential statistics made for continuous reading, follow that tool's rule from the start, write it in the plan, and do not mix it with this calculator.

## Step 8. Judge the plan
| Part | Sound when |
|---|---|
| Evidence and hypothesis | Counted evidence, a reason, a number that could fail |
| Primary metric | Near money, arrives in time, counted per person |
| Size and run time | Calculator output on a sourced baseline, 2 to 8 whole weeks |
| Guardrails | Two or more, each with a stop limit |
| Setup and tracking | Every launch check passed or owned by someone |
| Decision rule | Written, dated and shared |

Say for each part whether it is sound, rests on an assumption, or is missing. Ready to launch means every part is sound, or the assumptions left are named and could not change the go. Otherwise close the named gaps first. No calculator output, no decision rule or an unsplit audience means no go, whatever else is good.

## Step 9. Check before handing over
- The decision is go or no go, with a reason a manager can repeat.
- Calculator output is pasted, and the baseline has a source and dates.
- Every fault from the plan checks is fixed, owned by someone, or listed under open questions.
- The metric is written so that two people would count the same number.
- The end date falls after whole weeks and leaves everyone the same time to convert.
- The rule covers a win, a loss, a flat result and a broken guardrail.
- Nothing has been launched. The person confirms first.

## Output
Written parts are short bullets. Metrics, size and checks are tables.
1. **Go or no go**, with the reason in two sentences.
2. **Hypothesis.**
3. **Metric table.** `Metric | Role | How it is counted | Limit`
4. **Size and dates.** Baseline and its source, lift, visitors per version, start and end date, calculator output.
5. **Variant brief.**
6. **Launch checks.** `Check | Pass, fault or not checked | Owner`
7. **Decision rule.**
8. **Plan verdict** with the gaps to close.
9. **Risks and open questions**, each with a recommended answer.

## Illustration
**An airline seat page, Ryanair used only as a well known example of paid seat choice.** All numbers illustrative.
- **Idea offered.** "Make the skip link smaller so more people pay for a seat."
- **Why it is refused.** It wins by hiding the no. Refunds and complaints would rise out of sight of the metric.
- **Better hypothesis.** Because 9 of 24 recordings opened the seat map and closed it at once, we believe stating the total for the whole group before the map will raise seat orders per booking.
- **Size.** At a baseline of 5 percent and 1,000 bookings a day, a 20 percent lift needs 8,158 per version, 17 days, planned as three full weeks.
- **Guardrails.** Bookings completed, and support contacts about seats.

## Hand-offs
| Next | Skill | Give it |
|---|---|---|
| The test ended | `ab-test-analysis` | This plan and the final counts |
| Several ideas compete | `experiment-roadmap` | Each hypothesis with run time |
| No evidence yet | `conversion-research` | The question to answer |
| The variant adds urgency, fees or trials | `dark-pattern-check` | The variant brief |

## Limits
Say where the baseline and traffic came from, that the size assumes a two sided test on a rate, read once, with an equal split and people who do not affect each other, that money metrics are noisier and need the second script, and that setup in the live tool was not seen unless shown.
