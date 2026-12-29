---
name: checkout-optimization
description: Cut cart and checkout abandonment on an online store, with a step by step walk through of cart, account, details, delivery, payment and confirmation, the fix for each leak, and a recovery plan for shoppers who leave. Use when asked for checkout optimization, checkout CRO, cart abandonment, abandoned cart recovery, why shoppers leave at checkout, guest checkout, shipping cost surprises, payment methods, one page checkout, Shopify or WooCommerce checkout fixes, or how to raise ecommerce conversion rate at the last step.
metadata:
  version: 1.1.0
---

# Checkout optimization

Someone who starts a checkout has shown real intent. This skill walks each step from cart to confirmation as a shopper, separates people who were only looking from people the checkout lost, and returns the fixes in order of orders at stake.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/step-checks.md](references/step-checks.md) holds every check per step with its fault and fix. Open it at step 4.
- [references/cases-and-fixes.md](references/cases-and-fixes.md) holds extra checks for each kind of store, the method for each fix from smallest to largest, and one leak written up. Open it at steps 4 and 6.
- [references/platforms-payments-recovery.md](references/platforms-payments-recovery.md) holds what can be changed on Shopify and WooCommerce, payment habits by country, decline handling and the recovery messages. Open it at steps 1, 5 and 7.

## Ground rules
- **Done without asking.** Adding to cart, editing the cart, going forward to the payment screen with a made up but valid address, emptying the cart afterwards.
- **Asked first.** Any order, even in test mode. Any change to payment, tax, delivery or fraud settings. Sending recovery messages to real shoppers.
- **Never done.**
  - Entering a real card, or anyone's account password.
  - Adding a fee, extra or donation that is ticked in advance.
  - Fake stock, fake "in 12 other carts" or a timer that resets.
  - Forcing an account before purchase, unless the law or the product needs it.
  - Turning off fraud checks to lift completion.
  - Promising a recovery rate.

## Where facts come from
1. The checkout as walked, with device, country and date.
2. Orders and payments in the store and payment provider.
3. Step counts in analytics.
4. The published delivery, returns and tax terms.
5. What staff say about how it works.

Analytics often undercounts orders. When it differs from the store, rank by the store's orders and use analytics only for the shape of the loss. When the cart, checkout and policy page state different delivery costs, list all three with their addresses and ask which is right.

## Step 1. Restate the job and pick the case
Restate in five lines. The platform and plan and who can change the checkout, the steps, the countries, currencies and payment methods, the numbers by device, and the delivery and returns terms.

| Case | Look hardest at |
|---|---|
| Low price, quick buy | Wallet buttons, number of presses, delivery cost against item price |
| High price or furniture | Instalments, delivery booking, returns, a person to call |
| Subscription | First and later charge, renewal date, how to cancel, on the payment screen |
| Digital goods | Remove address fields, instant access, email accuracy |
| Selling abroad | Currency, duties and taxes, local payment, address format |
| Trade buyers | Tax number, purchase order, invoice payment, saved lists |
| Bookings and tickets | Hold time that is real, all fees in the first price, names as needed only |
| Marketplace or several sellers | Delivery per seller, one total |

**Ask only when the answer changes the work.** Default in brackets.
- Which plan and theme or checkout version is in use? (Assume the hosted standard, and mark fixes that depend on it.)
- Is there a test mode? (No. Stop before paying.)
- May delivery cost be shown on the product and cart pages? (Yes.)

## Step 2. Walk it
On a phone first, as a new customer, from a product page to the payment screen. Then on a desktop, and once as a returning customer if an account is offered. Record at each screen
- presses, fields and seconds
- the total shown, and whether it rose since the last screen
- anything that pulls away (menu, sale banner, code box, chat)
- each message when a field is left empty or wrong
- what survives going back, reloading and returning an hour later.

**Places a quick pass misses.** The cart drawer as well as the cart page, a mixed cart with one sold out item, a wrong discount code, an address in a second country, the order summary folded away on phones, the express buttons with a discount applied, the message after a declined card, and the delivery promise in the confirmation email.

## Step 3. Find the leak
Lay out the counts. The script `../conversion-research/scripts/funnel_loss.py` does this from a CSV with a column per device. If that skill is not installed, work the sums out by hand. Then read the losses with this table.

| Loss between | Usual causes | Not always a fault |
|---|---|---|
| Cart and checkout start | Delivery cost unknown, code box, saving for later, weak button | Many people use a cart as a list |
| Start and address | Forced account, long form | |
| Address and delivery | No delivery to that place, dates too late, cost | |
| Delivery and payment | New total, missing method | |
| Payment and order | Declines, bank check failing, errors, trust | Some card declines are correct |

- Give loss in orders and in percent for each step. Look at the last steps first when losses are similar, because those shoppers were nearest to paying.
- Split payment losses into **left without trying**, **tried and declined** and **tried and hit an error**. They have different cures.
- Compare phones with desktop, and each country, at the same step.
- Size it with plain sums. "If the payment step on phones matched desktop, that is N orders a month" shows the size of the gap. It is not a forecast.

Without counts write `skipped: step counts (not provided)` and rank by nearness to payment.

## Step 4. Check each step
Go through [references/step-checks.md](references/step-checks.md), then the block for the case in [references/cases-and-fixes.md](references/cases-and-fixes.md). Count a fault from the case block under the step where the shopper meets it. The checks that matter most, by step.

| Step | Must be true |
|---|---|
| Cart | Total with delivery and tax or a close estimate, delivery date, one clear button |
| Account | Guest is first and plain. Account offered after the order |
| Details | Only fields that deliver the order, address lookup, autofill works |
| Delivery | Each choice with cost and date, cheapest and fastest obvious |
| Payment | Local methods and wallets, clear declines, details kept, final total beside the button |
| Review and confirmation | Editable, button names the act, order number and next steps |
| Whole flow | No surprise costs, few distractions, cart kept, fast, usable by keyboard |

A step is **strong** when every check passes on both devices, **weak** when a willing shopper has to work around something, and **failing** when the "must be true" line fails. The nearer a step is to payment, the more its verdict weighs. Then say whether to tune and test, ship the fixes, or treat it as the store's first project. A cost first shown at the last step, a forced account, or a payment method that fails means the checkout is not ready, whatever else is good.

## Step 5. Decide the hard calls
| Question | Choose | When |
|---|---|---|
| One page or steps | Either | Keep what the platform offers unless evidence points at it. Field count and surprises matter more |
| Delivery cost | Free over a true threshold | Margin allows it. Show "add 6.00 for free delivery" |
| | Built into the price | Most orders are single items and rivals show free delivery |
| | Flat fee shown on the product page | Costs vary little |
| Discount code box | A small "Add a code" link | Default |
| | Applied by link | Campaigns with one public code |
| Express wallets | At the top of cart and checkout | Phone share is high and they show the full total |
| Instalments | Offer | Order value is high and lending rules in the country are met |
| New payment method | Add | It is a habit in a country that brings real traffic. See the reference |
| Extras in checkout | One, relevant, unticked | It does not add a step |
| Trust marks | Beside the card fields | They are real. One line is enough |

## Step 6. Rank the fixes
Call impact (orders at stake and nearness to payment) and effort high, medium or low, with the reason. Mark who can make it: **setting**, **theme or app**, **higher plan**, **developer**, **payment provider**, **business decision**. Order by quickest true gain.
1. Settings. Guest checkout, wallet buttons, delivery table, countries, code box.
2. Words. Delivery cost and date on product and cart, returns line, decline messages, button.
3. Theme or app. Address lookup, sticky total, threshold message.
4. Developer or higher plan. Changed steps, custom fields.
5. Business decisions. Free delivery level, a new payment contract, terms.

The method for each kind of fix, and what to show the owner for a decision, is in [references/cases-and-fixes.md](references/cases-and-fixes.md). Write each leak in the shape shown at the end of that file.

When a hosted checkout cannot be changed, say so and give the nearest fix *before* the checkout, usually showing the fact earlier.

## Step 7. Plan recovery for those who still leave
- Write only to shoppers who gave an address or number, where the consent rules of their country allow it.
- A common start is a message after about an hour, a day, and three days. Adjust to how long people take to decide.
- Message one helps, message two answers the main doubt, message three asks what stopped them.
- Discounts last, if ever. Regulars learn to wait for them.
- Stop at once when they buy, and leave out carts with items that sold out.
- Full drafts are in the reference file.

Judge recovery by orders against a held back group that gets no message, because many of these people would have come back anyway.

## Step 8. Check before handing over
- The first price a shopper sees is one they can pay, on every device and country walked.
- Every leak has a number or a "not provided", a cause with evidence, a fix and an owner.
- Platform limits are stated beside the fix they affect.
- Nothing recommended hides a cost or adds pressure.
- The total was written down at every screen, and any rise is a finding.
- The case block was run, and lines that could not be checked are named.
- The cart you filled is empty again.

After changes, run every payment method in test mode on a phone and a desktop, including a decline and a cancelled bank check. Watch failed payments daily for a week, and compare whole weeks.

## Output
Written parts are short bullets. Steps, fixes and measures are tables.
1. **Verdict** in three sentences with the biggest leak.
2. **Step table.** `Step | People | Lost | What the shopper meets | Fault | Fix`
3. **Verdict by step**, with the reason.
4. **Ranked fixes.** `# | Fix | Step | Evidence | Impact | Effort | Who can make it`
5. **New wording** for delivery, button, errors and declines.
6. **Recovery plan** with each message, its delay and stop rule.
7. **What to measure.** Step completion, failed payments by method, orders per cart, revenue per visitor, refunds.
8. **Still open**, with defaults.

## Illustration
**Amazon's Buy Now, which uses the shopper's default card and address.**
- **The idea to borrow.** Returning buyers should not type what the store already knows.
- **What a small store has instead.** Wallet buttons that carry address and card, offered on the cart. The effect is close and no saved card is needed.
- **What to be careful with.** A press that places the order before the total is seen. An unknown store needs the full cost and the returns line in view, or doubts and refunds follow.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| The loss is before the cart | `product-page-optimization` | Delivery and returns wording |
| Field trouble in the details step | `form-optimization` | Saved page of that step |
| Subscription terms or timers | `dark-pattern-check` | Exact wording and screens |
| Two sound options remain | `ab-test-design` | Orders per checkout started, daily starts |
| Shoppers leave and nobody knows why | `conversion-research` | Step table |

## Limits
Say how far you walked, on which devices and country, that payment was not completed unless a test mode was given, which platform limits you assumed, and that tax and consent rules were not legally checked.
