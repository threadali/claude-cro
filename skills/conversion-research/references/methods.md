# Research methods in detail

## Which method answers what
| Method | Answers | Useful from | Weak spot |
|---|---|---|---|
| Funnel counts | Where people leave | Any traffic | Never says why |
| Segment comparison | Who has the problem | About 100 conversions per group | Groups differ in intent |
| Recordings | What they did before leaving | 20 to 30 sessions at the leaking step | Thoughts are invisible |
| Click and scroll maps | What gets attention and what is never seen | A few thousand views of one layout | Attention is not intent |
| On page question | What stopped them, in their words | 50 answers | Only talkative people answer |
| Post purchase survey | What nearly stopped the ones who bought | 30 answers | Silent about those who left |
| Interviews | The story from first need to purchase | 5 people per customer type | Memory tidies the story |
| Review and ticket mining | Doubts, wishes, wording | 50 items | Extremes write most |
| Task based user test | Where a stranger gets stuck | 5 people per round | Testers are more patient than buyers |

Samples are working starting points. Keep going while new things appear, stop when they do not.

## Recording coding sheet
One row per session. `Session | Device and browser | Source | Last step | Behaviour codes | Field or element | What happened, in plain words`

| Code | What you see | What it often points to | Check it by |
|---|---|---|---|
| RAGE | Several fast taps on one spot | A dead or slow control | Pressing it yourself on that device |
| DEAD | Tap on something that is not a link | It looks like a link, or an expected detail is missing | Asking what they hoped to open |
| LOOP | Up and down between two sections | Comparing facts that sit apart | Putting both facts together |
| STALL | Ten seconds or more on one field | Unclear question or unwillingness | Reading its label and help text |
| ERR | An error, then another try | Rule or wording fault | Entering the same kind of value |
| BACK | Returning to an earlier page from the form or cart | An unanswered question | Noting which page they reopen |
| COPY | Selecting a product name or price | Comparing elsewhere | Checking what rivals show for it |
| COVER | A bar, chat or keyboard over the action | Layout fault | Repeating at that screen size |
| EXIT | Leaves at once on seeing a total or a request | Surprise | Checking when that fact is first shown |

## Click and scroll maps
- Separate phone, tablet and desktop. Never read a merged map.
- Take one page version. If the page changed in the period, start after the change.
- On a scroll map find the depth half of visitors reach, and check whether the main argument, proof and first action sit above it.
- On a click map look for presses on plain text and pictures, important links with none, and exits that beat the goal.
- Bright spots at the top are normal. Everyone passes there.

## On page question
- One open question, a text box, no email field.
- Trigger at the leaking step after a pause, or when the visitor turns to leave. Never on arrival, and never over a payment form.
- Good. "What is stopping you from going ahead today?" "What is missing or unclear on this page?" "What did you come here to do?"
- Poor. "Is our price too high?" leads. "Do you like the page?" asks for politeness. "Would you buy if we offered 10% off?" asks people to predict.
- Read every answer, group by meaning, then count people per group. Keep an "other" group and do not force answers in.
- Remove answers holding personal data from any shared file.

## Post purchase survey
Ask on the confirmation page or in the first email while memory is fresh. Two or three questions.
1. What nearly stopped you from buying?
2. What else did you consider, and why did you pick us?
3. What did you want to be able to do that you could not do before?

## Interviews, about 30 minutes
Choose people who bought in the last month or two. Include one who nearly did not, and one who chose a rival when you can.
1. What was going on when you first thought about this?
2. What had you tried before?
3. Where did you look, and what did you type or ask?
4. What made you doubt it? What settled the doubt?
5. Who else had a say?
6. What happened on the day you paid?
7. What do you do now that you did not do before?

Ask "tell me more" and then wait. Ask about real events only. Record with permission, note exact phrases, and pull a problem from an interview only when it cost the person time, money or confidence.

## Task based user test
- Five people from the target group who do not know the site, on their own phone.
- Give a goal, not directions. "You need a plumber this evening. Use this page to sort it out." Never name the button.
- Ask them to speak as they go. Do not help until they give up.
- Record finished or not, time, wrong turns, and the exact words at each stop.
- Fix what three or more people hit, then run five new people.

## Quirks worth knowing
- **Google Analytics 4 funnels** can be open (people may enter at any step) or closed (they must start at the first). The two give different numbers. Say which you used.
- **Analytics hides small groups.** GA4 can withhold rows when user counts are low and demographic data is switched on, so splits may not add up to the total.
- **Recording tools sample.** Check the share of sessions captured before saying "nobody did this".
- **Recordings rebuild the page.** Pictures, fonts or embedded payment fields can look broken in playback and be fine in life. Reproduce before reporting.
- **Payment frames are blank.** Hosted card fields sit in a separate frame, so typing there is not recorded. Use the payment provider's decline and error report.
- **Thank you pages get reloaded.** Count unique orders, not views.
- **Safari shortens memory.** Cookies set by script can be limited to seven days, so a returning buyer may be counted as new.
