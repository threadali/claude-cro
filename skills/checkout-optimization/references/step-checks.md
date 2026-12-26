# Checks for each step

Each line gives the check, then the fault, then the fix.

## Cart
- **Total cost.** Look for items, delivery, tax and any fee. Fault when it says "calculated at checkout" and nothing more. Fix with a figure for the main country, or an estimate by postcode.
- **Delivery date.** Fault when missing or given only as working days. Fix with "Arrives Tue 4 to Thu 6".
- **Edit in place.** Change size and quantity, remove, undo. Fault when it reloads to the top or needs the product page.
- **One main button**, visible without scrolling on a phone. Fault when "Continue shopping" looks the same.
- **Code box.** Fault when an open empty box invites a hunt for codes. Fix with a small link. A wrong code explains why ("ended 1 May", "not on sale items").
- **Threshold message** updates correctly and is based on the total after discount, or says otherwise.
- **Product line** shows picture, variant, price and stock problems.
- **Returns** in one line by the button.
- **Empty cart** offers a way back.
- **Cart kept** after closing the browser, and on signing in it merges and does not replace.

## Account
- **Guest first**, in plain sight and the largest choice. Fault when it is a grey link under a sign in form.
- **Sign in is optional and quiet** with the cart kept, and password reset does not lose it.
- **Known email** does not block a guest order. Offer sign in and let them carry on.
- **Account offer after the order**, needing only a password or a link.

## Details
- **Email first**, so the order can be saved, with a plain note if it is used for reminders.
- **Fields.** Name, address, phone only with a reason ("for the courier"). Fault on title, gender, fax, birth date without need.
- **Lookup** suggests addresses and allows entry by hand. Try a flat, a new building and a rural address.
- **Autofill** completes the form in one press. If not, see the settings in `form-optimization`.
- **Billing same as delivery** is the default and is visible.
- **Country changes the form.** State, county and postcode change name and need. Fault when a state is required where none exists.
- **Marketing consent** is separate and unticked.
- **Errors** beside the field, nothing cleared.

## Delivery
- **Each option** shows price, date and carrier or type. Fault on "Standard" and "Express" with no dates.
- **A sensible default.** Normally the cheapest. Fault when a paid option is chosen in advance.
- **Cut off time** is true and in the shopper's time zone.
- **Pick up points** when common in the country, with opening hours.
- **No delivery to this place** is said as soon as the country or postcode is known, not after payment.
- **Duties abroad.** Says whether they are included and who collects them.

## Payment
- **Methods** suit the country and are visible before the last step.
- **Wallets** show only where they work, and the wallet sheet shows the full total.
- **Card fields.** Number keyboard, spaces accepted, type detected, autofill and camera scan allowed, expiry in one field.
- **Total beside the button**, equal to the last screen. The button names the act ("Pay 49.00"). In the European Union the button must make the duty to pay plain (Directive 2011/83/EU, Article 8).
- **Declines** say what to try next and keep everything except the code. See the wording in the second reference.
- **Bank check** opens inside the page on phones, and cancelling returns to payment with the order kept.
- **Double press** cannot charge twice.
- **Subscription** shows first charge, later charge, date and how to cancel.
- **Security line** is one true sentence. No wall of badges.

## Review and confirmation
- **Review** only when it adds something, such as edit links. An extra screen that repeats is a fault.
- **Confirmation** has order number, items, address, delivery date, total, how to change or cancel, contact.
- **Email** arrives within minutes with the same facts.
- **After the order** offers the account and at most one next step.

## Whole flow
- Menu, promotions and footer links are removed or reduced, and a way back to the cart stays.
- Progress is visible when there is more than one step.
- Back works and keeps the answers.
- Each step responds quickly on a phone connection. Outside scripts on the payment step are only the needed ones.
- The full path can be done by keyboard and with a screen reader, and errors are announced.
- Currency and language stay the same from product to confirmation.
- Help is reachable without losing the checkout.
