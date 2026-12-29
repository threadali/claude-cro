---
name: experiment-roadmap
description: Turn a pile of ideas and audit findings into a ranked testing plan, with each idea weighed on evidence, reach, impact and ease, sorted into fix now, test or research more, sized against the real traffic and laid out as a quarter of experiments with a results log. Use when asked what to test first, to prioritise A/B test ideas or CRO ideas, to build a CRO roadmap, an experimentation roadmap, a testing backlog or an optimisation plan, to score ideas with ICE or PIE, how many tests the traffic allows, or how to set up a CRO process or program.
metadata:
  version: 1.1.0
---

# Experiment roadmap

Ideas are cheap and traffic is not. A site can only run so many honest tests in a quarter, so the order matters more than the list. This skill weighs each idea on what is known, checks it against the traffic available and returns a plan the team can follow week by week.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/running-the-program.md](references/running-the-program.md) holds the weighing examples, meeting rhythm, log, how much testing a page can carry, a worked quarter, and what to do when the plan meets real life.
- [references/plan-checks.md](references/plan-checks.md) holds every check on the ideas, piles, ratings, traffic, calendar and monthly review, each with its fault and fix, and a block for each kind of program. Open it from step 2 on.
- `scripts/score_backlog.py` puts the ideas in a rough order, sizes each test on its page's traffic and lays out the weeks.

## Ground rules
- **Done without asking.** Collecting ideas, weighing, sizing, drafting the plan.
- **Asked first.** Dropping an idea from the list, changing the goal, moving a test someone has promised to others.
- **Never done.**
  - Making a broken thing wait for a test.
  - Raising a rating to please the person who had the idea.
  - Filling the plan with more tests than the traffic can carry.
  - Adding up expected lifts into a promised total.
  - Deleting old ideas or lost tests. Mark them "parked" or "lost" with the reason.
- The roadmap is a proposal. The person may change the order, and the reason is written down.

## Where facts come from
1. Results in the log.
2. Findings from `cro-audit` and `conversion-research`, with counts.
3. Analytics for visitors and rates per page, over at least four recent weeks.
4. Sales, support and customers, quoted.
5. Rivals and opinions, which are ideas and not evidence.

When two people rate the same idea differently, do not average. Ask each for the evidence, and take the rating the evidence supports. When traffic numbers disagree, size on the smaller.

## Step 1. Restate the job and pick the case
Restate in four lines. The goal and its metric for the period, the ideas and their sources, visitors and conversions a month for each page, and who builds and how much they can ship.

| Case | Shape of the plan |
|---|---|
| Plenty of traffic on several pages | One line of tests per page |
| One busy page | One line of tests there. The rest are fixes |
| Too little traffic anywhere | No tests. Fixes, research and before and after checks |
| New program with no log | Two weeks of fixes and tracking first, then one simple test |
| Lots of flat results | Half the time goes to research, and tests get bolder |
| Few people to build | Rank by ease among the strongest ideas |
| Seasonal shop | No new tests or launches in peak weeks. Learn before, ship after |

**Ask only when the answer changes the work.** Default in brackets.
- What single number should move? (The one nearest money.)
- Are there dates to keep clear, such as sales or launches? (Assume the usual national sale periods.)
- How many changes can be built a month? (One test and two fixes.)

## Step 2. Write each idea in one shape
`Problem | Who has it | Evidence with count and source | Change | Page | Metric`

| Idea as given | Do |
|---|---|
| A cure with no problem ("add a carousel") | Ask what it should solve. No answer means research pile |
| Two ideas in one | Split, unless one reason covers both |
| The same problem twice | Merge, keep both proofs |
| "Rivals have it" | Note as a prompt, evidence is opinion only |
| Tried before | Read the log. Bring back only if something changed |
| Would ship whatever the result | Fix pile, no test |

**Places a quick pass misses.** Support tickets, failed searches, the losing tests in the old tool, promises made in sales calls, and notes from people who left the team.

## Step 3. Sort into three piles
| Condition | Pile |
|---|---|
| Broken, false, unlawful, or cannot be used on some devices | **Fix now** |
| Clear mistake, cheap, no sensible person would argue | **Fix now** |
| Has evidence, and the effect is uncertain, risky or disputed | **Test** |
| Has evidence, but too little traffic | **Ship and compare** |
| Problem or cause unknown | **Research more**, with the cheapest way to learn |
| Settled by law, brand or budget | **Decide**, with the owner |

Fixes start today and have an owner and date. They never wait behind a test, though a fix on a page being tested is made in both versions or held to the end when harmless.

## Step 4. Weigh the test pile
Write the reason for each idea on the four lines, then give the verdict below. The numbers are only shorthand for the script, which takes 1 to 5. The reasons decide.

| Shorthand | Evidence | Reach | Impact | Ease |
|---|---|---|---|---|
| 5 | This site's numbers *and* visitors' own words | Most visitors on a main path | Changes the offer or removes a blocker at the last step | Words only, an afternoon |
| 4 | One strong source with a count | More than half on that page | Settles a top doubt near the action | One or two days |
| 3 | Several mentions, no count | About a third | Makes the action easier | About a week |
| 2 | Seen on many other sites | A small group | A detail near the action | Two to three weeks |
| 1 | Opinion or a rival has it | Few | A detail far from it | A month or more |

The script adds the four for a first sort, and its sum is a hint. Set the order from the reasons.
- **Plan it.** The evidence is solid, many visitors meet the problem, and the change could settle something that stops them.
- **Next in line.** One of those is thin. Make it bolder or better proven.
- **Park it.** Little to gain even if it wins, or far more work than that gain is worth.
- **Research first.** The only evidence is an opinion or a rival, however good the rest looks. This stops a loud, easy idea from jumping the queue.

## Step 5. Check each test against its traffic
```
python scripts/score_backlog.py ideas.csv --weeks 13 --builds-month 4
```
Columns are listed at the top of the script. Use the visitors who would really see the change. For the lift, use the smallest one worth shipping, not the one hoped for.

| Run time | Do |
|---|---|
| 2 to 4 weeks | Good for an idea worth planning |
| 5 to 8 weeks | Plan only the strongest ideas. It blocks the page for a long time |
| Over 8 weeks | No test. Bolder version, busier page, or ship and compare |

The script places tests by rank and page only. It does not know that two pages share the same shoppers, that an idea belongs in "next in line", or that weeks should stay free. Correct for these by hand, as in the worked quarter in the program file.

Roughly, tests a page can carry in a quarter is 13 divided by run time plus one week between. Say the number plainly, and cut the list to it. If a page can carry none, say that as well.

## Step 6. Lay out the quarter
- One test at a time for the same people and the same metric. Tests on separate paths may overlap.
- A week between tests on a page, to read, decide and clean up.
- Building starts while the earlier test runs.
- Hold back about a fifth of the weeks for delays and one follow up.
- At least one bold test in the quarter. Small tweaks rarely move a rate far enough to detect.
- Mark sales, holidays and launches first, then place the tests round them.
- Put research beside the tests, so the next quarter has evidence.

## Step 7. Judge the plan itself
| Part | Sound when |
|---|---|
| Evidence | Every planned test rests on more than opinion or what other sites do, with its source |
| Fits the traffic | Every run time is worked out and no page is double booked |
| Fixes first | Each fix has owner and date, none waits on a test |
| Fits the team | Builds a month within what they can ship |
| Balance | At least one bold test and one research task |
| Log and rhythm | Log in use, review dates set |

Say for each part whether it is sound, rests on assumed numbers, or fails. Start when all are sound. Close named gaps first when some rest on assumptions. When the evidence or the traffic fails, spend the first month on tracking, fixes and research.

## Step 8. Check before handing over
- Groups 1 to 6 of the plan checks are marked, and each fault is mended or listed under still open.
- Every idea given appears in one pile, with a reason.
- Each verdict has its reason, and nobody's title is one.
- The number of tests matches the traffic sums.
- Parked ideas say what would bring them back.
- No total lift is promised.
- The first two weeks can start without another meeting.

## Output
Written parts are short bullets. Piles, verdicts, weeks and log are tables.
1. **Answer first.** What to do first and how many tests the traffic carries, in three sentences.
2. **Fix now.** `# | Fix | Page | Owner | Effort | Date`
3. **Test order.** `Rank | Idea | Page | Evidence | Reach | Impact | Ease | Run time | Verdict and why`, in words.
4. **Quarter.** `Week | Test running | Being built | Fixes shipped | Research | Dates to avoid`
5. **Ship and compare**, with the weeks to compare.
6. **Research list.** `Question | Cheapest way | Sample | Owner`
7. **Parked**, with the reason.
8. **Plan verdict** and gaps.
9. **Empty log.** `Date | Page | Hypothesis | Metric | Sample | Result with interval | Decision | Learned | Link`
10. **Still open.**

## Illustration
**Netflix, publicly known for testing the pictures that stand for its titles.** Traffic figures illustrative.
- **Why small picture tests suit it.** With millions of visits a day, even a tiny difference can be measured in days.
- **The same idea at a shop with 3,000 visits a month and a 6 percent rate.** Seeing a 20 percent lift takes about 6,700 visitors in each version, so 13,000 in all, or more than four months.
- **What the small shop should take from it.** The habit of asking for evidence, not the size of the changes. It fixes, talks to buyers and ships bolder steps.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| The top test is agreed | `ab-test-design` | Its row and evidence |
| A test ends | `ab-test-analysis` | The plan and counts |
| Evidence is thin | `conversion-research` | The research list |
| A page needs a first look | `cro-audit` | Page and goal |

## Limits
Say which traffic numbers were supplied or assumed, that the verdicts are judgements with reasons, that run times rest on the baselines given, and that the team's capacity was as stated.
