# Test setup and quality checks

## Variant brief
```
Test name and page address
Audience            who enters, and the exact moment they are counted
Problem             one line, with the evidence
What changes        element, current wording or state, new wording or state
What must not change  price, terms, tracking, load order, legal text
Phone behaviour     at about 390 px, with the keyboard open and the cookie notice showing
States to design    loading, empty, error, sold out, long names, second language
Links               design, preview of each version
Owner and end date
```

## Launch checks
**Assignment**
- Split by person and remembered on return. Open each version, close the browser, come back.
- The split matches the plan. After the first day compare counts. With tiny counts wait, do not judge.
- A logged in person keeps the same version on another device, or the plan accepts that they may not.
- Staff, monitoring and known bots are left out.
- Entry is counted at the moment the versions differ, in the same way for both.

**Display**
- Top phones and browsers from the site's own list, both versions, by hand.
- No flash of the original. If the tool hides the page while it decides, note for how long, and what happens if the tool fails to load.
- Same images sizes and script weight. If the variant is heavier, record both load times.
- Links, back button, reload, and a shared link all work in both.
- Checked with a screen reader and keyboard when the change adds a control or a dialog.

**Counting**
- One test conversion per version reaches the testing tool, analytics and the order or lead system.
- Reloading the thank you page does not add a second conversion.
- Consent refusal is treated the same in both versions.
- Guardrails are being recorded from day one. They cannot be recovered later.

**Calendar**
- No sale, holiday, price change, new campaign or redesign starts or ends inside the run. If one must, both start and end inside or outside it, and the plan says so.
- No other test on the same people and the same metric.

## While it runs
- Day one and two, check only the split, errors and that both versions convert at all.
- Weekly, check guardrails for harm. Do not discuss the primary result.
- Write every incident in the log with its time. Outage, campaign, stock out, tool change.

## After it ends
- Remove the losing version and the test code. Old test scripts slow pages and clash with new ones.
- Rebuild the winner properly in the site. Check it once more after the tool is switched off.

## Search engines and tests
Google's published guidance on website testing asks for four things. Do not show Googlebot something different from visitors, use `rel="canonical"` when versions have separate addresses, use a temporary 302 redirect and not a permanent one, and run the test no longer than needed.

## Quirks
- **Safari can forget visitors.** Cookies set by script may last only seven days, so a returning person may be put in the other group. Prefer a server set identifier for long tests.
- **Redirect tests start behind.** The redirected version loads later. Send both groups through a redirect or build both on one address.
- **Consent tools can skew the split.** If the test loads only after consent, only people who accept are tested. Say so.
- **Cached pages can serve one version to everyone** in an area. Check from more than one network.
- **Uneven splits cost traffic.** A 90 and 10 split needs far more visitors in total than 50 and 50. Use it only to limit risk.
- **Changing the split mid test mixes weeks with groups** and can reverse the result. Start a new test.
- **Price tests are delicate.** Different prices for the same thing at the same time can damage trust and may be regulated. Test how the price is shown, or test by region and period with advice.
