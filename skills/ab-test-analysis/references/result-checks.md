# Result checks

Every line is a check, its fault and its fix. Finish groups 1 to 3 before anyone reads a rate. Mark each line pass, fail, unknown or does not apply, and carry the marks to the validity table. "Void" means that no result is reported.

## 1. The plan and the run
- **A plan written before launch exists.** Look at its date. Fault when it was written after the end, or never. Fix by saying that the metric may have been chosen to fit, and lower the confidence.
- **The end date is the planned one.** Ask who stopped it and why. Fault when it ended on a good day. Fix by reporting it as unfinished and running it again to a fixed end.
- **The planned sample was reached in each version.** Fault when only the total was reached. Fix by naming the date it would be reached, or by reading it as undecided.
- **Whole weeks were run.** Fault on ten days. Fix by cutting to whole weeks only if that was the plan. Otherwise note the uneven days.
- **The last entrants had their full time to convert.** Fault when the export was made on the last day. Fix by waiting for the number of days in the plan, then exporting again.
- **Nothing in the test was edited.** Read the tool's change history. Fault on a new wording, split or audience half way. Fix by reading only the part after the change, if it is long enough on its own. Otherwise void.
- **Nobody ran a second test on the same people unknown to you.** Fault when another team did. Fix by checking that both groups had the same share of it.

## 2. The people
- **The split check passes.** Fault when the script's ratio check is under 0.001. Void. Fix the cause and run again.
- **The split holds each day.** List visitors per version per day. Fault when it is even in total and broken on some days. Fix by finding what happened on those days.
- **The unit is people.** Fault when the counts are visits or page views. Fix with a new export. The statistics file shows how far this alone can move the p value.
- **People seen in both versions are few and equal.** Ask the tool for them. Fault when they are many. Fix the memory of the assignment, and expect the true difference to be larger or smaller than what was read.
- **Nobody was removed after entry by a rule that the variant could affect.** Fault when "bounced visitors" were cut. Fix by putting them back.
- **Bots, staff and monitoring are left out of both** by the same rule. Fault when one was cleaned. Fix both.

## 3. The counting
- **One person is one conversion,** or the plan says otherwise. Fault when conversions exceed people who converted. Fix by counting unique people.
- **The event fires in both versions.** Compare with the order or lead system by version. Fault when the gap is in one only. Void until it is mended.
- **Money is in one currency and one tax rule.** Fault when they are mixed. Fix the export.
- **Test orders and refunds in full are treated alike.** Fault when they were taken out of one version. Fix both.
- **Late conversions are in both.** Fault when bank transfers or phone orders are missing for the newer version. Fix by waiting or by leaving them out of both.
- **Load time and errors were alike.** Fault when one was clearly slower. Fix by saying that speed was part of what was tested.

## 4. The primary result
- **It is the metric in the plan.** Fault when it changed along the way. Fix by reporting the planned one first.
- **The rates are plausible.** Compare the control with the month before. Fault when it is twice or half as high. Fix by finding out why before going on.
- **Both versions have enough conversions for the script.** Fault with fewer than about ten in either, a starting value for the floor. Fix by using an exact test, or by calling it undecided.
- **The interval is reported, not only the lift.** Fault when a slide shows one number. Fix with the range in points and in relative terms.
- **Several variants were allowed for.** Fault when the best of three is read at 0.05. Fix with `--alpha` divided by the number of comparisons.
- **A surprising size was doubted.** Fault when a small change shows a very large lift and no one looked again. Fix by repeating group 3 on both versions.
- **"Not significant" is not written as "no effect".** Fault when the interval still holds a gain or loss that would matter. Fix with "we do not know yet".
- **Relative and points are named each time.** Fault on "up 0.6 percent" for a move from 3.0 to 3.6. Fix the unit.

## 5. The guardrails
- **Each one in the plan has a line.** Fault when one is missing because it looked bad or had no data. Fix with the number, or "not known".
- **"Did not fall" is shown by the interval.** Fault when a wide range is called safe. Fix by comparing its low end with the limit in the plan.
- **Late ones have a date.** Fault when refunds are called fine after a week. Fix with a second reading.
- **Quality was judged blind.** Fault when sales knew which leads came from B. Fix by having them qualified without the label.
- **The largest orders were looked at.** Fault when one order makes the result. Fix by showing both readings.

## 6. The segments
- **They were named in the plan.** Fault when they were found by looking. Fix by labelling them "idea".
- **The number looked at is stated.** Fault when one of fifteen is shown. Fix with "1 of 15".
- **The two lifts were compared with each other.** Fault on "it worked on phones and not on desktops" from two separate p values. Fix with the sum in the statistics file.
- **The segment was fixed before entry.** Fault when it is "people who used the filter", which the variant may have changed. Fix by dropping it.
- **No segment is shipped alone** unless a fault you can repeat explains the other. Fix by planning a test for that group.

## 7. The words in the report
- **The first line is the decision.** Fault when it is the lift. Fix the order.
- **The chance is described rightly.** Fault on "98 percent sure that B is better" from a p value of 0.02. Fix with "a gap this large would be rare if the two were the same".
- **The promise is the low end.** Fault when the middle is used for a forecast. Fix with the range.
- **It stays with the page and period tested.** Fault when it is spread to other pages, countries or seasons. Fix by naming them as untested.
- **A loss is written as plainly as a win.** Fault when it is called "learnings". Fix with "B did worse".
- **The visitor is in the lesson.** Fault on "the shorter version won". Fix with what this says about the doubt or task.

## 8. After the decision
- **The shipped version is the tested one.** Compare the two on a phone. Fault when the rebuild differs. Fix it before counting the gain.
- **The test code is gone.** Look at the scripts on the page. Fault when it still loads. Fix with a date and a name.
- **The rate is watched for four weeks.** Fault when nobody looked again. Fix with a reading in the calendar. It can show a fault. It cannot prove the lift, since the season moves too.
- **The log has the row.** Fault when only wins are there. Fix today.

## 9. By case
**Email or message test**
- **The base is people sent to.** Fault when the rate is per opener, because the subject line changes who opens. Fix the base.

**Leads**
- **Both groups had the same time to qualify.** Fault when newer leads are marked "not qualified" because nobody has called. Fix by waiting.

**Sign up or trial**
- **The reading waits for first use, and for payment when price or card was changed.** Fault when it stops at accounts. Fix with a second date.

**Adverts**
- **The platform's own conversions were checked against orders.** Fault when each platform claims the same sale. Fix by using the order system.

**Personalised or automatic traffic**
- **The tool did not move traffic to the leader while running.** Fault when it did and the totals are read as an ordinary test. Fix by using that tool's own analysis.

**No split at all**
- **The word "test" and the word "caused" are absent.** Fault when either is used for a before and after comparison. Fix with "after the change" and the list of other things that moved.
