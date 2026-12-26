# What the scripts assume

Each part gives the sum, when it holds, and a worked example that was run with the script. All counts are illustrative.

## The rate test (`ab_significance.py`)
```
z        = (rate_b - rate_a) / sqrt( p * (1 - p) * (1/n_a + 1/n_b) )          p is the two versions pooled
interval = (rate_b - rate_a) +- 1.96 * sqrt( rate_a*(1-rate_a)/n_a + rate_b*(1-rate_b)/n_b )
```
**It holds when** people are counted once, do not affect one another, were assigned at random, and the result is read once at the planned end. It also needs enough conversions. A common textbook rule is at least ten people who converted, and ten who did not, in each version. Some books accept five.

**Too few conversions.** 2 of 200 against 9 of 200 gives p 0.032 in the script. An exact test (Fisher) on the same counts gives 0.062. With counts this small, trust the exact test and call it undecided. The script does not include one.

**Counting visits instead of people.** Take 314 of 10,480 against 372 of 10,391. The p value is 0.018. Enter the same people twice, 628 of 20,960 against 744 of 20,782, and it becomes 0.0008. Nothing was learned in between. This is why visits make a result look surer than it is.

**The p value and the interval can disagree at the edge,** since one pools the rates and the other does not. When they do, call it borderline and read the interval.

## The relative range
Dividing both ends of the interval by the control rate is a short cut that treats the control rate as exact. In the example above it gives about +3 to +36 percent. Working on the ratio itself, which allows for doubt in both rates, gives about +3 to +39 percent. The short cut is good enough for a decision. Say "about", and do not use it when the control has few conversions.

## The split check
It asks how often a fair assignment would drift this far from the plan. It uses visitors only.

| Visitors in A and B, planned half and half | Check p | Read |
|---|---|---|
| 1,000 and 1,050 | 0.27 | Normal drift |
| 10,000 and 10,400 | 0.005 | Look into it, and carry on if nothing is found |
| 10,000 and 10,500 | 0.0005 | Void |

The same share, 48.8 percent, is harmless in a small test and a failure in a large one. Judge by the check and never by the share. The limit is strict, 0.001, because the check is run on every test and a false alarm throws away good work.

## Flat results
Both of these are "not significant". Only one is an answer.

| Counts | Interval in points | Read |
|---|---|---|
| 4,800 of 160,000 and 4,816 of 160,000 | -0.11 to +0.13 | No difference that matters |
| 45 of 1,500 and 49 of 1,500 | -0.98 to +1.51 | Unknown. It could be a third worse or half as good again |

Do not work out "the power we had" from the lift that was seen. It only repeats the p value. The interval already says what is ruled out.

## Two segments
Compare the two differences, not the two p values.
```
z = (diff_1 - diff_2) / sqrt( se_1^2 + se_2^2 )       se = (high end - low end) / 3.92, from each 95 percent interval
```
| Segment | A | B | Difference in points | p |
|---|---|---|---|---|
| Phone | 150 of 6,000 | 190 of 5,950 | +0.69 (+0.10 to +1.29) | 0.023 |
| Desktop | 164 of 4,480 | 182 of 4,441 | +0.44 (-0.36 to +1.24) | 0.28 |

One is significant and the other is not, and it is tempting to say that it works on phones only. The gap between them is 0.25 points, z is about 0.5, far under 1.96. There is no sign that the two differ. This holds when nobody is in both segments and each has enough conversions. It compares differences in points. Two segments with very different base rates can differ in points and share the same relative lift, so say which was compared.

## When the split changed during the run
| Period | A | B | Lift |
|---|---|---|---|
| Week 1, 90 and 10 | 270 of 9,000, 3.0% | 32 of 1,000, 3.2% | +7% |
| Week 2, 50 and 50 | 250 of 5,000, 5.0% | 260 of 5,000, 5.2% | +4% |
| Added together | 520 of 14,000, 3.7% | 292 of 6,000, 4.9% | +31%, p 0.0002 |

Week 2 was simply a better week, and B got more of its visitors then. The total is false. Read each period on its own, or have an analyst combine them by period.

## Why winners shrink
At 13,914 people in each version and a control of 3 percent, B needs a lift of about 14 percent to come out significant at all (417 against 475). If the true lift is 8 percent, every run that "wins" must overstate it. The smaller the test, the stronger this is. It is the reason to plan on the low end, and never to add up past wins.

## Revenue per visitor (`money_test.py`)
- It compares two averages without assuming the same spread (Welch), and uses the bell curve. That needs thousands of visitors in each version, more when a few orders are very large.
- The spread must include those who spent nothing. The script does this by itself when given the order files.
- It takes one total for each person. If someone ordered twice, add the orders up first, because each line in the file is treated as another person.
- **Example.** 2.41 against 2.38 per visitor on 10,480 and 10,391 visitors, with spreads of 15.2 and 14.1. The difference is -1.2 percent, and the range runs from -17.7 to +15.3 percent. That does not show that revenue held. It shows that this test could not tell.

## Before and after (`before_after.py`)
- It widens the range by how much the weeks swing inside each period. It assumes that weeks do not follow a trend, and that nothing else changed.
- The swing is measured from few weeks, so the range is rough and rather too narrow with two or three weeks a side. Use four or more on each side.
- **Example.** 212 of 6,040 before and 249 of 6,035 after, four weeks each, is +18 percent. The range runs from -0.07 to +1.30 points, so it stays within normal swings.
- A rising or falling trend before the change makes the reading worthless. Look at the weeks in order first. The same weeks last year, or a similar page that was not changed, are the best company for it.

## Tools that report a chance to win
Bayesian reports give the chance that B is better, given the data and the tool's starting assumptions. It is not one minus a p value. Ask three things. What does the tool assume before the data? Does its rule allow stopping at any time? What loss does it expect if the choice is wrong? Then follow its rule from start to end. Do not pick whichever method looks better after the result.
