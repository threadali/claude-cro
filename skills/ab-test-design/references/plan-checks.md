# Plan checks

Every line is a check, its fault and its fix. Go through groups 1 to 6 before launch, group 7 while it runs, and the block in group 8 that fits. Mark each one pass, fault, not checked or does not apply. The part in brackets is where a fault counts in step 8. The launch checks in the setup file cover the build itself and are not repeated here.

## 1. The reason to test (evidence and hypothesis)
- **The evidence can be opened.** Ask for the recording list, the answers or the count. Fault when it is "we all feel". Fix with an hour of `conversion-research`, or call it a guess and rank it lower.
- **The evidence is about this page and these people.** Fault when a desktop finding drives a phone test. Fix the audience or find new evidence.
- **The change answers the evidence.** Read the two aloud, one after the other. Fault when people doubted the return cost and the variant changes the picture. Fix the variant.
- **Somebody expects it could lose.** Fault when nobody can describe that result. Fix by writing what you would conclude from a loss.
- **Both outcomes lead to different actions.** Fault when the variant ships either way. Fix by shipping it and saving the traffic.
- **It has not been tested before.** Look in the log. Fault when the same idea was read last year. Fix by stating what is different now, or drop it.
- **The variant is honest.** Fault when it wins by hiding a cost, shaming a refusal or rushing people. Fix or refuse, using `dark-pattern-check`.

## 2. Who is in the test (setup and tracking)
- **People enter at the moment the versions differ.** Fault when everyone on the site is counted and one in three sees the change. Fix the trigger. The size of this fault is shown in the statistics file.
- **The unit of the split is the unit that decides.** Fault when a shop splits visits and one shopper meets both versions, or when colleagues on one account see different prices. Fix by splitting on person, and on account where people share one.
- **The unit counted is the unit split.** Fault when people are split and visits are counted. Fix by counting people, because visits by one person are not independent.
- **Existing customers and buyers are treated on purpose.** Fault when signed in customers fill half the sample of a new customer test. Fix with a rule, applied before entry and the same for both.
- **Nothing that happens after entry decides who is counted.** Fault when "people who stayed ten seconds" are kept, because the variant changes who stays. Fix by counting everyone who entered.
- **People already part way through are handled.** Fault when someone with a full cart meets a new checkout in mid task. Fix by entering only people who start after launch.
- **Every country, language and currency is right in both versions.** Fault when the variant is only in English. Fix, or limit the audience and size on that part.

## 3. The metric (primary metric)
- **It can be moved by this change.** Fault when a footer line is judged on yearly revenue. Fix with the nearest step that still means money.
- **It cannot be won cheaply.** Ask how a bad variant could raise it. Fault when "clicks on continue" rises because the price was hidden. Fix by moving to the completed step.
- **It is written as a sentence a stranger could count.** Fault on "conversion". Fix with "people who placed at least one paid order within 7 days of entering, divided by people who entered".
- **It is one metric.** Fault when any of four will do. Fix by choosing one and moving the rest to guardrails or notes.
- **The time allowed is the same for everyone.** Fault when people who entered on the last day get one hour to buy. Fix with a set number of days per person, and read that many days after the last entry.
- **The source that decides is named.** Fault when the tool and the order system may differ and nobody chose. Fix before launch.
- **Offline results are joined.** Fault when half the leads phone in and only forms are counted. Fix with a number per version, or call tracking that keeps the version.

## 4. The limits (guardrails)
- **Each guardrail has a number.** Fault on "watch refunds". Fix with "no more than 2 points above the control".
- **The number is one the test can see.** Work out the smallest change it can detect. Fault when the limit is a 3 percent drop and the test can only see 15. Fix by saying that this guardrail warns of disasters only.
- **The likely harm is covered.** Ask who loses if the variant wins. Fault when more trials arrive and nobody watches support. Fix with one guardrail for that cost.
- **Late harm has a date.** Fault when returns take 30 days and the decision takes none. Fix with a second reading and a named reader.

## 5. The size (size and run time)
- **The baseline is this audience, this trigger, this metric.** Fault when the site average is used for a page test. Fix with four recent whole weeks of the same people.
- **The baseline period was normal.** Fault when it holds a sale or an outage. Fix the period, and note the season the test will run in.
- **The smallest useful lift comes from the business.** Fault when it was raised until the weeks looked good. Fix by asking what gain would pay for the build and upkeep.
- **Relative and points are not mixed.** Fault when "a lift of 2 percent" could mean 3.0 to 3.06 or 3 to 5. Fix by writing both rates.
- **Every version counts in the total.** Fault when daily visitors were divided wrongly for three versions. Fix by running the script with `--variants`.
- **The visitors are people in the run, not page views.** Fault when returning people are counted once a day. Fix by asking the tool for new entrants per week, which falls in later weeks on sites with many regulars.
- **The size was worked out with the tool's own method.** Fault when the tool reads continuously and the plan uses a fixed size. Fix by using the tool's planner, or by reading once.
- **The calculator output is pasted.** Fault when only the answer is. Fix so that others can repeat it.

## 6. The agreement (decision rule)
- **The rule was written before the first visitor.** Fault when it is still being discussed on day three. Fix by pausing the launch.
- **One person decides,** and is named with a date. Fault when it is "the team". Fix with a name.
- **The flat result has an answer.** Fault when only winning and losing are covered. Fix with "keep the simpler one", or "drop and log".
- **The people who may push for an early stop have agreed.** Fault when the owner of the page has not seen the rule. Fix with one message and a yes.
- **Someone owns the clean up.** Fault when the winner will live in the testing tool for months. Fix with a build date.

## 7. While it runs (setup and tracking)
- **Day one, both versions get visitors and conversions.** Fault when one has none after a normal number of entries. Fix by stopping, repairing and starting again from zero.
- **The split is read from visitors only.** Run `ab_significance.py` from `ab-test-analysis` for its ratio check and read nothing else from it. Fault when the check is under 0.001. Fix the cause and restart.
- **No one edits the variant.** Fault on "a small wording fix" in week two. Fix by ending the run and starting a new one.
- **The primary metric is not on a shared screen.** Fault when it is discussed in the weekly meeting. Fix the report so it shows only split, errors and guardrails.
- **Traffic comes in as planned.** Compare entries with the plan each week. Fault when the sample will not be reached. Fix by moving the end by whole weeks because of traffic, never because of the result, and log it.

## 8. By kind of test
**Email and messages**
- **Everyone is split before the send,** at random and not by alphabet or sign up date. Fault when A is the older half of the list. Fix with a random split.
- **It is judged on orders or replies per person sent.** Fault when opens decide, since some mail programs, Apple Mail among them, can load images whether or not the message is read. Fix the metric.
- **Both go out at the same hour.** Fault when time of day differs too. Fix the schedule.

**Adverts**
- **The platform splits people, not only budget.** Fault when two ads simply run side by side and the system favours one. Fix with the platform's own experiment feature.
- **The page is the same** when the ad is what is tested. Fault when both changed. Fix one of them.

**Price and offers**
- **Existing customers are left out, or honoured.** Fault when someone can find a lower price for the same thing by reopening the page. Fix with a fixed price per person and a rule for complaints.
- **Orders and margin are both counted.** Fault when a discount "wins" on orders. Fix with margin per visitor as the primary metric or a hard guardrail.

**Search landing pages**
- **Visitors are split, not pages,** when the question is conversion. Fault when half the pages change and rankings move as well. Fix by splitting people on the same address.
- **A search traffic question gets its own design.** Fault when an ordinary A/B test is asked to show a ranking effect. It cannot, since search engines see one page. Fix by comparing groups of similar pages over time, and say it is weaker evidence.

**Apps**
- **Both versions are in one release behind a switch.** Fault when B needs an update, because those who update differ from those who do not. Fix by entering only people who have the release.
- **The switch can be turned off without a release.** Fault when harm would take days to stop. Fix before launch.

**Recommendations, search order and shared stock**
- **One group cannot use up what the other needs.** Fault when a few units are sold to B and A shows "sold out". Fix by splitting on region or period, with specialist help.

## Places a quick pass misses
- The confirmation email, invoice and help page, which still describe the original
- Sales and support staff, who were not told that two versions exist
- The print, translated and saved versions of the page
- Personalisation rules that already change the same block
- The old test nobody switched off
