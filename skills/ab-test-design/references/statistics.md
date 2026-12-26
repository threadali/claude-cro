# The statistics behind the plan

What each formula assumes, when it stops holding, and what to do then. Every figure here came from the scripts in this skill. Run them again with your own numbers.

## Size for a rate (`sample_size.py`)
```
n per version = ( z_a * sqrt(2 * pbar * (1 - pbar)) + z_b * sqrt(p1*(1-p1) + p2*(1-p2)) )^2 / (p2 - p1)^2

p1    current rate
p2    p1 * (1 + lift)
pbar  (p1 + p2) / 2
z_a   1.960 for 95 percent confidence, two sided
z_b   0.842 for 80 percent power
```

**It assumes**
- each person is counted once and does not affect the others
- people are assigned at random, in equal numbers
- the result is read once, at the planned size
- there are enough conversions for the bell curve to fit. About 100 expected in each version, the floor in step 2, is well above that.

**Read the answer this way.** If the true lift is exactly the chosen one, about 8 tests in 10 will show it as significant. If the true lift is smaller, fewer will. If there is no difference, about 1 in 20 will still show one.

**What moves it,** from a 3 percent rate and a 20 percent lift, which needs 13,914 in each version

| Change | Visitors in each version |
|---|---|
| Aim for a 10 percent lift | 53,211, close to four times as many. Halving the lift roughly quadruples the size |
| Power of 90 percent (`--power 0.9`) | 18,626 |
| True baseline is 2.5 percent | 16,792 |
| Two variants against one control (`--variants 3`) | 16,850, and three groups to fill |
| Three variants against one control (`--variants 4`) | 18,559, and four groups to fill |

## Several variants
The script divides the 5 percent by the number of comparisons with the control (the Bonferroni correction). It is safe and a little strict. It covers each variant against the control. It does not cover comparing the variants with one another, or reading several primary metrics. Pass the same smaller limit to the analysis script, `--alpha 0.025` for two variants.

## Only some people see the change
Suppose a third of visitors reach the changed block, and the others behave the same in both versions. The lift among all visitors is then a third of the lift among those who saw it.

| Who is counted | Lift to detect | Visitors to the page, both versions together |
|---|---|---|
| Only people who reached the block | 20 percent | 83,484, of whom 27,828 reach it |
| Everyone | 6.67 percent | 235,770 |

Counting everyone costs close to three times the traffic here. This example takes the same 3 percent rate in both groups of people. Entry must be recorded in the same way in A and B, at the point where the block *would* show.

## Unequal splits
For a rate or an average whose spread is about the same in both versions, a split with share *w* in one version needs about `1 / (4 * w * (1 - w))` times the total of an equal split.

| Split | Total traffic against 50 and 50 |
|---|---|
| 60 and 40 | 1.04 times |
| 80 and 20 | 1.56 times |
| 90 and 10 | 2.78 times |

The size scripts assume an equal split. Multiply their total by the figure above. With a small share, also check that the small group will have enough conversions.

## Money per visitor (`detectable_lift.py` with `--mean` and `--sd`)
```
n per version = 2 * ( (z_a + z_b) * sd / (mean * lift) )^2
```
- It assumes the same spread in both versions and thousands of visitors, because most spend nothing and a few spend a lot.
- The spread must include the visitors who spent nothing, as zeros. Leaving them out makes the size far too small when most people do not buy.
- With a mean of 2.41, a spread of 18.5 and 1,500 visitors a day, a 10 percent lift needs 92,502 in each version, or 124 days. That is why money is usually a guardrail and orders the primary metric.
- One very large order can swamp the spread. Decide a cap before launch, such as "orders above [amount] count as [amount]", apply it to both versions, and report with and without it.

## Reading early (`peeking.py`)
Two identical versions, stopping at the first reading under 0.05. The share of tests that announce a false winner or loser

| Equally spaced readings | False results |
|---|---|
| 1, at the end | 5.0 percent |
| 2 | 8.4 percent |
| 4 | 12.5 percent |
| 14 | 22.1 percent |
| 28 | 27.2 percent |

From `python scripts/peeking.py --looks 14 --runs 100000`, with steady traffic and an equal split. Looking does no harm by itself. Stopping because of what was seen does. Tools with sequential or always valid methods allow it, at the price of a wider interval for the same traffic, and only when their rule is kept from the start.

## Showing that a change does no harm
Some changes only need to be "not worse", such as a legal notice or a cheaper provider. A flat result in an ordinary test does not show that, since a small test is nearly always flat.
1. Agree the largest loss that would be acceptable, before launch. This is the margin.
2. Size for it with a negative lift, `--mde -0.05` for a 5 percent relative loss. This is a close guide when the two versions are truly equal. A 24 percent rate needs 19,539 in each version.
3. At the end, look at the low end of the 95 percent interval. "No worse than the margin" holds only when the whole interval is above minus the margin.

## Groups that decide together
When whole accounts, shops or towns are assigned, people inside one behave alike and count for less.
```
size for groups = size for people * ( 1 + (m - 1) * r )

m   people in each group, about equal in size
r   how alike people in one group are, from 0 to 1, from your own past data
```
Without a figure for *r*, do not guess one. Treat each group as a single result and compare the group averages, which needs a fair number of groups on each side and an analyst. A handful of towns is a comparison and not a test.

## Common mistakes
- **Working out power after the test from the lift that was seen.** It only repeats the p value in other words. Read the interval.
- **Adding visitors until it is significant.** This is reading early under another name.
- **Taking the baseline from the same days as the test.** Use the weeks before it.
- **Treating 80 percent power as "80 percent sure".** It is the chance of catching a real lift of the planned size.
- **Planning on the lift another company reported.** Plan on the smallest lift worth having.
