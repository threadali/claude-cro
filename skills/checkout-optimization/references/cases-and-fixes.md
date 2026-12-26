# Checks by case, and how to make the fixes

Use the block for the case picked in step 1, then the methods for whatever failed.

## Checks by case

**Low price, quick buy**
- **Delivery against price.** Fault when delivery costs nearly as much as the item. Fix with a bundle, a pick up choice or a slower cheap option.
- **Presses from product to paid.** Count them for a wallet user. Fault when the wallet button is missing on the cart. Fix the setting.

**High price or furniture**
- **Delivery to where.** Door, room or upstairs. Fault when unstated. Fix with the choice and price for each.
- **Booking the day.** Fault when the shopper finds out only by a call after paying. Fix with the expected wait and how it is booked.
- **Card limits.** Fault when large orders fail and nothing offers another way. Fix with bank transfer or a split payment.
- **A person to ask.** Fault when no number shows in checkout. Fix with one line and its hours.

**Subscription**
- **The first and the usual box differ.** Fault when the shopper sees only the first price. Fix with both, dated.
- **Skip, pause and cancel.** Fault when joining is online and leaving is by phone. Fix the leaving route first.
- **Reminder before renewal.** Fault when none is sent for long terms. Fix with a message that names date and amount.
- **One time and repeat in one cart.** Fault when the total mixes them. Fix with two lines, today and later.

**Digital goods**
- **No address asked** beyond what tax rules need. Fault on a full delivery form. Fix the product type setting.
- **Email typed wrongly.** Fault when the file goes to nobody. Fix by showing it on the thank you page as well.
- **Right to cancel.** Fault when instant access ends it and nothing says so. Fix with the consent wording the business has had checked.

**Selling abroad**
- **The price is in the shopper's money and stays so.** Fault when the bank is charged in another currency. Fix, or say so before paying.
- **Address format.** Try the three largest markets. Fault when a real address is refused. Fix the rules.
- **Duties and returns from abroad.** Fault when the cost of sending back is unknown. Fix with one line by the total.

**Trade buyers**
- **Prices without tax** are shown, with tax as a line. Fault when only one is visible. Fix the display setting.
- **Purchase order number** has a field. Fault when buyers type it into the address. Fix with an optional field that prints on the invoice.
- **Someone else approves.** Fault when a cart cannot be sent to a manager. Fix with a shareable cart or a quote.

**Bookings and tickets**
- **The hold time is real and visible.** Fault when the timer is for show. Fix or remove.
- **When it runs out** the choice and details are kept. Fault when everything clears. Fix with a one press renewal if seats remain.
- **Fees per ticket and per order** are in the first price. Fault when added at the end. Fix the display.
- **Names and birth dates** are asked only when the carrier or venue needs them. Fault when asked for no reason. Fix by asking later.

**Marketplace or several sellers**
- **Who sends what and when** is grouped. Fault when five delivery lines are mixed. Fix with one block per seller.
- **One total and one contact.** Fault when nobody knows whom to ask about a refund. Fix with one line.

**Cash on delivery**
- **The amount and accepted money** are stated. Fault when a fee appears at the door. Fix in checkout.
- **The order is confirmed by phone or message.** Fault when fake orders are sent out. Fix with a confirmation step and leave known buyers out of it.
- **Refused parcels** are counted. Fault when only orders are reported. Fix by judging the method on parcels paid for.

## How to make the fixes, smallest first
Check the current admin before giving a click path. Names move.

**1. Settings, minutes to an hour**
- **Guest checkout.** Turn off required sign in. Then place the first steps of an order in a private window.
- **Delivery rates.** List every country sold to and check that each has at least one rate. Then try one address in each.
- **Delivery names.** Rename "Standard" to the carrier or speed with days. The name shows on the page, email and invoice.
- **Consent box.** Set to unticked. Check each language version.
- **Wallets.** Turn on, then open the cart on a device that has one set up and read the total in its sheet.

**2. Words, an hour or two**
- **Delivery line on the product page.** Cost, date, free level. Take it from the rates so they cannot disagree.
- **Returns line in the cart.** Days and who pays.
- **Error and decline messages.** Replace each with what went wrong and what to do. Trigger each one to see it.
- **Pay button.** Add the amount.

**3. Theme or app, hours to days**
- **Total kept in view on phones.** One line above the button that opens the full summary.
- **Code box folded.** A link opens it, and a code from a campaign link is applied by itself.
- **Address lookup.** Choose one that covers the countries sold to, and keep entry by hand.
- **Fewer scripts.** List every script on the payment step with its owner. Remove those nobody claims, one at a time, checking that orders still count.

**4. Developer or higher plan**
- Changed step order, custom fields, saved carts across devices, merged carts. Write each as "when the shopper does X, they see Y" with a test.

**5. Decisions by the business**
- Free delivery level. Give the owner three figures. The usual order value, the delivery cost, and the margin on an order at the proposed level.
- A new payment method. Give the share of visitors from that country, the fee and the payout time.
- A looser fraud rule. Give declined orders a week, how many of them were later proved good, and the loss from bad ones. The provider decides with the business.

## A leak written up
> **Delivery cost first appears on step three.**
> **Where.** Checkout, delivery step, 390 px, from a UK address.
> **Seen.** The cart says "Shipping calculated at checkout". Step three adds 6.95 to a 24.00 order.
> **Evidence.** Seen on the live site. Step counts not provided.
> **Fix.** Product page and cart show "Delivery 6.95, free over [level]. Arrives [dates]".
> **Who.** Store setting and one theme line.
> **Check.** The total in the cart equals the total beside the pay button.

Figures in this sample are made up.
