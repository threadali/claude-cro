# How to make the fixes

Smallest first. Each has the change, then how to know it worked.

## 1. Words and settings, minutes
- **Button, heading, reply time.** Change the text in the form tool. Read heading, last field and button aloud together.
- **Make a field optional.** First check the lead system, because a field it requires will make sends fail in silence. Then send one agreed test with the field empty and see the record arrive.
- **Hide a field.** Keep it in the tool so the stored answers stay. Remove it from any rule that depends on it.
- **Thank you message.** Three lines. It worked, who does what by when, what to do if urgent.
- **Reply address.** Set the reply to field to the visitor's email and the sender to an address on the business's own domain.

## 2. Field settings, an hour
A name, email, phone and code field with everything set.
```html
<label for="name">Full name</label>
<input id="name" name="name" type="text" autocomplete="name" autocapitalize="words" autocorrect="off" spellcheck="false" required>

<label for="email">Email</label>
<p id="email-hint">We send your quote here.</p>
<input id="email" name="email" type="email" autocomplete="email" aria-describedby="email-hint" required>

<label for="phone">Phone (optional)</label>
<input id="phone" name="phone" type="tel" autocomplete="tel">

<label for="code">Six digit code</label>
<input id="code" name="code" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6">
```
Works when a phone fills the first three from its own saved details, the hint is read aloud with the email field, and pressing each label selects its field.

## 3. An error people can use, an hour or two
```html
<label for="postcode">Postcode</label>
<input id="postcode" name="postcode" autocomplete="postal-code" aria-invalid="true" aria-describedby="postcode-error">
<p id="postcode-error">Enter a full postcode, like LS1 4AP</p>
```
- Set `aria-invalid` and show the message only after a failed check. Take both away once it is right.
- After a failed send, move focus to the first wrong field. On long forms put a list at the top as well, each line a link to its field.
- Clean the value before checking it. Trim spaces, then remove spaces, dashes and brackets from phone numbers in the stored copy and leave what the person sees alone.

Works when a person using only the keyboard can send it empty, land on the first problem, fix all of them and send.

## 4. Silent protection, an hour or two
Add them in this order and stop when fake sends are few.
1. A trap field hidden from people, screen readers and autofill.
2. A check that refuses sends made within a second or two of the page opening.
3. A limit on sends from one place in a short time.
4. A background bot check from an outside service, with a retry when it fails.
5. A puzzle, for doubtful sends only.

Put doubtful sends in a review folder for the first two weeks, and do not delete them. Read the folder daily and count the real people in it. Loosen the rule when there are any.

## 5. One page into steps, a day or more
1. Write every field on its own line. Group by kind. Need, details, contact.
2. Put the easiest question about their need first and contact last.
3. Write the rule for each branch as "when the answer is X, show Y".
4. Keep the answers in the page while moving, and never in the page address.
5. Move focus to the heading of each new step.
6. Record "step reached" for each step before release, or nobody will know which one loses people.

Works when every route can be walked with the keyboard, back keeps the answers, and the record of each route is complete.

## 6. Needs a yes from the business
- **Cutting a field sales asked for.** Show the last 50 leads. How many had a useful answer, and did it change what was said on the first call?
- **Showing a price range.** Show the questions leads ask first on the call.
- **Routing poor fit leads away.** Agree where they go, and check each month that good ones were not sent there.
- **A new promise on reply time.** Look at real reply times first. Promise what is met on nine days out of ten.

## Asking sales the right way
Three questions settle most arguments about fields.
1. What do you do differently when this answer is A and not B?
2. When did it last change what you did?
3. If it were missing, how would you find out, and how long would that take?

"Nothing", "I do not know" and "I would ask on the call" all point to ask later.
