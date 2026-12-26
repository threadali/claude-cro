# Fix methods and audit quirks

Ordered from quickest to largest. Each method says what to change, then how to know it worked.

## Quick (minutes in the page editor)
- **Button label.** Write the sentence "I want to ___" and use the ending. "Get my quote", "See plans". Then press it and confirm the next screen delivers exactly that.
- **Headline mismatch.** Copy the source phrase, add the qualifier that makes it true, and move the old headline into body text. Read ad and headline aloud in one breath. They should sound like one message.
- **Equal weight buttons.** Keep the filled style for the main action, an outline for the second, a text link for the rest. Shrink the view to a thumbnail. One button should remain visible.
- **Phone number.** Link it with `tel:` and the full international number (`tel:+441134960000`). Tap it on a real phone. Log calls, otherwise the fix looks like it did nothing.
- **Risk line.** One true fact beside the button. Take it from the terms, and have the business confirm it.
- **Dead links.** Point them to the real page, or remove the styling that makes text look like a link.
- **Unproved claim.** Replace with the count and source, or delete. "Trusted by thousands" becomes "4.8 from 212 Google reviews" only when that is what the profile shows today.

## Small (hours)
- **Remove exits on a paid page.** Use a page template with logo, phone and legal links only. Keep privacy and terms, which ad platforms and the law may require. Check that the logo link does not become the most pressed exit.
- **Move the ask up.** Put the short form or a button that jumps to it beside the first argument. On phones keep the button in reach while scrolling, and hide it while the form itself is on screen.
- **Proof beside the claim.** Cut the carousel into single quotes and place each one under the claim it supports.
- **Errors.** Beside the field, plain words, value kept, focus moved to the first problem. See `form-optimization`.
- **Image weight.** Serve a size close to the displayed size, set width and height, and delay images below the first screen. Do not delay the main image on the first screen, because that slows the very thing visitors wait for.

- **Interruptions.** Write the order down, legal notice, then nothing until the visitor has read a screen or two, then one offer at most. Set the memory so a closed item stays closed. Retest in a private window and again on a second page.
- **Contradicting facts.** Put one table in front of the owner, fact, every version, every place. After the answer, change all places in one sitting, footer, structured data and map listing included, then search the site for the old value.
- **Vague section headings.** Take the strongest sentence of the section, shorten it and make it the heading. Then check that the headings alone tell the whole case.
- **Thank you message.** Three lines. It worked. Who does what by when. What to do if it is urgent. Send one agreed test and time the reply.

## Medium (days)
- **Section order.** List the visitor's questions, label each section with the one it answers, cut the unlabelled ones, and reorder. See `landing-page-optimization`.
- **Two promises on one page.** Split into two pages, one per promise, sharing the lower sections.
- **Late costs.** Move the fee to the first price shown. This may mean a cart estimate or a delivery table. See `checkout-optimization`.

## Needs a decision by the business
- Showing prices, changing terms, removing a field that sales asked for, removing a menu, dropping an offer. Give the trade in one line on each side and a recommendation.

## Before and after, when a test is not possible
1. Freeze campaigns and budget where you can, and write down what cannot be frozen.
2. Take whole weeks. Four before and four after is a sensible start.
3. Ship the related fixes together and note the date. You learn whether the set worked, not which part.
4. Compare the same weekdays, and last year's same weeks when the trade is seasonal.
5. Use `ab-test-analysis`, which has a before and after script, and call the result a guide and not proof.

## Techniques that find what the eye misses
Paste these in the browser console on the open page. They only read the page. Look at every item they list before reporting it.

What makes the page scroll sideways
```js
[...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > document.documentElement.clientWidth + 1).map(e => e.tagName + '.' + e.className).slice(0, 20)
```

Links and buttons smaller than 24 px in either direction
```js
[...document.querySelectorAll('a,button,input,select,[role=button]')].map(e => [e, e.getBoundingClientRect()]).filter(([e, r]) => r.width > 0 && (r.width < 24 || r.height < 24)).map(([e, r]) => (e.innerText || e.name || e.tagName).trim().slice(0, 40) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height))
```

Everything pinned over the page, such as bars, chat and notices
```js
[...document.querySelectorAll('body *')].filter(e => ['fixed', 'sticky'].includes(getComputedStyle(e).position) && e.offsetHeight > 0).map(e => e.tagName + '#' + e.id + '.' + e.className + ' ' + e.offsetHeight + 'px')
```

Text that is on the page and hidden from view
```js
[...document.querySelectorAll('p,li,td,h2,h3,h4')].filter(e => e.textContent.trim() && (!e.offsetParent || e.closest('details:not([open])'))).map(e => e.textContent.trim().slice(0, 100))
```

- The small target list includes links inside sentences, which WCAG 2.2 excuses. It also excuses small targets with enough space around them. Report only the ones that stand alone and crowd a neighbour.
- The hidden text list also returns text inside pinned blocks. It is a reading list, not a fault list.
- Chat and forms from outside tools often sit in a frame, which these lines cannot see into. Check those by hand.
- To see the page as a slow phone does, open the browser's developer tools, choose a phone in the device bar and a slow network in the network panel, turn the cache off and reload.
- To test refusing cookies, use a new private window each time, because the choice is remembered.

## Quirks that spoil audits
- **You are not a new visitor.** A logged in or returning browser hides popups, prices and cookie notices. Use a private window, and a second one for the return visit.
- **A resized desktop window is not a phone.** It has no touch, no phone keyboard and no browser bars. A full height section can be cut off by the address bar on a phone. Confirm key findings on a real device or say you did not.
- **The phone keyboard covers half the screen.** A sticky button or a field hint under it is invisible at the moment it matters.
- **Pages differ by place.** Currency, stock, consent notice and even headline can change. Record the country you looked from.
- **You may be inside a test.** If the page changes between two private windows, an experiment is probably running. Ask, and audit each version by name.
- **Saved source is not the rendered page.** Pages built by JavaScript look empty in the source. Save from the browser after it finishes loading.
- **Heatmaps blend layouts.** A map that merges phone and desktop, or two versions of a page, shows attention nobody paid.
- **Consent changes the count.** Visitors who refuse tracking may be missing from analytics, so compare conversions with the order or lead system before calling the rate low.
- **Bounce rate has two meanings.** In Google Analytics 4 it is the share of sessions that were not engaged, which differs from the older single page meaning. Never compare across the two.
