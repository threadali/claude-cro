---
name: product-page-optimization
description: Make an ecommerce product page sell, with checks on the images, title, price, buy box, variant pickers, delivery and returns information, reviews, description and cross sells, and a ranked change list. Use when asked for product page optimization, product page CRO, PDP optimization, why people view products and do not add to cart, a low add to cart rate, product description or product image advice for conversion, Shopify product page fixes, or how to increase online store sales from the same traffic.
metadata:
  version: 1.1.0
---

# Product page optimization

A shopper on a product page cannot pick the item up. The page has to do that work with pictures, facts and other buyers' words, then make adding to the cart the easy next move. This skill checks each part of the page and returns the changes in order of value.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/part-checks.md](references/part-checks.md) holds every check for each part with its fault and fix, how to rewrite a description, and store quirks. Open it at step 4.
- [references/cases-and-fixes.md](references/cases-and-fixes.md) holds extra checks for each kind of product, the fix methods from smallest to largest, which products to fix first, a shot list and one finding written up. Open it at steps 4 and 7.

## Ground rules
- **Done without asking.** Reading the page, opening every tab, choosing every option, adding to cart and removing it, reading reviews.
- **Asked first.** Any change to price, stock, delivery or returns terms. Editing the shared template. Asking customers for photos.
- **Never done.**
  - Inventing a size, material, certificate, review or saving.
  - Hiding, deleting or rewording real reviews.
  - Stock, viewer or timer messages that are not true for everyone.
  - Copying a rival's words or pictures.
  - Health, safety or environmental claims without proof held by the business.
  - Promising a sales lift.

## Where facts come from
1. The product itself, its label, box and maker's data sheet.
2. The store's product record. Price, stock, sizes, weights.
3. Delivery and returns terms.
4. Buyer reviews, questions and return reasons.
5. The maker's or a rival's page, only to see what shoppers expect to find.

Compare the same fact wherever it appears. Title, short text, specification, picture text, size guide, reviews, delivery page. When two disagree, quote both with their place and ask. A wrong size is worse than a missing one.

## Step 1. Restate the job and pick the case
Restate in four lines. The product, price and kind of purchase, where visitors come from, the numbers by device (views, add to cart, orders, returns with reasons), and what the template lets you change.

| Case | The deciding doubt | Must show |
|---|---|---|
| Clothing, shoes | Will it fit and look right | Size guide with body and garment sizes, model's height and size, fabric close up, buyer fit notes |
| Furniture, large items | Will it go in my room | Size drawing, scale in a room, delivery to room or door, assembly |
| Electronics | Will it work with mine | Compatibility list, ports, what is in the box, guarantee |
| Beauty, food, supplements | Is it safe and does it suit me | Full ingredients, amounts, allergens, how to use, dates |
| Tools, parts, trade | Is it the right one | Part numbers, fit list, tolerances, data sheet, bulk price |
| Gift | Will it arrive and look good | Date, gift wrap, message, easy exchange |
| Repeat purchase | Can I do this fast | Pack sizes, unit price, reorder, honest subscription terms |
| High price or new kind | Is it worth it | Comparison, demo, guarantee, person to ask |

**Ask only when the answer changes the work.** Default in brackets.
- Do many products share this template? (Yes. Mark each fix as template or single product.)
- What are the top return reasons? (Read low reviews instead, and say so.)

## Step 2. Compare the numbers
| Pattern | Likely cause | Start with |
|---|---|---|
| Views fine, add to cart far below similar products in this store | A missing answer on this page | The five questions |
| Every product low | Template, price or traffic | Buy box, delivery cost |
| Phones low, desktop fine | Button far down, picker hard to use, slow pictures | Phone walk |
| Add to cart fine, orders low | Surprise in the cart | `checkout-optimization` |
| Orders fine, returns high | The page misleads or leaves out | Return reasons |
| Ads low, category pages fine | Wrong item, price or variant shown on landing | Ad against page |

Compare with similar products in the same store and price range. Do not use an outside average as the target. Under about 100 add to carts in the period, call the rate unsteady.

## Step 3. Ask the five shopper questions
On a phone at about 390 px, note where each is answered and how many screens down.

| Question | Answered well when |
|---|---|
| What is it | Title and first picture say it with no reading below |
| Will it fit or suit me | The case's deciding doubt is met before the button, or one press away |
| What will it cost in total | Price plus delivery cost, or the free delivery level |
| When will I get it | A date or range, for the visitor's place |
| What if I do not like it | Days, who pays the return, in one line |

Each is **by the button**, **on the page but far**, **on another page** or **not answered**. Every one that is not by the button is a finding.

## Step 4. Check each part
Use [references/part-checks.md](references/part-checks.md), then the block for the kind of product in [references/cases-and-fixes.md](references/cases-and-fixes.md), and judge each part as you go. With a saved page, `../cro-audit/scripts/page_facts.py` counts pictures without alt text, dead links and how many words come before the price. If that skill is not installed, write `skipped: page counts (cro-audit not installed)`.

| Part | Strong when |
|---|---|
| Pictures and video | Angles, scale, in use, deciding detail, zoom works on phones, every variant shown |
| Title and price | Shopper's words with key attribute, honest price, unit price where expected |
| Variants and buy box | Choices clear, sold out marked, one strong button within reach |
| Delivery and returns | Cost, date and returns beside the button |
| Reviews | Score with count near the title, spread, buyer photos, replies |
| Description and facts | Benefit first, facts in a list or table, no contradictions |
| Help with choosing | Guide, comparison, real questions |
| Cross sells and out of stock | Relevant, below the button, a next step when sold out |

Write strong, weak or failing for each part, with the reason. Present but far away is weak. Then say whether to test, ship fixes, or start with the template. A wrong fact about size, safety, contents or price, or a button that fails on phones, means the page is not ready, whatever else is good.

**Places a quick pass misses.** Text inside pictures, the second and later gallery images on a phone, what the page shows before any variant is chosen, price and picture after each variant, folded tabs, the review filter for low scores, unanswered questions, the sold out variant, the page in another currency, and the description fed to shopping ads.

## Step 5. Read reviews and return reasons
- Read every review when there are fewer than about 100. Otherwise read all under four stars and the newest 50.
- Tag each doubt or surprise. Size, colour, material, noise, assembly, delivery, use not expected.
- Each tag that several people share, usually three or more, becomes a line on the page near the matching fact. For safety or a wrong fact, one is enough to check it.

| Return or complaint | What the page is missing |
|---|---|
| "Smaller than expected" | Scale picture, sizes in the first facts |
| "Did not fit" | A guide that starts from the body, not from S, M, L. Buyer fit notes |
| "Colour is different" | Daylight photo, neutral name beside the fancy one |
| "Does not work with my..." | Compatibility check before the button |
| "Arrived late" | An honest date. The page is not the only fix |
| "Poor quality" | Close ups and plain material facts. Tell the business, as wording will not solve it |

## Step 6. Compare with three alternatives
Take the three products a shopper would most likely open next. List the facts and pictures each gives that this page does not, and the reverse. Use it to find gaps. Never copy, and say the date you looked.

## Step 7. Write the changes
1. Missing answers by the button
2. Wrong or contradicting facts
3. Buy box and variant faults
4. Pictures, written as a shot list
5. Reviews position and replies
6. Title and description, as options
7. Everything lower down

Rewrite the title and the opening of the description in two or three versions, using only confirmed facts, with a blank for each missing one. The method is in the part checks file. The way to make each other change is in [references/cases-and-fixes.md](references/cases-and-fixes.md), with the shot list to hand to whoever takes the pictures.

## Step 8. Check before handing over
- All five questions can be answered without leaving the first two phone screens, once the changes are made.
- Each fact in the new copy has a source.
- Each change says template or single product, and who makes it.
- Every variant was chosen at least once, and the lines that could not be checked are named.
- Facts are in text as well as in pictures, for search, shopping feeds and screen readers.
- Structured data, feed, page and cart will all show the same price, stock and rating.

After release, choose every variant on a phone, add to cart, check the price carried through, and check two other products when the template changed.

## Output
Written parts are short bullets. Questions, parts and changes are tables.
1. **Verdict** in three sentences.
2. **Five questions.** `Question | Where answered now | Verdict | Fix`
3. **Parts table.** `Part | Found, with quote | Verdict | Fix`
4. **Fact conflicts.** `Fact | Place and value | Other place and value | Who confirms`
5. **Ranked changes.** `# | Change | Reason | Impact | Effort | Template or single | Who`
6. **Shot list** for pictures.
7. **Title and description options.**
8. **What to measure.** Add to cart and orders per view by device, and return reasons after the change.
9. **Still open.**

## Illustration
**IKEA, widely known for showing products inside furnished rooms and publishing exact sizes.**
- **The doubt.** "Will it fit, and will it look right in a home."
- **How the two parts work together.** The room picture gives scale and style. The size drawing settles it with numbers. Either alone leaves half the doubt.
- **For a small shop.** One phone photo of the shelf beside a door or chair, plus a simple drawing with three sizes, does the same work.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| Shoppers add and then leave | `checkout-optimization` | Delivery and returns wording |
| Few or no reviews | `trust-signals` | The claims and doubts found |
| Timers, stock lines or "was" prices | `dark-pattern-check` | Exact wording |
| Template change with enough traffic | `ab-test-design` | Orders per view and daily views |
| Cause still unknown | `conversion-research` | Numbers by device and source |

## Limits
Say whether you saw the live page, on which widths, which variants you opened, whether return reasons and reviews were supplied, that pictures were judged by eye, and which product facts still need the business to confirm.
