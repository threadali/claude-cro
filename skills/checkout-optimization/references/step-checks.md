# Checks for each step

Each line gives the check, then the fault, then the fix. Mark each one pass, fault, not checked or does not apply, on a phone and on a desktop. The groups match the steps judged in step 4 of the skill.

## Cart
- **Total cost.** Look for items, delivery, tax and any fee. Fault when it says "calculated at checkout" and nothing more. Fix with a figure for the main country, or an estimate by postcode.
- **Delivery date.** Fault when missing or given only as working days. Fix with "Arrives Tue 4 to Thu 6".
- **Edit in place.** Change size and quantity, remove, undo. Fault when it reloads to the top or needs the product page. Fix with controls in the line and an undo.
- **One main button**, visible without scrolling on a phone. Fault when "Continue shopping" looks the same. Fix by making the second one a text link.
- **Code box.** Fault when an open empty box invites a hunt for codes. Fix with a small "Add a code" link.
- **Wrong code message.** Try an expired, a misspelled and an excluded one. Fault on "Invalid code". Fix with the reason ("ended 1 May", "not on sale items").
- **Threshold message.** Add and remove items around the free delivery level, then apply a code. Fault when the message is wrong after the discount. Fix the rule, or state that it counts before discount.
- **Product line.** Fault when picture, chosen variant or unit price is missing. Fix the template, as shoppers check here that they picked the right one.
- **Stock change.** Leave an item that sells out in the cart. Fault when it is found out only at payment. Fix with a message in the cart and a way to swap.
- **Price change.** Fault when the price has moved since it was added and nothing says so. Fix with one line showing both.
- **Returns** in one line by the button. Fault when missing. Fix with days and who pays.
- **Empty cart** offers a way back. Fault on a bare "Your cart is empty". Fix with recent items and top categories.
- **Cart kept.** Close the browser and return, then sign in. Fault when it is emptied, or replaced by an old saved one. Fix the storage time and merge the two.
- **Cart drawer and cart page agree.** Fault when the drawer lacks delivery, code or total that the page has. Fix the drawer, or send people to the page.
- **Suggested extras** stay under the button and need a press to add. Fault when one is added by itself. Fix by removing it.

## Account
- **Guest first**, in plain sight and the largest choice. Fault when it is a grey link under a sign in form. Fix the order and weight.
- **Sign in is optional and quiet.** Fault when the cart is lost on the way. Fix the return address after sign in.
- **Password reset** brings the shopper back to the same step. Fault when it ends on the account page. Fix the link in the email.
- **Known email** does not block a guest order. Fault on "This email already exists". Fix by offering sign in and letting them carry on.
- **Account offer after the order**, needing only a password or a link. Fault when it asks for the address again. Fix by filling it from the order.
- **Social or wallet sign in** returns to checkout with the cart. Fault when it lands on the homepage. Fix the redirect.

## Details
- **Email first**, so the order can be saved. Fault when it is asked last, or when reminders are sent with no notice. Fix the order and add a plain note.
- **Fields.** Name, address, phone only with a reason ("for the courier"). Fault on title, gender, fax, birth date without need. Fix by removing or making optional.
- **Lookup** suggests addresses and allows entry by hand. Try a flat, a new building and a rural address. Fault when the hand route is hidden. Fix with a visible link.
- **Lookup fills every part.** Fault when it drops the flat number. Fix the mapping and place the cursor in the empty field.
- **Autofill** completes the form in one press. Fault when any field stays empty. Fix with the settings in `form-optimization`.
- **Billing same as delivery** is the default and is visible. Fault when both are asked in full. Fix the default.
- **Country changes the form.** State, county and postcode change name and need. Fault when a state is required where none exists. Fix the rules for each country sold to.
- **Company and tax number** appear only when asked for. Fault when shown to every private buyer. Fix with an "I am buying for a business" link.
- **Marketing consent** is separate and unticked. Fault when ticked or folded into the terms. Fix today.
- **Errors** sit beside the field and nothing is cleared. Fault when only a banner shows. Fix the message and move focus to the first one.
- **Length limits.** Try a long street and a long surname. Fault when they are cut in silence, since the parcel label will be wrong. Fix the limit or show it.
- **A gift or another recipient.** Fault when the buyer cannot send to someone else without the price note. Fix with a tick for "This is a gift".

## Delivery
- **Each option** shows price, date and carrier or type. Fault on "Standard" and "Express" with no dates. Fix the names in the delivery settings.
- **A sensible default.** Normally the cheapest. Fault when a paid option is chosen in advance. Fix the order.
- **Cut off time** is true and in the shopper's time zone. Fault when "order in 2 hours" restarts for each visitor. Fix or remove.
- **Dates skip days nobody delivers.** Test on a Friday and before a holiday. Fault when Sunday is promised. Fix the calendar.
- **Pick up points** when common in the country. Fault when shown without address and hours. Fix the feed.
- **No delivery to this place** is said as soon as the country or postcode is known. Fault when it comes after payment. Fix by checking at the cart.
- **Mixed cart.** Put a large and a small item together. Fault when two parcels bring two charges or dates with no word. Fix with one line on each.
- **Duties abroad.** Fault when nothing says whether they are included and who collects them. Fix with one sentence beside the price.
- **Too few options.** Fault when the only choice is slow and free, and buyers ask for faster. Fix by offering a paid one at true cost.

## Payment
- **Methods** suit the country and are visible before the last step. Fault when a main one is missing. Fix with the list in the second reference.
- **Wallets** show only where they work. Fault when the wallet sheet shows a total without delivery. Fix the setting before promoting the button.
- **Card fields.** Fault when the number keyboard does not open or spaces are refused. Fix with number keyboard, type detected, autofill and camera scan allowed, expiry in one field.
- **Total beside the button**, equal to the last screen. Fault when it differs or is folded away on phones. Fix by placing it next to the button.
- **The button names the act** ("Pay 49.00"). Fault on "Continue" when it charges. Fix the label. In the European Union the button must make the duty to pay plain (Directive 2011/83/EU, Article 8).
- **Declines** say what to try next and keep everything except the code. Fault on "Payment failed". Fix with the wording in the second reference.
- **Bank check** opens inside the page on phones. Fault when cancelling it empties the cart. Fix the return route.
- **Double press** cannot charge twice. Fault when the button stays live with no sign of work. Fix by locking it and showing progress.
- **Leaving to an outside payment page and coming back** keeps the order. Press back there. Fault when the cart is gone. Fix the cancel address.
- **Subscription** shows first charge, later charge, date and how to cancel. Fault when any is only in the terms. Fix beside the button.
- **Instalments** show each payment, the number and any fee. Fault when only the first is large. Fix the text from the lender's approved wording.
- **Gift card and store credit** can be used with another method. Fault when the remainder cannot be paid. Fix the setting, or say so before.
- **Security line** is one true sentence. Fault on a wall of badges, or a badge nobody can explain. Fix by keeping one.

## Review and confirmation
- **Review** only when it adds something, such as edit links. Fault when an extra screen repeats what was seen. Fix by removing it.
- **Edit from review** returns to review. Fault when changing the address restarts the flow. Fix the route.
- **Confirmation** has order number, items, address, delivery date, total, how to change or cancel, contact. Fault when any is missing. Fix the template.
- **Email** arrives within minutes with the same facts. Fault when date or total differs from the page. Fix the email template.
- **After the order** offers the account and at most one next step. Fault when a survey, a share request and a discount compete. Fix by keeping one.
- **Pending payments** are explained. Fault when a bank transfer or cash order looks finished and nobody says what is due. Fix with the steps and the deadline.
- **Confirmation opened again** does not count a second sale. Fault when reload adds one. Fix the tracking.

## Whole flow
- **Few distractions.** Fault when menu, promotions and footer links stay in full. Fix by reducing them and keeping a way back to the cart.
- **Progress** is visible when there is more than one step. Fault when the number of steps grows on the way. Fix the count.
- **Back** works and keeps the answers. Fault when the browser button leaves the shop. Fix the step addresses.
- **Speed.** Each step responds quickly on a phone connection. Fault when an app or tag holds up the payment step. Fix by keeping only the needed scripts there.
- **Access.** The full path can be done by keyboard and with a screen reader. Fault when errors are not announced or a picker needs a mouse. Fix the control.
- **Same currency and language** from product to confirmation. Fault when the last step changes either. Fix the market setting.
- **Help** is reachable without losing the checkout. Fault when it opens in the same tab. Fix with a panel or a number.
- **Time limits** are real and shown. Leave the page for 20 minutes. Fault when the session ends in silence. Fix by keeping the answers and saying what expired.
- **No new amount appears.** Write the total at each screen. Fault on any rise with no action by the shopper. Fix by moving it to the first price.
