# Field guide

## Common fields, usual decision and settings
| Field | Usual decision | Type and settings | Notes |
|---|---|---|---|
| Full name | Keep as one field | `type="text" autocomplete="name"` | Split only when the two parts are used apart. No minimum length, accept any letters |
| First and last name | Merge, or keep for legal or travel use | `given-name`, `family-name` | Some people have one name. Do not force both |
| Email | Keep | `type="email" autocomplete="email"` | Suggest a fix for `gmial.com`, do not block it |
| Confirm email | Cut | | Show the address back after sending |
| Work email | Keep only for B2B | same as email | Say why. Blocking free addresses turns away small firms |
| Phone | Optional unless you call | `type="tel" autocomplete="tel"` | Accept spaces, dashes, brackets, plus. Format it yourself afterwards |
| Company | Keep for B2B | `autocomplete="organization"` | |
| Job title | Ask later | `autocomplete="organization-title"` | Titles vary. A short role list is more useful |
| Company size | Keep when it sorts leads | Radio or list, 4 to 6 ranges | Ranges match how you sell |
| Budget | Optional, ranges, "not sure" | Radio or list | Asked cold it scares people. Say how it helps |
| Country | Preselect from a sensible guess, editable | `autocomplete="country-name"` | Needed for law, delivery or routing, otherwise cut |
| Address | Lookup, with "enter by hand" | `street-address` or `address-line1`, `address-level2`, `postal-code` | Ask postcode only when that is enough |
| Date | Three boxes for birth, a calendar for near dates | `inputmode="numeric"`, `autocomplete="bday"` for birth | Show the order, as 03/04 differs by country |
| Message | Optional, 3 to 5 lines tall | `textarea` | Prompt with a question, not "Message" |
| How did you hear about us | After sending, optional | Short text or list | |
| File upload | Later or optional | `accept`, size limit stated | Allow photo from the phone |
| Marketing consent | Separate, unticked | Checkbox | Say what, how often, how to stop |

Use numbers as text with `inputmode="numeric"` for codes, cards and postcodes made of digits. `type="number"` is for amounts.

## Error wording
Say what is wrong and what to do. No blame, no "invalid".

| Case | Poor | Better |
|---|---|---|
| Empty | "This field is required" | "Enter your email so we can reply" |
| Email shape | "Invalid email" | "Check the email. It needs an @, like name@example.com" |
| Phone | "Wrong format" | "Enter a phone number with area code" |
| Date in the past | "Invalid date" | "Choose a date from tomorrow onwards" |
| Postcode not served | "Error" | "We do not cover LS29 yet. Leave your email and we will tell you when we do" |
| File too large | "Upload failed" | "That file is 14 MB. The limit is 10 MB" |
| Server fault | "Something went wrong" | "We could not send this. Your answers are still here. Try again, or call [number]" |
| Email already known | "Email exists" | "You already have an account. Sign in, and we will keep what you entered" |

Do not reveal that an address is registered where that itself is private, such as health or dating. Send an email instead.

## Order that usually works
1. The need. What, when, where
2. Details that change the answer
3. How to reach you
4. Anything sensitive, with its reason
5. Consent choices, then the button

## Build quirks
- **iPhone zoom.** Text under 16 px in a field makes Safari zoom in and leaves the page shifted.
- **Autofill can skip your scripts.** Values filled by the browser may not fire the event your check listens for, so the button stays inactive. Check again on send.
- **`autocomplete="off"` is often ignored** by browsers, and where it works it only makes people type more.
- **Placeholder text fades on focus** and is often too pale to read. Put hints below the label.
- **Floating labels** can overlap autofilled text. Test with a filled profile.
- **Disabled send buttons** give no reason. Leave the button active and show what is missing.
- **Hidden steps with required fields** can block sending without any visible message, because the browser cannot focus them.
- **Trap fields** must be hidden from screen readers and autofill, or real people get treated as bots. Use an odd name, `tabindex="-1"` and `aria-hidden="true"`.
- **Frames.** A form from an outside tool sits in its own frame, so page analytics cannot see inside it. Use that tool's own events or messages to the page.
- **Google Analytics 4** can record form starts and sends by itself with enhanced measurement, with the start counted once in a session. Send one test through your own form to see what it counts, and check the total against real leads.
- **Email delivery.** Send from your own domain with the visitor in the reply to field. Sending "from" the visitor's address often ends in spam.
