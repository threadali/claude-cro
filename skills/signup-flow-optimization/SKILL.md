---
name: signup-flow-optimization
description: Get more visitors through sign up, registration or a free trial start, with a step by step review of the flow, which fields and steps to cut or move until after the account exists, single sign on and password rules, email verification that does not block, the card up front decision and the numbers to track from first click to first use. Use when asked for signup flow optimization, signup CRO, registration or account creation drop off, free trial sign up conversion, whether to ask for a credit card up front, social login, email verification problems, or SaaS sign up funnel fixes.
metadata:
  version: 1.1.0
---

# Signup flow optimization

Sign up is the gap between "I want to try this" and using the product. This skill walks the flow, moves everything that can wait until after the account exists, and makes sure the people who get through go on to use the product.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/screens-and-methods.md](references/screens-and-methods.md) holds screen by screen settings, wording, the way to make each fix and the quirks. Open it at steps 4 and 6.
- [references/flow-checks.md](references/flow-checks.md) holds every check with its fault and fix, from the first button to the first messages, with a block for each kind of sign up. Run it after step 2 and judge the flow from it in step 7.

## Ground rules
- **Done without asking.** Reading the public pages, opening the form, testing errors without completing the send, writing the new flow.
- **Asked first.** Creating a test account, connecting an outside sign in, anything that needs a card, changes to sign in, security or billing.
- **Never done.**
  - Entering a real card or someone's password.
  - Weakening a password, email check or bot rule that the product's risk needs. Make it clearer instead.
  - Hiding that a trial turns into a paid plan, or making leaving harder than joining.
  - Counting accounts as success when first use falls.
  - Promising a sign up rate.

## Where facts come from
1. The flow as walked, with device and date.
2. Product data. Accounts, first use, payment, by the week people joined.
3. Analytics for the steps before the account.
4. Billing and security settings, and the terms.
5. What sales or support says new people ask.

Analytics counts devices and the product counts accounts. Join them at "account created" and trust the product from there on. When the pricing page, sign up page and terms differ on trial length or card, quote all three and ask.

## Step 1. Restate the job and pick the case
Restate in four lines. The product and kind of sign up, every screen and field from button to first screen, the numbers by device and source, and what is fixed (law, security, sign in provider, sales).

| Case | Success is | Weigh most |
|---|---|---|
| Free account | First useful action in the first visit | Speed to that action |
| Free trial, no card | Paid accounts per 100 visitors | First use, then the upgrade moment |
| Free trial with card | Paid and kept past the first bill | Clear charge date, reminder, easy cancel |
| Paid from the start | Paid orders | Treat payment with `checkout-optimization` |
| Request access or demo | Qualified requests | Use `form-optimization` |
| Team product | A second person joins | Invites after the first useful action |
| Regulated (money, health) | Verified accounts | Explain each demand, allow save and return |
| Community or shop account | Return visits | Ask for it after value, not before |

**Ask only when the answer changes the work.** Default in brackets.
- What is the first action that shows someone got value? (The first item created or first result seen.)
- Is a card required today, and why? (Treat it as open to testing.)
- Which fields feed another system? (Assume company and phone go to sales.)

## Step 2. Walk it
With permission, make an account with a fresh email on a phone and a desktop. Record screens, fields, emails, presses, seconds to first useful action, and each wait. Then try the awkward paths.
- An email that already has an account
- Sign in with Google on top of an existing email account
- A wrong password twice, then reset
- The email check opened on another device, and after it has expired
- Leaving halfway and coming back tomorrow
- An invited colleague's link
- A password manager filling the form

Without permission to create an account, write `skipped: after sign up (no account made)` and work from screens provided.

## Step 3. Count to payment
`Visitors > opened sign up > account > email confirmed > first use > active in week two > paid`

| Largest loss | Look at |
|---|---|
| Visitors to open | The page and offer. `landing-page-optimization` or `pricing-page-optimization` |
| Open to account | Fields, card, sign in options, errors |
| Account to email confirmed | A block that need not exist, slow or spam mail |
| Confirmed to first use | Empty first screen, set up work, wrong expectations |
| First use to paid | Product value, limits, price, reminders. Outside this skill, but report it |

Compare people who joined in the same week, and give them the full trial before judging. Show the loss in people and what one more percent at that step is worth in paying accounts at today's later rates.

## Step 4. Decide on every field and step
Ask "can the account exist without this?"

| Item | Usual decision |
|---|---|
| Email | Keep |
| Password | Keep with a show option, or replace with an email link or passkey |
| Confirm password | Cut |
| Name | After the account, or taken from the outside sign in |
| Company, role, team size | After the account, one screen, skippable, only if the product changes because of the answer |
| Phone | After the account and optional, or keep as a stated trade |
| Card | See step 5 |
| Terms | One line by the button with links. A tick box where the law or your lawyer needs it |
| Marketing consent | Separate and unticked |
| Bot check | Silent first |
| Email check | Do not block, unless the risk table below says so |
| Workspace name or address | Suggest one, editable later |

**A field that sales wants is a trade.** Show it as one. "Phone required. Lose some sign ups, sales can call all of them. Phone optional after sign up. More accounts, calls only to those who give it." Recommend one, let the business choose, and offer to measure it.

**When may an account work before the email is confirmed?**

| Risk | Rule |
|---|---|
| Private to the user, nothing sent out | Work at once. Remind in the app |
| Can invite, email or publish | Work at once. Confirm before the first send |
| Holds money, health or other people's data | Confirm first, and make it quick with a code on the same screen |
| Heavy abuse today | Confirm first, or a stronger silent check |

Now go through all of [references/flow-checks.md](references/flow-checks.md), on a phone and then a desktop. Checks with a star need a real account. Without one, mark them not checked and leave their part of step 7 "not judged" when they are more than half of it. That half is a starting value. With a saved copy of the sign up page, the script `../form-optimization/scripts/form_fields.py` lists missing labels, autofill and keyboard faults. If that skill is not installed, write `skipped: field script (form-optimization not installed)` and check by hand.

## Step 5. Card before the trial or not
Asking for a card usually gives fewer trials, and a larger share of them pay. Not asking does the reverse. Compare **paying accounts per 100 visitors after the first or second bill**, with refunds and support load beside it.

| Lean to no card | Lean to card |
|---|---|
| Unknown brand, value shows late, team must agree | Each trial costs real money or people time |
| Sales or product can follow up during the trial | Abuse of free trials is high |
| The product limits itself without payment | Value is clear within minutes |

With a card, the screen states today's charge (0), the first charge and its date, how to cancel, and that a reminder is sent. Then the reminder really is sent. `dark-pattern-check` covers the rules.

## Step 6. Design the first five minutes
- The first screen has one task that leads to a result, with a sample already filled if the product looks empty.
- At most three questions first, each changing what comes next.
- Imports, invites and settings come after the first result.
- The promise on the page that brought them is what the first screen delivers.
- The first email helps finish that task, and stops when it is done.

## Step 7. Judge the flow
| Part | Strong when |
|---|---|
| Entry | The page before states what the trial includes, length and card |
| Fields and steps | Only what the account needs, the rest moved |
| Sign in and password | Two or three suitable options, clear rules, managers work |
| Email check | Follows the risk table, arrives fast, works across devices |
| Errors and awkward paths | All paths in step 2 end somewhere useful |
| Card and terms | Charge, date and cancel are beside the button, or no card |
| First use | A useful result in the first visit without help |

Write strong, weak or failing for each part, with the reason. A part that works only with effort is weak. Then say whether to test refinements, ship fixes, or rebuild the flow. An unclear paid conversion or a dead end for existing accounts means it is not ready, whatever else is good.

## Step 8. Check before handing over
- Each field and step has a decision, reason and new place.
- The new flow is written screen by screen with labels, errors and button text.
- Success is defined at first use and payment.
- Security and legal needs are listed and kept.
- Each trade is shown for the business to choose.
- Every fault from the flow checks has a fix or stands under still open, and starred lines that were not run are listed.

After release, run each sign in option through to first use on both devices, check that old accounts still open, and compare whole groups by joining week.

## Output
Written parts are short bullets. Flow, checks and actions are tables.
1. **Verdict** in three sentences with the largest loss.
2. **Flow table.** `Step | Asked for | People | Lost | Decision | Reason`
3. **Trades to decide.** Phone, card, anything contested, with a recommendation.
4. **New flow**, screen by screen. Heading, fields, help, button, errors, next.
5. **Checks table.** `Check | Found | Pass or fault | Fix`
6. **Part verdicts**, now and proposed.
7. **Action list**, in the order of the fix methods. `Priority | Change | Who | Effort | Metric`
8. **Measures.** Start, account, first use, paid, by joining week, and for how long.
9. **Still open.**

## Illustration
**Duolingo, which moved its sign up screen back a few steps and reported about 20 percent more daily users** (its growth lead in First Round Review).
- **What it shows.** Value first, account second. The account then has a purpose, which is keeping progress.
- **When it carries over.** Products where a result needs no private data, such as editors, calculators, search and learning.
- **When it does not.** Banking or health, where identity comes first. There the lesson becomes "show the steps and time needed before asking".

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| People do not click sign up | `pricing-page-optimization` or `landing-page-optimization` | Entry findings |
| Trial, renewal and cancel wording | `dark-pattern-check` | The card screen text |
| The card question stays open | `ab-test-design` | Paid per visitor, daily visitors, trial length |
| Why people stop after joining | `conversion-research` | The step and a list of awkward paths |

## Limits
Say whether an account was made, which options and devices you tried, that you did not see the product past the first screen unless shown, and which security or legal needs you assumed.
