# Flow checks

Every line is a check, its fault and its fix. Mark each one pass, fault, not checked or does not apply, on a phone and on a desktop. The part in brackets is where a fault counts in step 7. Lines that need a real account are marked with a star. Without permission to make one, write "not checked" beside them. For labels, keyboards, autofill and error wording inside the form, use the checks in `form-optimization` as well, and do not list the same fault twice.

## 1. The way in (entry)
- **Every sign up button leads to the same start.** Press each one on the home page, pricing page, footer and blog. Fault when one opens an old form or the sign in screen. Fix the link.
- **The button and the screen agree.** Fault when "Start free trial" opens "Request a demo". Fix the wording of whichever is untrue.
- **The plan and billing period carry over.** Choose the yearly middle plan and look for it on the sign up screen. Fault when it resets. Fix by passing the choice in the link and showing it.
- **The trial terms are the same everywhere.** Compare the page, the sign up screen, the terms and the first email. Fault on any difference in length, card or limits. Fix after the owner says which is true.
- **An invitation or discount code survives.** Follow a link with a code. Fault when it is lost at the first redirect. Fix by keeping it and showing "Code applied".
- **A signed in person is not asked to join.** Fault when the button starts a second account. Fix with "Open your account".
- **Sign in and sign up are easy to tell apart.** Fault when the two buttons look alike and people pick the wrong one. Fix with different words and weight, and a link from each screen to the other.
- **The campaign source reaches the account record.** Fault when it is dropped at the app's own address. Fix by storing it at the first visit and saving it with the account.

## 2. Fields and screens (fields and steps)
- **Each field passes "can the account exist without this".** Fault when nobody can say what it feeds. Fix by moving it to after the account, or cutting it.
- **One account needs one identifier.** Fault when both a username and an email are required for a product with no public profile. Fix by using the email.
- **A public username is suggested and checked live.** Fault when "taken" appears only after sending. Fix with a check on leaving the field and two free suggestions.
- **The workspace address is suggested from the name.** Fault when a stranger has to invent a web address in the first minute. Fix with a filled value that can be edited later.
- **The number of screens is known.** Fault when a third screen arrives unannounced. Fix with a true count or by saying what is left.
- **Nothing on the screen leads away.** Fault when the full site menu and an offer sit beside the form. Fix with the logo, the form, help and the sign in link.
- **The benefit stays in sight.** Fault when the screen is a bare form and the visitor came from an ad. Fix with one line on what they are about to get.
- **Reload and back keep the answers.** Fault when either empties a screen. Fix the state, and never keep the password in the page address or in storage.
- **Country, language and currency are guessed and can be changed.** Fault when they are locked by location. Fix with an open choice.
- **Age or eligibility is asked early and plainly** when the product needs it. Fault when a person fills six fields and is then refused. Fix the order.

## 3. Password and outside sign in (sign in and password)
- **The rules show before typing.** Fault when they appear one at a time after each failed try. Fix by listing them all at the start.
- **A password manager can create and save one.** Use a suggested password. Fault when it is refused as too long, or saved without the email. Fix the limits, and use `autocomplete="username"` and `autocomplete="new-password"`.
- **Pasting is allowed and the text can be shown.** Fault when either is blocked. Fix by removing the block and adding a show button with a text label.
- **The limit is generous and nothing is cut in silence.** Set a long password, then sign in with it.\* Fault when sign in fails because the end was dropped. Fix the storage limit, and say the maximum if there is one.
- **The outside options suit the audience.** Fault when five logos stand in a row, or an office tool lacks Microsoft. Fix with the one to three that people use, from the account records.
- **The outside sign in asks for little.** Read the permission screen. Fault when it asks for contacts or files on day one. Fix by asking for name and email only, and for the rest when a feature needs it.
- **Pressing cancel on the outside screen returns to the form.** Fault when it lands on a blank or error page. Fix the return address.
- **The outside window works in the apps your ads run in.** Open the page from a social app. Fault when nothing happens. Fix by leading with email there, or by offering "Open in browser".
- **The option used last time is remembered.** Fault when a returning person cannot recall whether it was Google or a password. Fix with a small "Last used" mark on that device.
- **An account made with Google can add a password later,** and the other way round.\* Fault when losing one means losing the account. Fix in the account settings.

## 4. Email check (email check)
- **It blocks only what the risk needs.** Compare with the risk table in step 4. Fault when a private notebook app stops at "check your inbox". Fix by letting people in and reminding them.
- **The message arrives while the person still waits.**\* Time it for the mail services your audience uses. Fault when it takes more than about a minute, or lands in spam or a promotions folder. Fix the sender setup first, then the wording.
- **The sender is the product's name on its own domain.**\* Fault on a generic or unknown sender. Fix the sender name and address.
- **The address is shown with a way to correct it.**\* Fault when a typing slip can be solved only by starting again. Fix with "Change email" on the same screen.
- **Send again works and says so.**\* Fault when pressing it changes nothing visible. Fix with a line that a new code was sent and the old one no longer works.
- **An expired or used link leads somewhere useful.**\* Fault on a bare error. Fix with a button that sends a new one, or a sign in link when the address is already confirmed.
- **Opening the link on another device finishes the job.**\* Fault when the first screen waits for ever, or the phone asks for a password. Fix by letting the waiting screen notice, and by offering a code.
- **The code field takes a pasted code, with or without a space.**\* Fault when six single boxes refuse a paste. Fix with one field.
- **The next screen continues the task.**\* Fault when confirming leads to the home page. Fix the target to the place the person was heading for.

## 5. Awkward paths (errors and awkward paths)
- **A known email is met kindly.** Enter an address that has an account. Fault on "Invalid email" or a dead end. Fix with a route to sign in and reset with the address filled in. Where the account itself is private, such as health or dating, show the same neutral message to everyone and explain by email.
- **A mistyped address is noticed.** Type a common slip such as "gmial.com". Fault when it passes without a word. Fix with a suggestion the person can accept or ignore, never a refusal.
- **Real addresses are accepted.** Try a plus sign, a long new ending and capital letters. Fault on any refusal. Fix the rule.
- **A failed bot check has a way on.** Fault when the button does nothing. Fix with a message, a retry and a contact route.
- **A lost connection does not make two accounts.** Send on a slow network and press twice. Fault on an "already exists" error for the account just made. Fix by locking the button and treating the second try as success.
- **Leaving halfway can be picked up.** Fault when the person starts over tomorrow. Fix by keeping the account and opening at the next screen.
- **An invited person joins the right team.**\* Follow an invitation with a new email and with an existing account. Fault when either makes a separate empty workspace. Fix by carrying the invitation through every sign in option.
- **A colleague who signs up alone is told a team exists,** where the email domain belongs to one company.\* Fault when offices fill with single accounts. Fix with "Ask to join", approved by the team, and never for public mail domains.
- **Reset works from the sign in screen in one pass.**\* Fault when the reset ends at a second sign in, or the message never comes for accounts made with Google. Fix with a message that names the way they joined.
- **Too many tries ends in a wait and not a wall.** Fault when a person is locked with no time given. Fix with the wait and the reset route.

## 6. Card and terms (card and terms)
- **The charge, its date and the way to cancel are beside the button.** Fault when any of the three sits only in the terms. Fix with the card screen line in the wording table. This is a blocking fault.
- **The reason for a card is given.** Fault when it is asked with no explanation. Fix with the true reason in one line.
- **The date is worked out, not described.** Fault on "after your trial". Fix with the day and month.
- **The amount includes tax, or says it does not.** Fault when the first bill is higher than the screen. Fix the display.
- **A bank hold is explained.** Fault when a check amount appears on the statement without notice. Fix with one line, after asking billing what customers see.
- **A failed card keeps the account.** Use the payment provider's test cards on a test site. Fault when the person loses everything typed. Fix by saving the account first.
- **The reminder is really sent.** Ask to see one. Fault when the screen promises it and no message exists. Fix before release.
- **Cancelling in the trial is as easy as starting.** Find it in the settings.\* Fault when it needs a call or chat. Fix with a button that states what happens to the data.
- **What happens at the end of a free trial is stated.** Fault when nobody knows whether work is deleted. Fix with the true rule on the start screen and in the reminder.
- **Terms and privacy open beside the flow.** Fault when they replace the form. Fix the link.

## 7. The first visit (first use)
- **The first screen names one task.**\* Fault when a menu of twelve items is all there is. Fix with one button that leads to a result.
- **The task matches the promise that brought them.**\* Read the ad or page, then the first screen. Fault when they came for invoices and meet a dashboard. Fix by opening the matching place.
- **Setup questions change something.**\* Answer them two ways in two test accounts. Fault when the next screens are the same. Fix by cutting the question.
- **Every question can be skipped, and the skip is visible.**\* Fault when it is pale or missing. Fix the style.
- **Heavy work waits.**\* Fault when a data import, a code snippet or a colleague is needed before anything is seen. Fix with sample data first and the real import second.
- **An empty screen says what goes there.**\* Fault on "No data". Fix with one line and the button that fills it.
- **A long import shows progress and lets the person leave.**\* Fault when the tab has to stay open with no sign of it. Fix with a message when it is ready.
- **The invite asks for a colleague after the first result.**\* Fault when it is the second screen. Fix the order, and never send to a whole address book.
- **Help is reachable from the first screen.**\* Fault when it needs a paid plan to ask a question about getting started. Fix with a link and the true reply time.

## 8. The first messages (first use)
- **The welcome message carries one next step.**\* Fault when it holds eight links. Fix with the first task and how to get help.
- **Messages follow what the person did.**\* Finish the first task, then wait for the second message. Fault when it asks for the task again. Fix the stop rule.
- **Trial messages give the date and the choice.** Fault when the last one says only "Upgrade now". Fix with what ends, when, what it costs and what happens otherwise.
- **They can be stopped without losing the needed ones.** Fault when leaving the tips also ends receipts and security notices. Fix by separating the lists.
- **A reply reaches a person.**\* Fault on a no reply address in the first week, when questions are most likely. Fix the reply address.

## 9. Counting (evidence, not judged as a part)
- **Each step has its own event,** from the button to first use. Fault when only "account created" is counted. Fix before ranking steps.
- **Outside sign in is counted with the method.** Fault when Google accounts appear with no start. Fix by sending the method with both events.
- **The person is one person across devices.** Fault when confirming on a phone looks like a second visitor. Fix by joining on the account once it exists.
- **First use is one agreed action.** Ask three people in the business. Fault on three answers. Fix by choosing the action, then compare how many who did it and how many who did not are still active a month later.
- **Staff, tests and fake accounts are left out.** Fault when a burst of accounts never opens the product. Fix with a rule, and count what it removes.

## 10. By kind of sign up
**Team product**
- **The first person can work alone.** Fault when nothing happens until others join. Fix with a sample team or a solo task.
- **Roles are plain at the invite.** Fault when "Editor" and "Member" are not explained. Fix with one line each.

**Regulated product**
- **What is needed is listed before the start.** Fault when an identity document is asked for on screen five. Fix with the list and the true time.
- **Each demand says who requires it and why.** Fault when it feels like curiosity. Fix with one line checked by the compliance owner.
- **A refused or delayed check has a next step.** Fault on "We could not verify you". Fix with what to try, how long it takes and whom to ask.

**App on a phone**
- **The product can be tried before the account,** where the result needs no private data. Fault when the first screen after installing is a form. Fix by asking when there is something to save.
- **Permission requests wait for their moment.** Fault when notifications, contacts and location are asked in a row. Fix by asking at the feature that uses each.

**Shop or community account**
- **Buying or reading works without it.** Fault when an account stands in the way. Fix by offering it after the order or the first post.
- **The gain is stated.** Fault on "Create an account for a better experience". Fix with the true gain, such as order tracking or a saved size.

**Developer product**
- **The key or first command is on the first screen.**\* Fault when it is under settings. Fix with a copy button and a request that works at once.
- **Test and live are clearly apart.**\* Fault when a newcomer can charge or message real people by mistake. Fix by starting in test.

## Places a quick pass misses
- The sign up form inside the product's own help pages, integrations and app store listings
- The screen seen after pressing back from the confirmation screen
- The invitation email opened by someone who already has an account
- The account created by buying, whose owner never set a password
- The person who joins again after closing an account
- The trial that ended while the person was on holiday
