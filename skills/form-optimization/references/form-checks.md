# Form checks

Every line is a check, its fault and its fix. Mark each one pass, fault, not checked or does not apply, on a phone and on a desktop. The part in brackets is where a fault counts in step 8. Press send with real looking details only when that was agreed.

## 1. Before the first field (button, reassurance, after sending)
- **The heading names the reward.** Fault on "Contact us" or "Fill in the form". Fix with what they get and when ("Get your quote today").
- **The form looks as short as it is.** Fault when three fields sit in a tall box with wide gaps. Fix the spacing so the button shows on the first view.
- **What is needed is said first** when papers or numbers are required. Fault when people learn on step three that they need a policy number. Fix with a short list above the start.
- **The time it takes is true.** Fault when "2 minutes" takes six. Time it on a phone and fix the line.
- **There is another way to get in touch.** Fault when the form is the only route. Fix with a phone number or address below it.
- **It is found where people look for it.** Fault when the button "Contact" opens a mail program with no warning. Fix with the form, and the address as text.
- **Only one form is in play.** Fault when a newsletter box sits beside the lead form. Fix by moving it to the footer.

## 2. Each question (every field earns its place)
- **One question asks one thing.** Fault on "When and where do you need it?" in one box. Fix by splitting, or by choosing the one that matters.
- **The wording is the visitor's.** Fault on "Nature of enquiry". Fix with "What do you need help with?".
- **Every choice list fits every visitor.** Try to answer as three different customers. Fault when one has no true answer. Fix with "Something else" and "Not sure yet".
- **Ranges do not overlap or leave gaps.** Fault on 1 to 10, 10 to 50. Fix with 1 to 10, 11 to 50.
- **Few choices are shown, many are searched.** Fault when three options hide in a menu, or 200 need scrolling. Fix with buttons for up to about six and a search box for long lists.
- **Nothing is chosen in advance** where the choice matters. Fault when the first option gets picked by those who skip. Fix with an empty start.
- **Nothing is asked twice.** Fault when postcode is needed again in the address. Fix by carrying it over.
- **Nothing is asked that is already known.** Fault when a signed in customer types their name. Fix by filling it in, editable.
- **Sensitive questions carry their reason.** Fault when birth date, income or health is asked bare. Fix with one line below the label.
- **Required means required.** Fault when "n/a" or "x" is common in stored answers. Fix by making it optional or cutting it.

## 3. Labels and layout (order and layout, labels and types)
- **Labels stay visible while typing.** Fault when the hint inside the box is the label. Fix with a label above.
- **Pressing the label selects the field.** Fault when nothing happens. Fix the link between them.
- **Hints sit between label and field.** Fault when they are below, hidden by the phone keyboard. Fix the place.
- **Field width hints at the answer.** Fault when a postcode box is as wide as the message box. Fix the width.
- **One column.** Fault when two unrelated fields share a row and one gets missed. Fix the layout.
- **Groups have headings** when there are more than about six fields. Fault on one long run. Fix with two or three groups.
- **The Tab key follows the eye.** Fault when it jumps. Fix the order in the page and not with numbers.
- **Checkbox and radio labels can be pressed.** Fault when only the tiny box works. Fix by wrapping the text in the label.
- **The form fits at 320 px wide.** Fault when it scrolls sideways. Fix fixed widths.

## 4. Typing on a phone (labels, types, autofill, keyboards)
- **The right keyboard opens** for email, phone and codes. Fault when letters open for a phone number. Fix the type or `inputmode`.
- **The browser fills it in one press.** Fault when it skips fields or puts the name in the company box. Fix the `autocomplete` values.
- **Names are not corrected.** Fault when the phone changes a surname. Fix with `autocorrect="off"`, `autocapitalize="words"` and `spellcheck="false"`. Older browsers ignore the first, so test on a real phone.
- **Email is not capitalised.** Fault when the first letter turns large and the check refuses it. Fix with the email type, and accept either case.
- **Pasting works everywhere.** Paste an email and a code. Fault when it is blocked. Fix by removing the block.
- **Dates can be typed.** Fault when a birth year takes 40 presses in a calendar. Fix with three boxes.
- **The next key moves on.** Fault when it sends a half filled form. Fix the key action and the check.
- **The field being typed in stays in view.** Fault when a pinned bar or the keyboard covers it. Fix by hiding the bar while typing.

## 5. Mistakes (errors and tolerance)
- **Send it empty.** Fault when nothing visible happens, or only one of five problems is shown. Fix by marking all and moving to the first.
- **Messages say how to fix it.** Fault on "Invalid". Fix with the wording in the field guide.
- **It does not shout early.** Fault when red shows after one letter. Fix by checking on leaving the field.
- **A fixed field clears its error at once.** Fault when it stays red until the next send. Fix the timing.
- **Normal variations pass.** Try spaces in the phone, a plus in the email, an apostrophe, an accent, a long name, a new email ending, a foreign postcode. Fault on any refusal. Fix the rule.
- **Trailing spaces are removed.** Paste an email with a space after it. Fault when refused. Fix by trimming before the check.
- **The limit is shown before it is reached.** Fault when a message is cut or refused at the end. Fix with a count.
- **A failed send keeps every answer.** Turn the connection off and send. Fault when the form clears. Fix with a message and a retry.
- **A failed file upload does not lose the rest.** Fault when it does. Fix by uploading apart from the send.
- **The bot check has a way out.** Fail it on purpose. Fault when there is no message. Fix with a retry and a phone number.
- **Colour is not the only sign of an error.** Fault when only the border turns red. Fix with words and a symbol.

## 6. Steps (order and layout)
- **The first step is easy and about them.** Fault when it opens with contact details. Fix the order.
- **The count is honest.** Fault when "Step 2 of 3" becomes 2 of 5. Fix by counting the branch, or name the stages.
- **Back keeps answers.** Use both the form's button and the browser's. Fault when either empties a step. Fix the state.
- **Each step moves to its top.** Fault when a phone shows the middle of the new step. Fix the scroll and focus.
- **A branch never asks what does not apply.** Walk each route. Fault when a tenant is asked about ownership. Fix the rule.
- **Required fields in hidden steps do not block sending.** Fault when send does nothing. Fix by requiring only what is shown.
- **The last step shows what was entered** on long forms, with edit links. Fault when a mistake cannot be seen. Fix with a short summary.
- **Saved progress really returns.** Close and reopen the link on another device. Fault when it is empty. Fix, or do not promise it.

## 7. Sending and after (button, reassurance, after sending)
- **The button names the result.** Fault on "Submit". Fix with "Get my quote".
- **It shows it is working.** Fault when a slow send looks dead and gets pressed again. Fix with a progress state and a lock.
- **Success replaces the form.** Fault when the form clears and a small line appears elsewhere. Fix with a full message in the same place.
- **The message says who, how and when.** Fault on "We will get back to you". Fix with the true time.
- **The confirmation email arrives.** Fault when it is missing, in spam or from an unknown name. Fix the sender.
- **The reply goes to the visitor.** Ask the owner to press reply on a stored lead. Fault when it goes to the website address. Fix the reply to setting.
- **The lead reaches a person on a day off.** Fault when it goes to one inbox. Fix with a shared one or a rule.
- **Every answer arrives.** Compare the sent form with the stored record. Fault when a field is empty or cut. Fix the mapping.

## 8. Consent and care for the details (button, reassurance, after sending)
- **Marketing consent is apart from the request.** Fault when sending the form signs people up. Fix with an unticked box.
- **The privacy link works and opens beside the form.** Fault when it leaves the page. Fix the link.
- **Private answers are not in the page address.** Look at the address after sending. Fault when the email shows there, because it then lands in analytics. Fix by sending with the post method.
- **Recording tools hide typed text.** Fault when a replay shows names or numbers. Fix the masking before anything else.
- **Only the people who need them get the details.** Fault when leads are copied to a long list. Tell the business.

## 9. Counting (tracking to qualified lead)
- **Seen, started, sent and succeeded are separate events.** Fault when only button presses are counted. Fix by counting success from the server's answer.
- **Errors are counted by field name.** Fault when typed values are recorded. Fix by sending the name and kind of error only.
- **The source is stored with the lead.** Fault when the record has no campaign. Fix with hidden fields filled from the link.
- **Qualified leads are marked by the person who replies.** Fault when quality is a feeling. Fix with one yes or no in the lead list.

## 10. By kind of form
**Quote or call out**
- **A photo can be added.** Fault when the job is easier to show than describe. Fix with an optional upload.
- **The price range is given when the answers allow it.** Fault when a long form ends with "we will call". Fix with a range on the last screen.

**B2B demo**
- **Free email addresses are not refused.** Fault when a real buyer is blocked. Fix by routing them another way.
- **The calendar follows the form.** Fault when a good lead waits for an email. Fix with times on the thank you page.

**Booking**
- **Availability comes before details.** Fault when the slot is refused after typing. Fix the order.
- **The visitor can change or cancel.** Fault when that needs a call. Fix with a link in the confirmation.

**Support or complaint**
- **The topic list leads to the right desk.** Fault when "Other" is the most used. Fix the list from real messages.
- **It offers an answer first and never forces it.** Fault when help articles block the form. Fix with a clear "Still need help".

**Application, medical or finance**
- **Save and return exists.** Fault when a long form must be done in one go. Fix, with a safe way back in.
- **Why each sensitive item is needed is written.** Fault when a lawful question looks nosy. Fix with the reason.
- **Leaving is safe on a shared device.** Fault when answers stay on screen. Fix with a clear end and a time limit that warns first.

**Job application**
- **A document fills the fields, or replaces them.** Fault when people upload it and then type it all again. Fix by asking for one.

**Newsletter**
- **What arrives and how often is stated.** Fault on "Stay in the loop". Fix with the topic and rhythm.
