# Screens and methods

## Before the form
- The button names the result ("Start free trial"). Fault when it opens something else.
- Trial length, what is included, card needed or not, and what happens at the end sit beside it.
- The plan chosen on the pricing page is still chosen here.

## The form
- **Fields.** Email, then password or link. `autocomplete="email"` or `username`, and `new-password`.
- **Password.** Rules in view before typing and ticked off live. A show button. Pasting is allowed. Long phrases are accepted. NIST guidance (SP 800-63B, revision 4, read 26 December 2026) asks for at least 15 characters when the password is the only check and 8 when there is a second one. It wants a check against known leaked passwords, and no forced symbols or regular changes.
- **Outside sign in.** Offer the one to three the audience uses. Google suits most, Microsoft suits offices, Apple suits iPhone apps, GitHub suits developers. Company single sign on belongs behind "Use company sign in".
- **Say what is taken** from the outside account, and ask for the least.
- **Existing account** link is visible, and entering a known email leads to sign in with the email filled.
- **Progress** shown when there is more than one screen.
- **Nothing else** on the page competes. A short reminder of the benefits is fine.

## Wording
| Moment | Text |
|---|---|
| Heading | "Create your account. Free for 14 days, no card" |
| Password help | "At least 15 characters. A short sentence works well" |
| Known email | "You already have an account with this email. Sign in, or reset your password" |
| Leaked password | "This password has appeared in a leak elsewhere. Choose another" |
| Email sent | "We sent a code to ana@example.com. It works for 10 minutes. Change email / Send again" |
| Expired link | "This link has expired. Send a new one" |
| Card screen | "Today 0. First charge 29.00 on 12 June. Cancel in Settings any time before then. We will email you three days before" |
| Skipped question | "Skip for now. You can add this later" |

Fill every figure from the real terms.

## Email check
- A code typed on the same screen avoids switching devices. A link is easier on one device. Offer both when possible.
- The message arrives within a minute, comes from the main domain, has one button and shows the code in the subject.
- Show the address used with a way to correct it. A typing slip is the usual reason mail never arrives.
- Send again after a short wait, and the older code says clearly that it was replaced.

## Questions after the account
- Each changes something the person sees next. If nothing changes, cut it.
- One per screen, three at most, choices and not typing, with a skip.
- Say why. "So we can set up the right template."

## First screen in the product
- One clear task, with the time it takes.
- Sample data that can be deleted in one press, marked as a sample.
- A short checklist of up to five items is fine. A forced tour of the menus is not.
- The empty state says what this place is for and has the button that fills it.

## Quirks
- **Office mail scanners open links.** A link that works once may be used up by the scanner before the person sees it. Make the link open a page with a confirm button, or use a code.
- **Email inside social apps.** In app browsers can block outside sign in windows. Google refuses its sign in inside embedded browsers. Offer email there.
- **Two accounts for one person.** Google first, password later. Join them after proving the email, and never without proof.
- **Apple's hidden address.** People may sign up with a relay address. Mail to it works only from registered senders, and matching with other lists fails.
- **Plus addresses and new domain endings** are valid. Rejecting them turns real people away.
- **Trial end by time zone.** State the date, and end it at the end of that day for the customer.
- **Analytics split.** A person who confirms on a phone after starting on a desktop looks like two. Join on the account.
- **Test accounts** left in the data raise sign up and lower first use. Mark them.

## How to make the fixes, smallest first
**Minutes, in the page or form tool**
1. **Say the terms beside the button.** Length, card or no card, what happens at the end. Works when a stranger can repeat all three after one look.
2. **Make a field optional, then watch it.** Check first that the sales tool does not require it, or new accounts will fail to arrive there.
3. **Rewrite errors and email wording** from the table above.

**Hours, with a developer**
4. **Send a known email to sign in** with the address filled in. Works when nobody has to type it twice.
5. **Set the autofill values** so a password manager saves the email and the password together. Works when signing out and in again takes one press.
6. **Turn the used or expired link into a page** with one button that sends a new one.
7. **Add events for each step** before any larger change, or nobody will know whether it helped.

**Days**
8. **Let people in before the email is confirmed.** List every action that reaches another person or costs money. Block only those until the address is confirmed. Remind inside the product with the address shown and a way to correct it. Decide with the owner what happens to accounts that never confirm, and hold them, do not delete them unasked.
9. **Move questions behind the account.** Create the account after email and password, then ask one question per screen, saving each answer as it is given. Works when closing the window after question one still leaves a usable account.
10. **Join two accounts of one person.** Ask them to prove control of both, show what each holds, keep both sets of work, and record the join so that it can be undone.

**Needs a yes from the business**
- Adding or removing the card, the phone number or an outside sign in
- Any change to password, email or abuse rules, with the person who answers for security
- Trial length, limits, or what happens to work when a trial ends
- Deleting old unconfirmed accounts

After each change that touches sign in, open an account made before the change. New accounts nearly always work. Old ones are where it breaks.
