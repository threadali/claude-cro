---
name: form-optimization
description: Get more people to finish a lead, contact, quote, demo or booking form, with a keep, cut or ask later decision for every field, fixes for labels, validation and error messages, a multi step layout where it helps, mobile keyboard and autofill settings, and the tracking needed to see where people give up. Use when asked for form optimization, form CRO, form abandonment, too many form fields, a lead form or contact form that does not convert, multi step forms, form validation and error messages, form UX, or how to get better quality leads from a form.
metadata:
  version: 1.1.0
---

# Form optimization

A form is the last few seconds before a lead exists. This skill goes through it field by field, removes the work that does not earn its place, fixes the moments where people get stuck, and keeps an eye on lead quality so that more forms does not mean worse leads.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/field-guide.md](references/field-guide.md) holds the decision and exact settings for each common field, error wording, and build quirks. Open it at steps 3 and 5.
- [references/form-checks.md](references/form-checks.md) holds every check with its fault and fix, in ten groups, with a block for each kind of form. Run it at step 5 and judge the form from it in step 8.
- [references/build-and-fix.md](references/build-and-fix.md) holds the method and code for each fix, smallest first, and how to settle a field with sales. Open it when writing the action list.
- `scripts/form_fields.py` lists every field in a saved page with its missing label, type, autofill and keyboard settings.

## Ground rules
- **Done without asking.** Reading the form, sending it empty, typing wrong values to see errors without completing the send, saving the page, running the script.
- **Asked first.** Any complete send, even with test details, because it may reach a person or start emails. Any edit to the live form or to where it sends.
- **Never done.**
  - Deleting stored submissions or a field that already holds data. Hide or make it optional.
  - Removing a field that the law or the service needs. Explain it instead.
  - Ticking a marketing consent box in advance, or hiding consent inside the terms.
  - Loosening bot or abuse protection without a replacement.
  - Promising a completion rate.

## Where facts come from
1. The form as used, on a phone and a desktop.
2. Form tracking and the lead system. Starts, errors by field, completions, which leads were qualified.
3. The person who replies to leads, for what each answer is used for.
4. The saved page code, for settings.
5. The business owner's opinion of what is needed.

When sales says a field is vital and nobody can show the last time it changed a reply, record both views, propose "optional" or "ask later", and leave the choice to the business.

## Step 1. Restate the job and pick the case
Restate in four lines. The form and what happens to a send (who, how fast, which tool), each field in order, the numbers by device, and the real problem. Too few leads, or too many poor ones.

| Case | Normal number of fields | Keep | Usual mistake |
|---|---|---|---|
| Newsletter or download | 1 to 2 | Email | Asking for phone and company |
| Contact or question | 3 to 4 | Name, reply channel, message | A long topic list |
| Local quote or call out | 3 to 5 | Name, phone, postcode, problem | Full address before a price |
| B2B demo | 4 to 7 | Work email, company, size, need | Eleven fields all required |
| Quote needing details | 6 to 15 in steps | What changes the price | One long page |
| Booking | Date first, then contact | Date, party or service, contact | Contact details before availability |
| Application, medical, finance | What the law needs, in steps with save | All needed fields | Asking the same thing twice |

**Ask only when the answer changes the work.** Default in brackets.
- Which answers are used in the first reply? (Name, contact and need.)
- Too few leads or too weak? (Too few, with quality as the guardrail.)
- May a test send be made? (No, stop before sending.)

## Step 2. Read the numbers
Completion is successes divided by starts. Start rate is starts divided by people who *saw* the form.

| Pattern | Points to | Go to |
|---|---|---|
| Seen but not started | The ask, the look, or the argument above it | Steps 3 and 6, then `landing-page-optimization` |
| Started, dropped at one field | That field | Step 3 |
| Many errors on one field | Its rule or wording | Step 5 |
| Send pressed, no success | A fault, blocked bot check or hidden error | Reproduce it now. Fix before anything else |
| Phone completion well below desktop | Keyboard, autofill, covered button | Step 5 |
| Success, no lead in the system | Delivery fault | Check spam, routing, required fields in the lead system |
| Many leads, few qualified | Missing qualifying question or wrong traffic | Step 4 |

No numbers means `skipped: form counts (not tracked)`, and step 7 becomes part of the fix.

## Step 3. Decide on every field
Ask three questions of each one.
1. Do we use this in the first reply? No means ask later or cut.
2. Is the form the only way to learn it? No means look it up, work it out, or ask on the call.
3. Would a careful visitor hand it over at this point? No means optional, a reason beside it, or move it later.

| Answers | Decision |
|---|---|
| Yes, yes, yes | **Keep** |
| Yes, yes, no | **Keep with a reason**, or move to a later step |
| Yes, no | **Work it out.** Company from the email address, city from the postcode |
| No, but sales uses it before the call | **Ask later** on the thank you page or in the first reply |
| No, nobody can say why | **Cut** |
| Needed by law or safety | **Keep** and say why |

Then check for the hidden costs.
- Two fields asking one thing (confirm email, first and last name that are never used apart).
- A dropdown with no "other" or "not sure".
- "How did you hear about us" required. Make it optional and after the send.
- One free text box doing the work of three questions, or three questions that could be one box.
- A required phone number with no reason. "So we can call about your booking" is a reason.

## Step 4. Balance volume against quality
Fewer fields usually bring more leads, and some of the added ones are weaker. State this trade each time a field is cut or added.

| What the business reports | Do |
|---|---|
| Too few leads, sales has time | Cut to the case's lower number |
| Poor fit leads swamp sales | Keep **one** qualifying question (size, budget range, timing), with ranges and "not sure" |
| Right people, slow replies | Leave the form. Fix the reply time |
| Many fake sends | Add silent protection before adding fields |
| Different kinds of enquiry | First question routes them, and each route has only its own fields |

Send poor fit answers to something useful, such as a price page or a guide, and never to a dead end.

## Step 5. Check the mechanics
```
python scripts/form_fields.py saved-page.html
```

Then test by hand, because the script cannot see wording or layout. These are the ones that lose most people. The full list, with the fault and the fix for each, is in [references/form-checks.md](references/form-checks.md). Go through all of it on a phone, then repeat groups 3, 5 and 7 on a desktop.
- **Labels.** Above the field, always visible. Fault when the hint text is the label.
- **Layout.** One column. Only short linked fields share a row (expiry and code).
- **Keyboards and autofill.** The right keyboard opens, and the phone fills name, email, phone and address in one press.
- **Text size.** At least 16 px in fields. iPhones zoom the page when it is smaller.
- **Optional.** Marked "(optional)" in words. When nearly all are required, mark only the optional ones.
- **When it checks.** On leaving a field, not while typing. Once an error shows, it clears as soon as it is fixed.
- **Errors.** Beside the field, saying how to fix it, not by colour alone. After a failed send, focus goes to the first one and nothing typed is lost.
- **Tolerance.** Try spaces and dashes in the phone, a plus sign in the email, an accent and an apostrophe in the name, a foreign postcode, a trailing space.
- **Button.** Says the result ("Get my quote"). Shows it is working, cannot send twice, and is not greyed out without a reason.
- **Interruptions.** Lose the connection, go back, reload, turn the phone. Note what is lost.
- **Access.** Complete it by keyboard alone. Errors and progress are announced to screen readers. Targets are at least 24 px and ideally about 44.
- **Protection.** A hidden trap field, timing or a silent check first. A puzzle only when those fail.
- **Reassurance.** One true line by the button on what happens with the details and when someone replies.

**Places a quick pass misses.** The error for a taken email, the state after a failed bot check, the date picker for a birth year, the hidden second form in the popup or footer, the confirmation email landing in spam, and the version of the form shown on phones by the page builder.

## Step 6. One page or steps
| Condition | Layout |
|---|---|
| Up to about 5 easy fields | One screen |
| 6 or more, or groups that differ in kind | Steps of 2 to 4 fields |
| Later questions depend on earlier ones | Steps with branching |
| Sensitive questions | Steps, sensitive ones last with a reason |
| People need to gather papers | Steps with save and return, and a list of what is needed shown first |

In steps, start with one easy question about their need and not their email. Show "Step 2 of 4". Back keeps the answers. Contact details entered in a half finished form are stored and followed up only with clear notice and where consent rules allow.

## Step 7. Fix what happens after, and track it
- The thank you message says who will reply, how and by when, and gives one useful next step.
- The confirmation email repeats what was sent.
- Send events for form seen, first field touched, step reached, error by field (never the value typed), send tried, send succeeded.
- Carry the campaign and the page address into the lead record, so quality can be read by source.
- Track qualified leads and sales, not only sends.

## Step 8. Judge the form
| Part | Strong when |
|---|---|
| Every field earns its place | No field fails the three questions |
| Order and layout | Easy first, one column, steps fit the table |
| Labels, types, autofill, keyboards | Script shows no fault and a phone fills it cleanly |
| Errors and tolerance | All tries in step 5 handled, nothing lost |
| Button, reassurance, after sending | True, specific, with a reply time |
| Tracking to qualified lead | Each event arrives, no personal values stored |

Write strong, weak or failing for each part, with the reason. A part that works only with effort is weak. Then say whether to tune by testing, ship the fixes, or rebuild. A form that clears on error, cannot be sent on a phone or loses leads after sending fails, whatever else is good.

## Step 9. Check before handing over
- Each field has a decision and a reason. None says "review".
- The new form is written in full, with labels, help, errors and button.
- Every fault from the form checks has a fix or stands under still open. Lines that need a real send are marked not checked.
- The trade between volume and quality is stated.
- Anything needed by law or safety is still there.
- The lead system still receives every field it requires. Cutting a field that it requires makes sends fail in silence.

After release, with permission, send one test on each device through to the person who replies, check the confirmation email, then compare completion and qualified leads over whole weeks.

## Output
Written parts are short bullets. Fields, mechanics and actions are tables.
1. **Verdict** in three sentences.
2. **Field table.** `# | Field | Required now | Decision | Reason | New position`
3. **Mechanics table.** `Check | Found | Pass or fault | Fix`
4. **The new form, written out.** Label, help text, type and autofill, error wording, button.
5. **After sending.** Thank you text and confirmation email.
6. **Part verdicts**, now and proposed.
7. **Action list**, smallest first, using the methods in the build file. `Priority | Fix | Who | Effort | What it should affect`
8. **Tracking and comparison.** Events, and what to compare for how long.
9. **Still open.**

## Illustration
**Typeform, which shows one question at a time unless the maker groups them.**
- **What can be borrowed.** A single easy opening question lowers the feeling of work, and each answer can choose the next question.
- **What should not be copied blindly.** For a three field contact form, one question per screen adds presses and hides how short the form is. The table in step 6 gives one screen.
- **Lesson.** The layout follows the number and kind of questions, not the look of a known brand.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| The page above the form is weak | `landing-page-optimization` | Start rate and form position |
| The form creates an account | `signup-flow-optimization` | Field table |
| The form takes payment | `checkout-optimization` | Mechanics table |
| Two layouts are both sensible | `ab-test-design` | Qualified lead rate and daily starts |
| Reasons for leaving are unknown | `conversion-research` | The field where people stop |

## Limits
Say whether you used the live form or a description, on which devices, which errors you saw yourself, that nothing was sent unless agreed, and that delivery after sending was not seen unless shown.
