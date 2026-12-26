# Setup guide

## Build checks
- **Close.** Visible from the first moment, at least 24 px and ideally about 44, good contrast. Escape and a press outside also close it.
- **Focus.** On opening, focus moves inside. Tab stays inside while it is open. On closing, focus returns to where it was.
- **Name.** It is announced as a dialog with its headline. In code, `role="dialog"`, `aria-modal="true"` and a label, or the `dialog` element.
- **Page behind** does not scroll on a phone, and is where it was after closing.
- **Field.** `type="email"`, `autocomplete="email"`, 16 px text or larger, a real label.
- **Keyboard open on a phone.** The field and button are still in view.
- **Order.** Cookie notice first, then nothing for a while. Chat is hidden while the popup is open.
- **Weight.** It loads after the page, and does not move the content. A bar reserves its space.
- **Motion.** Small, and none for people who ask their device for less.
- **Failure.** If the tool is slow or blocked, the page works and nothing is half drawn.

## Wording by goal
Blanks are for confirmed facts.

**First order**
> 10% off your first order
> We will send the code now, and about [two] emails a month. Stop any time.
> [email] · Send my code · No thanks

**No discount**
> New arrivals, a day early
> One email when they land. Nothing else.
> [email] · Tell me first · No thanks

**Guide**
> Keep this as a checklist
> The [number] steps on one page, sent to your inbox.
> [email] · Send the checklist · No thanks

**Leaving a cart**
> Before you go, what stopped you?
> Delivery cost / Not sure of size / Just looking / Something else
> Send · Close

**Service page**
> Questions about [service]?
> [Name] answers within [time] on working days.
> Ask [Name] · Not now

**Delivery level, in the cart**
> Add [amount] more for free delivery

## After the yes
- Say thank you in the same box, with the code shown and a copy button.
- Apply the code to the cart if the shop allows it.
- The first message arrives within a minute with what was promised, and nothing else to sell above it.
- If your country or list quality calls for a confirmed sign up, say "Check your inbox and press confirm", and still show what they need next.
- Offer the way to stop in each message.

## Running a held back group
1. Decide who could see it. Audience, pages and trigger.
2. When someone meets the trigger, put them at random in "shown" or "held back", and remember it. Held back visitors are counted at the same moment, though they see nothing.
3. Compare all of the shown with all of the held back.
4. Use whole weeks, at least two, and the size worked out in `ab-test-design`. An uneven split needs more visitors in total.
5. Do not compare people who signed up with people who did not. Those who sign up were keener from the start.

**Sum with sample figures.** Of 10,000 eligible visitors, 8,000 are shown and bring 2.10 each after discounts. 2,000 are held back and bring 2.16 each. The popup collected 700 emails, and there is no sign that it earned anything yet. Check the range with `ab-test-analysis` before switching it off.

## Tool quirks
- **Tools credit any order after a view** within some days. That number includes buyers who closed it.
- **Memory by cookie.** Safari may forget after seven days for cookies set by script, and private windows forget at once. "Never again" is best tied to the email or account.
- **Two tools at once.** The email tool, review tool and shop theme may each have a popup. List all scripts before adding one.
- **Leaving on a phone.** There is no mouse, so tools guess. Some take over the back button. Do not use that, since it traps people.
- **Codes shared online.** One public code soon sits on coupon sites. Single use codes avoid that, though the shop must support them.
- **Fake sign ups** come through open forms. A silent check, plus a confirmed sign up, keeps the list healthy.
- **Caching** can show or hide it for the wrong people. Decide in the browser, not in the cached page.
- **Links from your own email.** Add a rule for that source, or subscribers get asked to subscribe.

## Order of the work
1. **Today, in the tool.** Switch off anything on arrival, on checkout or past its date, after asking its owner. Set the close to show at once. Change the no to "No thanks".
2. **An hour.** Set exclusions, memory after a no, and one interruption a visit across all tools. Write the two or three versions.
3. **A day.** Build the phone version, the message after the yes and the first email. Walk every line of [popup-checks.md](popup-checks.md).
4. **Two weeks or more.** Run with the held back group for the planned time, then read it once.
5. **Needs a yes.** A discount, a reward for answering, a new tool, anything that adds people to a list.

## Can the held back group answer the question?
Work it out before launch, as small shops often cannot.
- Take the order rate of eligible visitors and the smallest change worth knowing. Run the size script from `ab-test-design`, then multiply the total by 1.56 for an 80 and 20 split, or by 2.78 for 90 and 10.
- **Sample figures.** At 4.5 percent and a 10 percent change, an equal split needs 69,794 eligible visitors in total. An 80 and 20 split needs about 109,000.
- When that takes longer than about eight weeks, do one of three things. Hold back half for a shorter time, aim only to catch a large change and say so, or judge by the cost of the discount and the quality of the contacts and state that the effect on sales is unknown.
