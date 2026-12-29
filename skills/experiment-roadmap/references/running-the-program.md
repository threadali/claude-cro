# Running the program

## Weighing examples
The numbers are the script's shorthand. The verdict comes from the reason.

| Idea | Ev | Re | Im | Ea | Verdict and why |
|---|---|---|---|---|---|
| Show delivery cost on the product page. 18 survey answers named it | 4 | 5 | 4 | 4 | Plan it. One source with a count, all shoppers see it, settles a top doubt |
| Comparison table on pricing. Sales hears the question weekly | 3 | 3 | 3 | 3 | Next in line. Several mentions with no count. The page is small |
| New homepage headline. The team's opinion | 1 | 4 | 3 | 5 | Research first. A five second test gives evidence in a day |
| Green button. The boss likes green | 1 | 5 | 1 | 5 | Research pile, and no problem is named |
| Form error on some phones, seen in recordings | | | | | Not weighed. Fix now |

## When people disagree
- **"My idea should be first."** Show the evidence column and offer the cheapest way to raise it. A question on the page, ten recordings, five calls.
- **"Our rival does it."** Nobody outside knows whether it works for them. It may be a losing test you happened to see.
- **"Just test everything."** Show the weeks each page has, and ask which test should give up its place.
- **"We need a win."** Offer a clear fix with a before and after check. Do not lower the bar for a test.

## Rhythm
| When | What | Minutes |
|---|---|---|
| Weekly | Tests running, for harm only. Builds and fixes due | 15 |
| When a test ends | Read, decide, log, clean up the code | 45 |
| Monthly | Weigh again with new evidence, park or promote ideas | 45 |
| Quarterly | What was learned about visitors, next plan, bold idea | 90 |

## The log
- One row per test, fix with a comparison, and stopped test.
- Written within two days of the end, by the person who planned it.
- "Learned" is about the visitor. "Shoppers want the date more than the speed", not "variant B won".
- Tag by page, doubt and kind of change, so the log can be searched before a new idea is added.
- Pictures of both versions, on phone and desktop. In a year nobody remembers.

## What a healthy program looks like
- Decisions follow the rule written before launch.
- Losses and flat tests are in the log. Most programs have many. If nearly everything wins, check the reading and the tracking.
- Some ideas die in research, which is far cheaper than a test.
- The number to watch is honest tests finished and decisions made, not wins.

## When the plan meets real life
| Event | Do |
|---|---|
| Test delayed by the build | Move the next one up only if it is ready. Do not cut the run time |
| Traffic falls | Work the run time out again before launch. After launch, keep the size and move the end date, recorded as a change caused by traffic and not by the result |
| A sale is moved into the run | Finish before it or restart after it. If neither, run through it whole and note it |
| A bug is found in the variant | Stop, fix, start again from zero |
| Urgent request from above | Put it through steps 2 to 4 the same day, and show what it would push out |
| Two flat tests on one page | Stop testing there. Research first |

## Quirks
- **Monthly visitors are not test visitors.** Many come back, so new people entering slow down after the first week or two. Use unique people over the full planned period.
- **Averages hide the peak.** A shop that earns a third of its year in six weeks should learn before them.
- **Shared templates.** A test on one product page may run on all of them, which gives more traffic and more risk.
- **Tool limits.** Some tools count each visitor against a paid monthly limit. Check it before planning the quarter.

## How much testing a page can carry
Weeks for one test with two versions, worked out with the formula in the script (95 percent confidence, 80 percent power, equal split, at least two weeks). It assumes that each monthly visitor is a new person, so real runs on sites with many regulars take longer.

| Current rate and lift to detect | 3,000 a month | 10,000 | 30,000 | 100,000 |
|---|---|---|---|---|
| 1%, lift of 20% | 124 | 38 | 13 | 4 |
| 1%, lift of 40% | 34 | 11 | 4 | 2 |
| 3%, lift of 20% | 41 | 13 | 5 | 2 |
| 3%, lift of 40% | 11 | 4 | 2 | 2 |
| 5%, lift of 20% | 24 | 8 | 3 | 2 |
| 10%, lift of 20% | 12 | 4 | 2 | 2 |

Anything over 8 is not a test. Read along the row to see why a busier page, a step nearer the money (with its higher rate) or a bolder change rescues an idea.

## A worked quarter
Six ideas from an invented shop, all figures illustrative, run with `python scripts/score_backlog.py ideas.csv --weeks 13 --builds-month 2`.

```
 #  Idea                                Page         Ev Re Im Ea  Sum  Weeks  Note
 1  Returns line by the total           checkout      5  5  4  5   19      4  weeks 1 to 4
 2  Delivery cost on product page       product       4  5  4  4   17      6  weeks 1 to 6
 3  Guest checkout first                checkout      4  4  5  2   15      6  weeks 6 to 11
 4  Size help beside the picker         product       4  3  4  3   14      4  weeks 8 to 11
 5  New homepage headline               home          1  4  3  5   13      8  research first, no evidence yet
 6  Comparison table                    pricing       3  3  3  3   12     20  too little traffic for a test (6,719 per version)
```

The script places what fits. A person still has to read it.
- **Ideas 1 and 2 overlap, and both are judged on orders.** The same shoppers pass both pages. The careful choice is to run them one after the other. That leaves room for about two tests and not four.
- **Idea 4 is "next in line" in step 4,** since only about a third of visitors meet it. It keeps its place only if no stronger idea is ready.
- **Nothing is left free.** Weeks 12 and 13 are the only slack, less than a fifth. Drop idea 4 and use the time for research.
- **Idea 5 needs an afternoon and not a test.** A five second test gives it evidence.
- **Idea 6 is shipped and compared,** if the question from sales is well founded.
- **What to tell the owner.** "Two trustworthy answers this quarter, starting with the returns line. The rest are fixes and research."

## Giving a no without losing people
- Thank them for the problem, and separate it from the cure.
- Show the row, the weakest line and what would raise it.
- Offer the cheapest next step with a date.
- Tell them when the list is next looked at, and keep to it.
