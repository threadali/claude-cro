---
name: pricing-page-optimization
description: Fix a pricing page so visitors can choose a plan and act, with plan names that say who each is for, a recommended plan, a short comparison of what differs, an honest monthly and annual display, the questions to answer under the plans and the right button for each plan. Use when asked for pricing page optimization, pricing page CRO, a pricing page review or teardown, how to present plans or tiers, which plan to highlight, an annual versus monthly toggle, a pricing page FAQ, why people visit pricing and leave, or whether to show prices at all. It covers how prices are shown, not what the price should be.
metadata:
  version: 1.1.0
---

# Pricing page optimization

People who open a pricing page are close to deciding. They leave when they cannot tell the plans apart, cannot find their own case, or fear a cost they cannot see. This skill fixes how the plans are presented. Setting the price itself is a different job and is out of scope.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/card-and-faq-guide.md](references/card-and-faq-guide.md) holds the checks for each part of a plan card, wording for the money, the question list, and quirks. Open it at step 4.
- [references/page-checks.md](references/page-checks.md) holds every other check with its fault and fix, a block for each case, the order of fixes and one finding written up. Open it at step 4.
- `scripts/plan_diff.py` shows which features really differ and works out the billed totals and savings.

## Ground rules
- **Done without asking.** Reading the page, switching currency and billing period, opening the first screen behind each button, running the script.
- **Asked first.** Starting a trial, sending a sales form, any edit to prices, plans, terms or billing.
- **Never done.**
  - Recommending a price level. Say it is a pricing question and stop.
  - Marking a plan "most popular" when it is not.
  - A crossed out price that was never charged, or a deadline that does not end.
  - A decoy plan that nobody should buy.
  - Hiding renewal, overage, set up fees or notice periods.
  - Answering a billing question from guesswork. Mark it "business to confirm".
  - Promising a lift.

## Where facts come from
1. The billing system or checkout, for what is really charged.
2. The terms, for renewal, cancelling and refunds.
3. The product's plan limits.
4. The pricing page itself.
5. Sales and support, for the questions people ask.

Compare plan names, prices, limits and trial length on the pricing page, home page, checkout, terms, help pages and app store. List every difference with both places and ask which is right. Until answered, the new page carries a blank.

## Step 1. Restate the job and pick the case
Restate in four lines. Plans, prices and billing periods, who buys each and which one the business wants most people on, numbers (visits, clicks and sales per plan, yearly share), and what cannot change.

| Case | What the page must do | Special checks |
|---|---|---|
| SaaS, self serve | Let people choose alone | Limits, billed total, trial end |
| SaaS with a sales plan | Route big buyers without hiding the rest | What "Contact us" leads to, a from figure |
| Usage based | Let people estimate a bill | Calculator or three worked bills, spending cap |
| Services and agencies | Give the order of size | From price, example projects, what changes it |
| Membership or subscription box | Make the commitment plain | First and later price, skip, cancel |
| One product, one price | Justify it | No plan row. What is included, guarantee |
| Free plan plus paid | Show when free stops being enough | The real limit and what happens at it |
| Several products | Choose product first, then plan | Bundles explained by sum |

**Ask only when the answer changes the work.** Default in brackets.
- Which plan do most customers buy, and do they stay? (Mark no plan as popular until known.)
- Can plan names change? (Yes as options, since names touch billing and help pages.)
- Can prices be shown? (Yes, or a from figure.)

## Step 2. Try to choose
Take three real kinds of customer. For each, start at the top on a phone and note
- seconds until you know which plan is theirs
- the first fact you had to hunt for
- what they would be charged today and in a year
- the doubt that would stop them.

More than about 30 seconds to a choice, or a choice you cannot defend, is a finding. Then press each plan's button and check that plan, price and period are carried to the next screen.

**Places a quick pass misses.** Footnotes and stars, what the switch is set to on arrival, the comparison table on a phone, tooltips, tax shown only at checkout, the seat minimum, what is left out of the trial, prices in a second currency, the logged in upgrade page, and old prices in blog posts or ads.

## Step 3. Find what really differs
```
python scripts/plan_diff.py plans.csv
```
Put a feature per row and a plan per column, with rows named `price monthly` and `price yearly` for the money. Then sort the rows that differ.

| Kind of difference | Where it goes |
|---|---|
| Decides the choice for most people (users, volume, one key ability) | On the cards. Usually three to five in all |
| Matters to some | In the full comparison, grouped |
| Same everywhere | One line, "All plans include" |
| Nobody asks about it | Cut from the page, keep in help |
| Two plans with nothing between them | Tell the business. The page cannot fix it |

To find the deciding ones, ask why customers moved up a plan. With no data, use what sales is asked, and say so.

## Step 4. Check and judge
Check the cards with [references/card-and-faq-guide.md](references/card-and-faq-guide.md) and everything else with [references/page-checks.md](references/page-checks.md), including the block for the case. Each group there names the part its faults count in.

| Part | Strong when |
|---|---|
| Choosing | Three customer types each find their plan in seconds, with names and one line each |
| Money | Amount billed, when, currency, tax, renewal and fees are on the card or right below |
| Differences | The deciding differences in view, the rest folded |
| Recommended plan and order | One, true, with its reason |
| Buttons and next screen | Name the real step and carry the choice |
| Questions answered | The real doubts, with facts confirmed |
| Proof | Suits each plan's buyer, near the cards |
| Phone and access | Cards stack well, switch and table usable by touch and keyboard |

Write strong, weak or failing for each part, with the reason. Present but hard to find is weak. Choosing and money weigh most. Then say whether the page is ready for test ideas, needs fixes shipped, or needs the plan row rebuilt. A yearly charge shown only as a monthly figure, a fee found only in the terms, or a price that differs at checkout means it is not ready, whatever else is good.

## Step 5. Make the judgement calls
| Question | Choose | When |
|---|---|---|
| How many plans in view | 3, sometimes 4 | More go behind "see all plans" or a two question chooser |
| Which period first | The one most customers pick | Always show the billed total for both |
| Saving shown as | Money ("save 58 a year") | Percent as well when the sum is small |
| Order | Cheapest first | Default. Dearest first can be tested, not assumed |
| Highlight | The plan most customers of this kind buy and keep | True today, and the reason is given |
| Highlight unknown | None, or "Best for teams of 2 to 10" | That describes fit, not popularity |
| Price or no price | Show it | A from figure and what sets it, when scope decides |
| Free plan | Quieter, but plainly there | It is a real offer |
| Full comparison | Folded below | Always reachable, never the only place for a limit |

## Step 6. Write the new page
1. A heading that helps choose. "Pick a plan by team size", not "Simple pricing".
2. The switch, with the saving in money.
3. The cards as text. Name, who it is for, price with billed total, three to five lines, limits, button, line on trial or cancelling.
4. "All plans include".
5. One proof that suits a buyer at this point.
6. The questions, hardest first.
7. The full comparison.
8. One last way to get help choosing.

Offer two or three sets of plan names. Names say who it is for (Solo, Team, Agency) and avoid metals. Note that renaming touches invoices, help pages and existing customers.

## Step 7. Check before handing over
- Each customer type reaches the right plan on the new page.
- Price, period, tax, renewal and trial end are stated once each and agree with checkout and terms.
- Every "popular", saving and deadline is true today.
- The sums were worked out by hand for one small and one large customer, and match checkout as far as it was opened.
- Every fault from the checks has a fix or stands under still open, and unchecked lines are named.
- Unknown facts are blanks in one list, with who confirms them.
- The price level was not touched, and any question about it was set aside in one line.

After release, buy or start each plan in test mode, compare the first invoice with the card, check the phone view, and update other pages that carry old names or prices.

## Output
Written parts are short bullets. Checks, comparison and actions are tables.
1. **Verdict** in three sentences.
2. **Choosing test.** `Customer | Plan found | Seconds | Doubt left`
3. **Plan row check.** `Part | Now, with quote | Pass or fault | Fix`, then a verdict for each part
4. **Deciding differences.** `Difference | Plan 1 | Plan 2 | Plan 3`
5. **Money table.** `Plan | Shown | Billed | When | Renews | Fees`
6. **New cards as text**, with name options.
7. **Questions and answers**, unknowns marked "business to confirm".
8. **Action list**, in the fix order of the checks file. `Priority | Change | Who | Effort | Metric`
9. **Test ideas**, as many as the evidence supports.
10. **Still open**, and anything set aside as a pricing question.

## Illustration
**Spotify, whose plan names Individual, Duo, Family and Student are widely known.**
- **What it shows.** The names answer "which one is mine" before any feature is read. A couple goes to Duo without a comparison table.
- **What a card still has to say.** Who counts as family, whether people must share an address, what happens after a trial, and the monthly charge in the visitor's currency. Names choose the plan, facts remove the doubt.
- **Carrying it over.** An invoicing tool with Bronze, Silver and Gold could offer "Solo", "Team" and "Agency". If two plans suit the same person, names cannot help and the plans themselves need a look.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| Sales, trials, renewals on the page | `dark-pattern-check` | The new card wording |
| Buttons lead to sign up | `signup-flow-optimization` | Plan carried or not, trial facts |
| Proof is thin | `trust-signals` | Buyer type for each plan |
| Several sound layouts | `ab-test-design` | Paid orders and revenue per visitor |
| Visitors leave and nobody knows why | `conversion-research` | Page and question to ask |

## Limits
Say whether you saw the live page, which countries and currencies, that billing was read and not tested, which facts the business must confirm, and that the price level was not reviewed.
