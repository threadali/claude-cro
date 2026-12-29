---
name: dark-pattern-check
description: Check a page, checkout, pricing display, popup, free trial or cancel flow for tricks that pressure or mislead people, such as fake countdown timers, false low stock, hidden fees, pre ticked extras, shaming decline buttons, filtered reviews and hard cancellation, and give the honest version of each that still converts. Use when asked whether something is a dark pattern or manipulative design, whether urgency or scarcity is allowed, how to add urgency honestly, to review a checkout, cookie banner, free trial or cancel flow for fairness, about fake reviews or crossed out prices, or before shipping any test that adds pressure. Not legal advice.
metadata:
  version: 1.1.0
---

# Dark pattern check

Some changes raise conversions by tricking people. They can bring refunds, complaints, lost trust and, in many countries, fines. This skill finds those patterns and writes an honest version of each that still gives a willing buyer a reason to act.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

This is not legal advice. It names the kind of rule that applies and where to look. Laws differ by country and change often, so regulated patterns go to a lawyer before launch.

**Files in this skill**
- [references/patterns.md](references/patterns.md) holds each pattern with how to spot it, how to prove it, and the honest version. Open it at step 4.
- [references/walk-checks.md](references/walk-checks.md) holds the tick list in the order a customer meets the flow, each line with its fault, level and fix, and a table for hard cases. Use it at steps 2 and 4.
- [references/rules-by-region.md](references/rules-by-region.md) holds the legal pointers with dates, and where each regulator publishes its own guidance. Open it at step 6.
- `scripts/pressure_finder.py` points at suspect wording and code, and compares two saved copies of a page.

## Ground rules
- **Done without asking.** Walking the public flow, reloading, using a private window, starting to cancel in a test account that was provided, saving copies.
- **Asked first.** Creating or cancelling a real subscription, contacting support as a customer, any change to a live page.
- **Never done.**
  - Writing a fake review, count, timer, saving or stock line, even as a sample.
  - Calling a claim false without checking its source. The finding then says "not verified".
  - Saying that something is lawful or unlawful. Say "for legal review" and which kind of rule.
  - Refusing to help with honest urgency. A sale that ends and stock that is low are facts worth stating.
- When someone wants a pattern that crosses the line, name the risk once in plain words, offer the honest version, and leave the decision to them.

## Where facts come from
1. The live flow, seen twice or more, with time, device and country.
2. The system behind the claim. Stock record, sale dates, price history, billing rules.
3. The published terms.
4. Complaints, refund reasons and chat logs.
5. What the team says the page does.

When the page and the system disagree, the page is wrong until shown otherwise. Quote both. When the team cannot say where a number comes from, that is a finding.

## Step 1. Restate the job and pick the case
Restate in three lines. The flow and the countries of the visitors, what is sold and how it is billed, and which claims depend on live data.

| Case | Look hardest at |
|---|---|
| Online shop | Was prices, stock lines, timers, late fees, ticked extras |
| Subscription or trial | Later charge, reminder, cancel path, offers while leaving |
| Travel and tickets | Fees after the first price, "one left", hold timers, paid seat choice |
| App or game | Rewards on timers, unclear money value of points, accidental purchase, children |
| Lead form or quote site | Who receives the details, consent wording, results that are paid for |
| Cookie or consent notice | Equal choices, nothing ticked, easy to change later |
| Popup | Wording of the no, close control, repeats |
| Marketplace or comparison | Paid ranking, invented demand, reviews |

Children, health, debt and gambling raise the bar. Treat a doubtful pattern there as serious.

**Ask only when the answer changes the work.** Default in brackets.
- Which countries do buyers come from? (The site's main market, plus the European Union and the United Kingdom if it sells there.)
- Where does each stock line, timer and was price come from? (Not verified.)

## Step 2. Walk the flow in both directions
1. **Yes.** Go in as a new customer up to payment. Write down each price, fee, default, tick and claim.
2. **No.** Refuse everything that can be refused. Write down how many presses, what the wording is, and what comes back.
3. **Leave.** Find how to cancel, delete the account, stop emails and get a refund. Count screens, presses and waits, and whether a person must be called.

| Measure | Yes | No or leave | Fault when |
|---|---|---|---|
| Presses | | | Leaving takes clearly more than joining |
| Channel | | | Join online, leave by phone or letter |
| Prominence | | | One is a filled button, the other pale text |
| Wording | | | One is plain, the other shames or confuses |
| Time | | | Joining is instant, leaving waits for office hours |

**Places a quick pass misses.** The order summary folded on a phone, text under the button, the terms link, the confirmation email, the account page after the trial begins, the second and third screens of a cancel flow, prices after a country change, the app version, and messages shown only to returning visitors.

## Step 3. Apply the truth test
For each claim of time, stock, demand or saving ask "is it true for every visitor who sees it, at this moment?" Then check.

| Claim | How to check | False when |
|---|---|---|
| Timer | Reload, private window, another device, next day | It starts again, differs by person, or the offer goes on after zero |
| Stock | Compare products and days, compare with the stock record | It is always the same, or not tied to stock |
| Viewers or recent sales | Watch for five minutes, look at the code, ask for the data | Random, rounded up or old |
| Was price | Price history or web archive, invoices | Never charged, or not for a real period |
| "Most popular" | Sales by plan | Another sells more |
| "Free" | Follow it to the bill | A charge follows that was not stated beside it |

```
python scripts/pressure_finder.py first.html --compare second.html
```
Save the page twice, the second time from a new private window some minutes later. The script points. Judge by reading and by the system behind the claim. A clean result does not clear the page.

## Step 4. Check the patterns
Go through [references/patterns.md](references/patterns.md), which groups them as false pressure, hidden cost, stacked defaults, blocked exits, unequal choice, false proof and disguise. Then tick every line of [references/walk-checks.md](references/walk-checks.md) that belongs to the steps walked, so that nothing between two screens is missed. Record each as **found**, **not found**, **not verified** or **does not apply**.

## Step 5. Rate each finding
| Level | Condition | Do |
|---|---|---|
| **Stop** | A false statement about price, charge, stock, time or reviews, a charge without clear agreement, or no fair way to leave | Take down now, legal review |
| **Fix** | True but hidden, unequal, or set in advance | Change in the next release, legal review if a rule covers it |
| **Soften** | Fair in law as far as known, but annoying or shaming | Rewrite |
| **Fine** | True, clear, same for everyone | Keep, and say so |

Move a finding up one level when it affects children or people under stress, or touches a repeated charge.

**Fairness verdict.** Judge five parts, truth of claims, cost shown from the start, leaving as easy as joining, equal choices and clean defaults, and clear renewal and trial terms. A part is clean when nothing is found, open when only "soften" or "not verified" items remain, and failing when a "stop" or "fix" item sits in it. **Fit to launch** means no "stop" item, no "fix" item, and no claim about price, charge, stock, time or reviews still "not verified". Anything else is **not fit to launch**, and the report says which item holds it back.

## Step 6. Mark what needs a lawyer
Use [references/rules-by-region.md](references/rules-by-region.md). For each item give the country, the kind of rule, the name to look up, and the date of the pointer. Say that it may have changed. Point to the regulator's own guidance and do not quote the law from memory. If you have web access, check the official source and note the date. If not, write `skipped: legal update check (no access)`.

## Step 7. Write the honest version
- Keep the true reason to act and drop the false one.
- Write the real words, with blanks for facts to confirm.
- Give the fact the shopper needs next to the decision, not in the terms.
- When nothing true remains, use a different reason. Help, guarantee, a clear delivery date.

| True fact available | Honest line |
|---|---|
| Sale has a fixed end | "Sale ends Sunday 14 June, midnight UK time" |
| Stock is low and live | "2 left in size M" |
| Price will rise | "49 until 30 June, then 59" |
| Dispatch cut off | "Order by 2 pm for dispatch today" |
| Places are limited | "12 of 30 places left" |
| None | "Free returns for 30 days. Take your time" |

Expect some results to fall when a trick is removed. Say so, and show the other side. Refunds, cancellations, complaints, disputed payments and repeat orders.

## Step 8. Check before handing over
- Every claim about time, stock, demand and saving has a source or says "not verified".
- Yes, no and leave were each walked, or the gap is listed.
- Every line of the walk checks is marked, and lines that were not walked are listed.
- Each finding has the exact words, place, time and a honest version.
- True urgency is marked "fine" and kept.
- Each regulated item is on the lawyer list, with the country.
- The report says that it is not legal advice.

After the changes, walk all three directions again on a phone and a desktop, in a new window, and compare two copies with the script.

## Output
Written parts are short bullets. Findings, directions and the lawyer list are tables.
1. **Verdict** in three sentences. How many findings, the worst, and fit to launch or not.
2. **Findings table.** `# | Step | Pattern | Seen, quoted | How checked | Level | Why it matters | Honest version | Legal review`
3. **Yes, no and leave table** from step 2.
4. **New wording** for each finding.
5. **For the lawyer.** `Item | Country | Kind of rule | Question to ask`
6. **What is fine**, so it is kept.
7. **Order of work.** Stop, fix, soften, with who and effort.
8. **What to measure.** Conversion beside refunds, cancellations, complaints and disputes.
9. **Still open**, and the note that this is not legal advice.

## Illustration
**Amazon Prime sign up and cancelling, a matter of public record.**
- **What was alleged.** The United States Federal Trade Commission said people were enrolled without clear consent and that cancelling was made hard. In September 2025 it announced a settlement of 2.5 billion dollars.
- **What this skill would compare.** Presses and wording to join against presses and wording to leave, and how plain the choice to buy *without* joining was.
- **The honest shape.** Two equal buttons, "Try Prime, free until [date], then [price]" and "Continue without Prime". Cancel in the account in the same number of steps.
- **The lesson for a small firm.** The test is the same at any size. Leaving should be as easy as joining.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| Fees or ticks in checkout | `checkout-optimization` | Findings by step |
| Plan display, trials, renewals | `pricing-page-optimization` | Honest wording |
| Popup wording or repeats | `popup-optimization` | The decline text and limits |
| Reviews or badges | `trust-signals` | Items not proven |
| A test would remove a trick | `ab-test-design` | Refunds and complaints as guardrails |

## Limits
Say which steps and directions you walked, that live data behind stock and timers was not inspected unless shown, which countries you assumed, the date of the legal pointers, and that this is not legal advice.
