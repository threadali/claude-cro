# Reading results

## Plain words for the numbers
- **Interval.** The range of true differences that fit the data. Plan near the low end.
- **p value.** How often a gap this large or larger would appear if the versions were really the same. It is not the chance that B is better, and one minus p is not either.
- **Significant.** The p value is under the limit set beforehand. It says the gap is unlikely to be noise, not that it is large or worth the work.
- **Power.** The chance the test had of seeing a real lift of the planned size. At 80 percent, one real effect in five of that size is missed.
- **Sample ratio check.** Whether visitors were split as planned. It looks at visitors, never at conversions.
- **Relative and points.** From 3.0 to 3.6 percent is 0.6 points and 20 percent. Always say which.

## Finding the cause of a failed split
Compare the split by day, browser, device, country and source. The place where it breaks usually names the cause.

| Pattern | Likely cause |
|---|---|
| Off from day one, everywhere | Assignment set up wrongly, or a different planned split |
| Off from a certain date | A release, changed split or outage |
| Off in one browser | A script error in one version |
| Fewer in the redirected version | People leaving or losing tracking during the redirect |
| Fewer in the slower version | People leaving before they are counted |
| Off on one source | Links that point straight at one version |
| Off in odd hours or places | Bots filtered in one version and not in the other |

Removing the odd group and reading the rest is not a repair. Fix the cause and run again.

## Questions people ask
- **"Can we say 19.5 percent more revenue?"** No. That is the middle of the range for orders on one page in one period. Revenue is its own test.
- **"It is at 94 percent, can we round up?"** No, but the interval is still useful. If it leans to a gain and the change is cheap and harmless, shipping on judgement is fine as long as it is recorded as a judgement and not as a win.
- **"Can we run it another week to get there?"** Not with this method. Extending because the number is close raises the chance of a false winner. Plan a new test with a proper size.
- **"Phones went up 31 percent. Ship to phones?"** It is an idea. Test phones on their own.
- **"The tool says 97 percent chance to win. Why wait?"** Many tools move daily, and early figures swing. Wait for the size and whole weeks in the plan.
- **"It won. Why did sales not rise?"** The page may be a small share of sales, the shipped version may differ from the tested one, the season may have moved, or the win was luck. Check in that order of ease.

## Effects that mislead
- **Novelty.** Regular visitors press what is new. Compare the lift in week one with later weeks, and new with returning visitors. A lift that fades week by week should not be planned on.
- **Slow starters.** Regulars can be slower at first with a changed layout. The lift grows over weeks.
- **Long decisions.** People who entered late have had less time to convert. Give everyone the same number of days.
- **Mixed totals.** If the split changed during the run, one version can win every week and lose overall. Compare inside each week.
- **Heavy buyers.** A few trade accounts can swing revenue. Count them separately by a rule set beforehand.

## Write up template
```
Test            name, page, dates, link to each version
Decision        ship, keep, undecided or void, with confidence
Why we ran it   evidence and hypothesis
Was it sound    sample, weeks, split, changes, counting
Result          rates, lift, interval, p value
Guardrails      each with its limit
What it means   two sentences about the visitor
What it is worth  the range, for this page and period
Next step       owner and date
Not known       what could not be tested
```
