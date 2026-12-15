# Build the Thing: freshness check (15 Dec 2026)

Book build run, read only. Task: [SB-17](https://hub.smoothey.co.uk/dashboard#ref/SB-17). No chapter has changed since 10 Dec, so this checks dated facts against the store, the Hub's register and GitHub as they stand tonight. Nothing agreed was changed.
It adds to `consistency-2026-12-10.md` and `freshness-2026-12-12.md`; those lists still stand.
Each line: paragraph id [state]: what the book says, what's true now, a suggested fix.

## Four decisions for Ant (all on [SB-6](https://hub.smoothey.co.uk/dashboard#ref/SB-6))
1. **The nights changed in December.** Chapters 5, 10, 22 and 24 describe November's nights in the present tense. Suggest: keep the chapters as they are, dated to November, and add one short paragraph at the end of chapter 5 saying what changed. The other choice is to reopen each paragraph in section 1.
2. **Merges by rule.** Chapters 8, 15 and 19 say nothing merges without your tap. You agreed on 8 Dec that some low-risk changes can. Say so in chapter 8, or keep the promise as it was when written?
3. **3D Jimmy is now version ten.** Chapters 20 and 21 stop at version nine.
4. **The Azure cost story has its ending** ([SB-23](https://hub.smoothey.co.uk/dashboard#ref/SB-23)). Which chapter takes it?

## 1. How the nights run now
Since 2 Dec the Hub starts the night runs on Ant's own computers ([ADR 0022](https://hub.smoothey.co.uk/dashboard#adr/0022)). The night's minutes doubled on 7 Dec (`governance/loops/cycles.json`, decision `night-pace-2026-12-07`).
- 05-01 [agreed]: "None of them needs my laptop on. Each one is a scheduled task in the cloud". No longer true: a run needs at least one of the three computers on. No single one is needed.
- 05-02 [agreed]: "At 20:23 an agency test goes further". The test was retired on 2 Dec (last run 1 Dec). The 16:37 readiness check still runs.
- 05-03 [agreed]: Jimmy "around three in the morning" now starts at 22:52 and 00:52. The work projects' run has been paused since early December. "Most projects also get a second shift": now three of six do (Charlie's site, Jimmy, the study guides).
- 05-04 [agreed]: "a budget of 480 minutes" is now 960. Shares moved too: Charlie's site 32 per cent; Jimmy, the photo organiser and the camera app 18 each; the study guides 10; the Roblox game 4; work none.
- 05-12 [agreed]: since 7 Dec, Charlie's site and Jimmy also get three planned day shifts (09:37, 13:37, 17:37), paid from the plan, not the daily credit.
- 10-03 [agreed]: "Every evening at 20:23, the agency test from chapter 5 checks". Needs the past tense.
- 10-08 [agreed]: "the mistake hasn't come back since". True in the test's reports up to 1 Dec. Nothing has tested it nightly since, so date the claim.
- 22-01 [agreed] "A night is four hundred and eighty minutes" and 24-03 [agreed] "A night has four hundred and eighty minutes to give": both now 960. The past figures in those chapters are still right.
- 24-13 [agreed]: "The readiness check and the agency test from chapter 5 exist to find". Only the readiness check does now.
- 05-05 to 05-11 and chapter 6: the dated nights (18 and 26 November, 2 to 4 November) are history and still correct. The figures for chapters 5 and 6 use 480 and are right for their dates.

## 2. Who can merge
- 08-07 "nothing merges without my tap on it", 08-12 "the last step is a person: me", 08-13 "Every merge costs me a tap" [all agreed]. The merge broker's rule for changes that are only tests, user stories or docs was switched on in the code on 13 Dec ([jimmy#2446](https://github.com/smoothey/jimmy/pull/2446)).
- **No merge by rule found yet.** All 72 broker merges on smoothey/jimmy's main since 8 Dec carry "Approved-by: Ant"; none carries the rule's mark. The 14 Dec morning brief says [jimmy#2452](https://github.com/smoothey/jimmy/pull/2452) was merged by rule, but its own record says Ant approved it. So the sentences are still true in practice, but not by design. Check again just before print.
- 15-02, 15-07 and 19-06 [agreed] and the glossary's "Broker" lean on the same promise. Change them together or not at all.

## 3. Facts now settled
- 18-09 [agreed]: "that's next on my list of work". Done. The check merged on 8 Dec, and on 15 Dec three real deploys went through scripts that call it (the Hub, the backup and the assistant, 19:38 to 19:41; project doc `claude/machine-steps.md`). [JM-1480](https://hub.smoothey.co.uk/dashboard#ref/JM-1480) still says doing. Suggest reopening 18-09 for one sentence: the deploy scripts now check for themselves.
- 08-09 [agreed]: the cloud broker is "waiting for me to switch it on. Until then, those changes are scripts I run myself". Half out of date. It's deployed, and its nightly check of what's in Azure runs. I found no record of a change applied through it; applying by itself is built but off ([JM-371](https://hub.smoothey.co.uk/dashboard#ref/JM-371)). And since 15 Dec the deploy scripts run from one tap on Ant's computer, not by hand.
- 10-14 [draft]: how the first Sunday review went. It ran on 29 Nov, read 13 new lessons and raised three changes ([JM-612](https://hub.smoothey.co.uk/dashboard#ref/JM-612), [JM-613](https://hub.smoothey.co.uk/dashboard#ref/JM-613), [JM-614](https://hub.smoothey.co.uk/dashboard#ref/JM-614)). All three were done by the next review. One cause had been written up as new five times in three days; no lesson of that kind was written in the week after. **This is the last paragraph holding up chapter 10** and its polish list.
- 30-13 [draft]: the helper trial. Reviewed 28 Nov and 13 Dec: 35 runs were offered a helper and none used one. The jobs were too small to hand over. Whether to switch it off waits on Ant.
- 30-14 and 31-10 [draft]: "a new PC is coming". It arrived on 5 Dec and runs a model on each of two cards.
- 27-22 [draft]: the computer whose motherboard died is back. All three were up tonight.
- 31-13 [draft]: the four dates. Phone: "also done" is wrong; the date moved to 18 Dec with pieces left. No laptop steps: not met on 30 Nov, moved to 4 Dec and then 23 Dec. Daily driver: still 18 Dec, three days away. I didn't recheck spending in one place.
- 28-02 and 28-06 [draft]: the craft business is on the register, and this book is still bronze. Both stand. But "the same kind of night" isn't so for every project: the craft business has no runs.
- 20-05, 20-06 and 21-03 [agreed]: version nine never reached its pose test; it's had no work since 27 Nov ([JM-586](https://hub.smoothey.co.uk/dashboard#ref/JM-586)). Version ten has a new body and went onto the Hub on 15 Dec behind a switch ([jimmy#2508](https://github.com/smoothey/jimmy/pull/2508)). Version 8d is still the everyday Jimmy, so 20-05 burying version eight reads early. This also bears on the chapter 12 ending. Meshy ends about 19 Dec.

## 4. The Azure story (SB-23)
The 15 Dec review is written up in r2antbooks `notes/2026-12-02-azure-cost-review.md`. No figures here.
- 23-21 and 23-22 [agreed] tell the November saving on rented machines as a finished win. The numbers are right for their dates. But the review found those machines had become the biggest single line on the bill in December. If the story goes in, it belongs straight after 23-22.
- 23-22: "None of these fixes came from a hunch." The review found the 4 Dec fix worked as built and barely moved the bill. That's a good, honest follow-on.
