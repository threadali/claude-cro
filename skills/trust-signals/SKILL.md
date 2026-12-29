---
name: trust-signals
description: Add the proof that makes a visitor believe a page, with an inventory of every claim and what backs it, the right kind of proof for each doubt, where to place testimonials, reviews, case numbers, guarantees and payment or security marks, and a check that every piece is real. Use when asked about trust signals, social proof, testimonials, customer reviews on a page, trust badges, guarantees, why visitors do not trust a site, how a new brand can look credible, or how to build trust on a landing page, product page or checkout.
metadata:
  version: 1.1.0
---

# Trust signals

Visitors arrive with doubts. Each doubt needs its own kind of proof, placed at the moment the doubt appears. This skill lists the claims a page makes, finds the ones nobody has backed up, and says what proof to add and where.

**Source.** Written from established CRO practice. Made by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

**Files in this skill**
- [references/proof-guide.md](references/proof-guide.md) holds the standard for each kind of proof, how to collect it with ready questions and messages, and proof for a business with none. Open it at steps 4 and 6.
- [references/proof-checks.md](references/proof-checks.md) holds every check on scores, quotes, results, logos, badges, numbers, guarantees and signs of a real business, each with its fault and fix, and a block for each kind of business. Open it at step 2, and judge the page from it in step 5.
- `scripts/claim_finder.py` lists the sentences in a saved page that make a claim.

## Ground rules
- **Done without asking.** Reading the page and public profiles, listing claims, drafting requests to customers.
- **Asked first.** Contacting customers, publishing a name, photo or logo, offering a reward for reviews, removing a claim the owner cares about.
- **Never done.**
  - Writing, buying, swapping or improving a review. Shortening is allowed only when the meaning stays, with the full text linked.
  - Hiding or filtering out low ratings, or asking only happy customers for public reviews.
  - Showing a badge, certificate, logo or press name the business cannot prove.
  - Using a stock photo or generated face as a customer or team member.
  - Turning 46 orders into "thousands".

## Where facts come from
1. The place the proof lives. Review profile, register, certificate body, signed case.
2. The business's own records, such as order counts, with the date.
3. Written permission from the customer.
4. The page's current text, which is the thing being checked and never the proof.

The owner's general word can back what the product does. It cannot back a result, or a health, safety, legal or rival claim, and an official source beats it.

Open each one yourself and note the date. When the page says 4.9 and the profile says 4.6, quote both and use the live one. When the business gives two different customer counts, ask which system it came from and use neither until then.

## Step 1. Restate the job and pick the case
Restate in four lines. The page and its ask, what the visitor risks (money, time, data, looking foolish at work), the proof that really exists, and how well known the brand is to these visitors.

| Case | Main fear | Strongest proof |
|---|---|---|
| New online shop | It is a scam, or returns are a pain | Returns terms, real contact, real photos, payment by known methods |
| Local trade | Bad work, surprise bill, no show | Reviews from the area, licence, insurance, named people, price before work |
| B2B software | Failed roll out, blame | Case with a similar company, security papers, named contact, trial |
| Professional or health service | Wrong advice | Checkable qualifications, register link, plain process |
| Coach, course, agency | Big promise, little result | Dated work, honest range of results, a sample, clear refund terms |
| High price item | Regret | Long trial, guarantee, detailed reviews, chance to see it |
| Charity | Where the money goes | Registration, accounts, named projects |
| Marketplace | The other person | Verification, protection terms, two way reviews |

**Ask only when the answer changes the work.** Default in brackets.
- Which proof can you show me? (Use only what is public.)
- Do you have written permission for these names and logos? (No, so mark each "permission needed".)

## Step 2. List every claim
```
python scripts/claim_finder.py saved-page.html
```
Read each sentence in place, then add what the script cannot see.

**Places a quick pass misses.** Badges and seals, text inside pictures and video, customer logos, "as seen in" strips, star icons with no source, counters, the page title and description, the footer, button side notes, alt text, structured data ratings, and the checkout.

Take each piece of proof on the page through its group in [references/proof-checks.md](references/proof-checks.md). Then mark each claim.

| Status | Condition | Action |
|---|---|---|
| **Backed here** | Proof sits in the same screen and opens | Keep |
| **Backed elsewhere** | Proof exists on another page or profile | Bring it beside the claim |
| **Backed but old** | Over about a year old, or numbers have moved | Update and date it |
| **Can be made true** | Too big for the facts | Shrink to what is true |
| **Not backed** | Nobody can show it | Remove, or collect proof first |
| **Regulated** | Health, money, safety, environment, comparison with a named rival | Hold until proof and advice are in hand |

**Making a claim true.**

| Said | Known | Say |
|---|---|---|
| "Trusted by thousands" | 46 orders | "46 orders since March" or cut it |
| "The best sleep of your life" | 100 night trial | "Try it for 100 nights. Send it back free" |
| "Fast delivery" | Dispatch log | "Sent the same day when you order by 2 pm" |
| "Secure checkout" | Known payment provider | "Paid through [provider]. We never see your card number" |

The right column is written only from facts the business confirmed.

## Step 3. List the doubts in order
Take them from reviews, support, sales calls and the word bank of `conversion-research`. With none, use the table and mark it "assumed".

| Doubt | Proof that answers it | Where it goes |
|---|---|---|
| Is this a real business | Address, phone, named team, registration | Footer, contact, checkout |
| Does it work | Result with start, end and time. Demo. Test | Beside the main claim |
| For someone like me | Customer of the same kind, with role and place | Near the offer for that group |
| What do others say when you are not choosing | Outside score with count and link | First screen or by the button |
| Do you know what you are doing | Qualification with register, published work | Beside expert claims |
| Is my payment safe | Known methods, one true line | Beside the card fields only |
| Is my data safe | What is kept, why, who sees it | Beside the form |
| What if it goes wrong | Guarantee, returns, cancel, hours of support | Beside price and button |
| Will you still be here | Years trading, steady updates, named owner | About, B2B pages |

## Step 4. Choose and place the proof
- One piece for each doubt, the strongest first. Three good pieces beat thirty.
- Put it in the same screen as the claim or ask. A carousel at the bottom answers nobody.
- Choose a customer near to the visitor over a famous one far from them.
- Check it against the standard for its kind in [references/proof-guide.md](references/proof-guide.md).
- On a phone, make sure the proof shows before or with the button.
- Do not add payment badges to a page that takes no payment. It raises the thought of risk with nothing to settle it.

When proof is mixed, choose this way.

| Situation | Do |
|---|---|
| Few reviews, one poor | Show all with the count. Reply to the poor one with what changed |
| Score lower than rivals | Lead with the guarantee and detailed reviews. Link the score, do not hide it |
| Great result, customer wants no name | "A dental clinic in Leeds", with proof on file, and say the name is withheld |
| Reviews only for another product | Say so, or do not use |
| A review with a reward | Keep it and label it |
| Large logo, tiny project | Say what was done for them |

## Step 5. Judge the page
| Part | Strong when |
|---|---|
| Claims backed | Every claim is "backed here", or removed |
| Doubts answered | Each main doubt has matching proof |
| Placement | Proof is in the same screen as claim or ask, on a phone too |
| Quality of proof | Names, numbers, dates and sources that open |
| Real business | People, address or area, phone and terms are easy to find |
| Freshness | Dated within about a year |

Write strong, weak or failing for each part, with the reason, and give the count of claims backed out of claims made. Then say whether the page is sound, needs placement and gaps fixed, or needs proof collected before more traffic is bought. An unbacked claim beside the ask weighs more than several in the footer. Any invented, bought or filtered proof, or a badge not held, means the page fails until it is gone, whatever else is good.

## Step 6. Plan how to collect what is missing
For each gap give who to ask, when, how, and the words. The reference has the messages.
- Ask every customer in the same way, not only happy ones, at the moment they have used the thing.
- Send them to a profile you do not control as well as to your own page.
- Ask for a detail, not for praise.
- Get written permission that covers name, photo, company and places of use, and a way to withdraw.
- Set a number that suits sales, such as one case story a quarter, and an owner.

## Step 7. Check before handing over
- Every fault from the proof checks has a fix or stands under still open.
- Every claim has a status, and none is left "not backed" on the new page.
- Every proof item was opened on a stated date, or is marked "supplied, not checked".
- Placeholders read "needs real proof" and are listed.
- Permissions are listed as held or needed.
- Star ratings in structured data match visible, real reviews of that item.

After it goes live, open each link, compare score and count with the profile, and set a date to refresh them.

## Output
Written parts are short bullets. Claims, faults, doubts and collection are tables.
1. **Verdict** in three sentences, with claims backed out of claims made.
2. **Claim table.** `# | Claim, quoted | Where | Status | Proof | Action`
3. **Doubt table.** `Doubt | Evidence it exists | Proof chosen | Where | Real or needed`
4. **Faults in the proof shown now**, in the order of group 10 of the checks. `Proof | Where | Fault | Source opened, with date | Fix`
5. **Rewritten blocks**, with placeholders where proof is missing.
6. **Part verdicts.**
7. **Collection plan.** `Gap | Who to ask | When | Message | Owner`
8. **Before going live.** Permissions, checks, regulated claims for advice.
9. **Still open.** Sentences only the business can confirm go in one short list, `Sentence | Why | What we found | Answer`. No such sentence, no list.

## Illustration
**Zappos, a shoe shop whose returns page promises free returns in the United States within 60 days** (read 26 December 2026).
- **The doubt.** "Shoes bought online may not fit."
- **Why this proof fits.** It takes the risk away from the shopper, which no testimonial can do. It answers the exact fear at the moment of choosing a size.
- **For a small shop.** The same shape at a size it can afford, such as 30 days with a printed label in the box, stated beside the size picker. It must be honoured, or the reviews will soon say otherwise.

## Hand-offs
| When | Run next | Give it |
|---|---|---|
| Fake or filtered proof was found | `dark-pattern-check` | The items and countries |
| Page order needs work | `landing-page-optimization` | Doubt table |
| Doubts are guesses | `conversion-research` | The questions to ask |
| Product reviews need work | `product-page-optimization` | Tags from reviews |

## Limits
Say which proof you opened and when, which was only supplied, which is a placeholder, that permissions were not verified, and that review and endorsement rules differ by country.
