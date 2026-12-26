# Platforms, payments and recovery

Settings move. The Shopify and WooCommerce paths were checked against their help pages on 26 December 2026. Check the current admin before giving a click path, and say when you could not.

## Shopify
- **Guest checkout.** Settings, Checkout, customer contact method. Make sure sign in is not required. When it is, buttons such as Apple Pay also vanish from the cart.
- **Limits.** Standard settings such as contact and address fields are open from the Basic plan up. Apps that change the information, delivery and payment steps need the Plus plan. The old `checkout.liquid` file no longer works for those steps, so advice built on it is out of date.
- **Delivery.** Settings, Shipping and delivery. A shopper can pick a country only when it is in an active market and in a shipping zone with a rate. Check both for each country you sell to.
- **Express buttons** can appear on the product page, cart and checkout. On the product page "Buy it now" skips the cart, so notes and offers shown only there are missed. A discount code can still be typed at checkout.
- **Unfinished checkouts** are listed under Orders, Abandoned checkouts. The reminder emails are under Apps, Messaging, Automations. Turn off duplicates if an email app also sends them.
- **Markets** controls currency, duties and local prices. Walk it as each country, not only the home one.

## WooCommerce
- **Guest checkout.** Settings, Accounts and Privacy, allow orders without an account.
- **Delivery in the cart.** Settings, Shipping, show the calculator on the cart page, and check whether costs are hidden until an address is entered.
- **Two checkouts exist.** The block version and the older shortcode version. Plugins that add or remove fields often support only one. Find out which is live first.
- **Order received page** and emails can be edited in the theme.
- **Caching must skip** cart, checkout and account pages. Someone else's cart or an empty cart after adding is the usual sign that it does not.
- **Failed and pending orders** in the order list show payment trouble that analytics misses.

## Other or custom
Ask who owns the payment page, whether steps can be reordered, where step events come from, and how a test order is made.

## Payment habits worth checking
Starting points for the main markets, from general trade knowledge and not from one source. Confirm with the payment provider's own country guide.

| Country | Shoppers commonly expect, besides cards |
|---|---|
| United Kingdom | PayPal, Apple Pay, Google Pay, pay later |
| Germany | PayPal, invoice or pay later (Klarna), direct debit |
| Netherlands | iDEAL, moving to Wero by the end of 2027 as planned |
| Belgium | Bancontact |
| Poland | BLIK, bank transfer services |
| Sweden, Denmark | Swish in Sweden, MobilePay in Denmark, Klarna |
| Switzerland | TWINT, invoice |
| United States | PayPal, Apple Pay, Google Pay, Shop Pay on Shopify, pay later |
| Brazil | Pix, card instalments |
| India | UPI |
| Pakistan | Cash on delivery, bank transfer, mobile wallets |

A method nobody in the store's traffic uses adds clutter. Add the one with the largest share of visitors first.

## Declines and errors
Ask the provider for declines by reason, by country and by method. Then sort.

| Reason group | Cure |
|---|---|
| Not enough money, card limit | Offer another method on the same screen |
| Wrong number, date or code | Mark the field, keep the rest |
| Bank check failed or left | Check the phone display, let them try again |
| Blocked by the store's fraud rules | Review the rule with the provider. Never switch it off wholesale |
| Provider or network error | Safe retry with no double charge, and an alert to the store |

**Wording**
- "Your bank did not approve this payment. Nothing has been charged. Try another card, or pay with PayPal. Your order is saved."
- "The code on the back does not match. Check the three digits and try again."

Say "nothing has been charged" only when the provider confirms it. Banks can show a temporary hold.

## Recovery messages
Use true details only. Blanks are for the business.

**1. About an hour later. Help.**
Subject: Your [product] is still in your cart
> You left [product, size] in your cart. Total [price] including delivery to [country], arriving [dates].
> Button: Return to my cart
> Trouble paying? Reply to this email and a person will help.

**2. About a day later. Answer the main doubt.**
Subject: Not sure about [size, fit, delivery]?
> [One real answer, such as the size guide or the returns terms]. [One real review on that point.]
> Button: Return to my cart

**3. About three days later. Ask.**
Subject: What stopped you?
> One question. What stopped you from ordering? Reply with a line, we read each one.
> Link: Your cart

- The link opens the filled cart on any device.
- Leave out people who bought, returned to the cart or asked to stop.
- "Your cart expires tonight" only when it does.
- Text messages need their own consent in many countries.

## Quirks
- Wallet buttons show only on supporting devices and browsers. Apple Pay can also appear on Windows, as a code to scan with an iPhone or iPad on version 18 or later, when the store's setup supports it. If it is missing there, ask the payment provider before calling it a fault.
- Analytics loses orders when the shopper does not return from an outside payment page to the confirmation page. Compare with the store's count.
- Payment providers listed as a traffic source mean the visit was split. Exclude them as referrers.
- In app browsers, such as inside social apps, often lack autofill, wallets and saved sign ins. Walk the path there if social is a main source.
- Test cards behave better than real ones. After release, one real low value order by the business, refunded afterwards, shows what tests cannot.
