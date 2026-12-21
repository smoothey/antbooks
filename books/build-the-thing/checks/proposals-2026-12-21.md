# Build the Thing: proposed changes to agreed paragraphs (21 Dec 2026)

From the full review by Opus 5.6 (`review-2026-12-21.md`). **None of these is in the chapters.** Each needs Ant's yes. They are kept here because the trial build leaves out any chapter that holds a draft paragraph, so putting them in place would drop agreed chapters from it.

Say "agree P1 to P5", or name the ones to change. An agreed one goes into its chapter with its source.

## Before upload

### P1. Ch 9 (09-05), ch 2 (02-02): Charlie's name
- **Problem:** 09-05 says she agreed "as long as it's her first name only". 02-02 prints "Charlie models as Charlie Doll". 09-09 prints her day job. 09-01 and 28-04 print that there is a surname we never use. Put together, a reader can link her modelling name, her day job and Ant's name.
- **Option A (recommended until she says otherwise), 02-02:** "Charlie is a model, and she needed somewhere to show her work." Then 09-01 and 28-04: "never Charlie's real surname" becomes "never anyone's surname".
- **Option B:** she reads those five paragraphs and says yes to them together. Then 09-05 changes to "Charlie said yes, as long as it's never her real surname."
- **Why:** the book makes her a promise in print and breaks it seven chapters earlier.

### P2. Ch 9 (09-05), ch 1 (01-07 to 01-09, 01-23), ch 23 (23-23): "Before anyone living appears in it, they're asked"
- **Problem:** I found no record that the former partner in the Ophelia story, or Ant's former wife (01-23, and the divorce in 23-23), have been asked. [SB-15](https://hub.smoothey.co.uk/dashboard#ref/SB-15) was due on 20 Dec and is still open.
- **Change, if either can't be asked in time:** cut the person, not the story. 01-07: "someone close to me". 23-23: "for help getting through a hard year" in place of "my divorce".

### P3. Ch 9 (09-06): "he's thanked by name at the back"
- **Problem:** he is unnamed for now (Ant, 7 Dec), and there are no acknowledgements yet.
- **Change:** "A former colleague's words are in chapter 13 because he said yes when I asked." Put the rest back if he is named.

### P4. Introduction (00-08): "there are no money figures"
- **Problem:** 23-23 prints Ant's plan prices, and chapter 25 prints court figures in dollars.
- **Change:** "I don't name clients or employers, past or present. The only prices are what I pay for AI, and a few figures that are already public."

### P5. Ch 5: one new paragraph after 05-12
- **Problem:** the nights changed in December. About ten agreed paragraphs, here and in chapters 10, 22 and 24, describe November in the present tense.
- **New (05-14):** "That's how the nights looked in November, and I've left them that way, because it's what I learnt from. They've already moved on. Since the start of December the runs have started on my own computers rather than in the cloud. The agency test has been retired. And since 7 December a night has nine hundred and sixty minutes to spend, not four hundred and eighty. If you're reading this a year from now, all of that will have changed again. The shape won't have: check before the night, stop when you should, leave a trail, and read the brief."
- **Source:** `freshness-2026-12-15.md` section 1 (ADR 0022; decision night-pace-2026-12-07). The last three sentences are the drafter's.
- **Also:** 05-01 "Each one is a scheduled task in the cloud" stays true for its date with this in place.

### P6. Ch 8 (08-09): the cloud broker is on
- **Before:** "As I write, its parts are built and waiting for me to switch it on. Until then, those changes are scripts I run myself, signed in as me."
- **After:** "I switched it on in the middle of December, and that evening it made its first two changes, each one waiting for my yes. A few of the older changes are still scripts I run myself, signed in as me."
- **Source:** `freshness-2026-12-17.md` ([JM-238](https://hub.smoothey.co.uk/dashboard#ref/JM-238)).

### P7. Ch 18 (18-09): the check that was "next on my list" is done
- **Before:** "The better fix is a deploy script that checks for itself that it's running the latest code, and that's next on my list of work." (and "One fix is still only written down")
- **After:** "One fix was only written down for a while: steps that end in running a script on my computer say to fetch the latest code first. Now the deploy scripts check that for themselves."
- **Source:** `freshness-2026-12-15.md` section 3 ([JM-1480](https://hub.smoothey.co.uk/dashboard#ref/JM-1480)).

### P8. Ch 18 (18-12): the outage list counts one thing twice
- **Before:** "a hidden fault in a fix that had been rolling out since July, extra load from a failover, a switch over to backup systems, that was meant to keep things running, less capacity than usual, and the busiest hours of the American working day"
- **After:** "a hidden fault in a fix that had been rolling out since July, extra load when another service switched over to its backup, less capacity than usual, and the busiest hours of the American working day"
- **Why:** the final report has four causes. A failover is the switch to a backup, so the sentence reads as five.

### P9. Ch 20 (20-05, 20-06, 20-10) and ch 13 (13-18): one 3D Jimmy story
- **Problem:** version nine never reached its test, and version ten went live on 16 Dec. 13-18 says Meshy "rescued" him, and 20-06 says the Meshy version "went wrong". 20-10 says the goal "hasn't moved since the first evening", but that evening Ant chose the Meshy cat "even though it is further from his drawing".
- **13-18, last lines:** "The tool that gave my 3D Jimmy his look in chapter 12 didn't come from the AI at all. It came from a newsletter and an advert."
- **New after 20-06 (20-14):** "Version nine never got as far as its test. By December it had been overtaken by version ten, built on a new body the same way: Meshy for the shape, Gemini to do the work in Blender, and Claude to write the instructions and check what came back. That's the one that went live. I don't count nine as a waste. It's where we wrote the test."
- **20-10:** "The goal for Jimmy in 3D has hardly moved since the first evening: a cat you'd know as Jimmy at a glance, who can do everything the flat one can."
- **21-03:** "because version nine has to pass one" becomes "because no version goes live until it's been through one". **Check first:** I haven't confirmed version ten went through a full range-of-motion test.
- **Check before agreeing:** "It's where we wrote the test" is the drafter's reading.

### P10. Ch 15 (15-08): wrong pointer
- "On the client work in chapter 1" becomes "On the client work in chapter 11" (from the 10 Dec check).

### P11. Ch 23 (23-13): date the model names
- **Before:** "The rest of the time, my workhorse is Opus 5.5, thinking at medium effort."
- **After:** add before "When I'm researching": "As I write, in December 2026, that means these." Ant to say whether Opus 5.6 has now taken over as the workhorse.
- **Why:** three model names with no date will look old within weeks.

## Worth adding, and strong enough to try for before upload

### P12. Ch 22: a new paragraph after 22-09, a value measure from the system itself
- **Why:** the chapter tells readers to trust only a few numbers about value, then gives one example, the word count. This is the best evidence in the whole project that the machine's work is good, and it isn't in the book.
- **New (22-13):** "There's one number from the machine itself that I do trust a little. In early December we counted what happened to the work the runs handed me. Over a month they'd opened nine hundred and thirty-four pull requests. I'd accepted nine hundred and six of them exactly as they were, about ninety-seven in every hundred, and not one had been undone afterwards. That could mean the work is good. It could also mean I'd stopped looking. The number can't tell me which. So we did two things with it. Where my review was adding nothing, on tests and written notes, we started planning for it not to need me. And where it matters, we made it harder for me to say yes without reading."
- **Source:** [JM-1522](https://hub.smoothey.co.uk/dashboard#ref/JM-1522), r2jimmy state `less-ant-merge-stats`, measured 8 Dec for 9 Nov onwards: 934 opened, 906 merged as left, 0 reverted. Its own caveats: a revert made under another title wouldn't show, and some of the runs' branches may be Ant's own. "Not one had been undone" needs "that we could find" if Ant wants it exact.
- **Links to:** 27-23 (new draft), the tick boxes story.

### P13. Ch 23: the Azure story, two paragraphs after 23-22
- **Why:** 23-22 ends "None of these fixes came from a hunch". December showed one that did. An honest second half makes the chapter stronger ([SB-23](https://hub.smoothey.co.uk/dashboard#ref/SB-23)).
- **New (23-28):** "I'd like to say that was the end of it. In December the Azure bill was heading well past what I'd set. We read it, found four things that looked wasteful, and changed them all in one evening: a timer that ran every minute, a log with no limit, and so on. Every change worked just as it was built to. The bill barely moved."
- **New (23-29):** "What found the real cause was duller. We read the bill one day at a time, looking for the day it changed. The Hub was never going quiet, because the programs on my own computers were calling it several times a second, all day, and Azure charges for every moment it's awake. Once they stopped, and we'd moved the Hub to a smaller size of machine, its share more than halved. Then the rented machines became the biggest thing on the bill, and we started again. So I've changed my rule. A fix that works isn't the same as a fix that helps. Change one thing, then read the bill before you change the next."
- **Source:** store note `notes/2026-12-02-azure-cost-review.md`, including its 15 Dec section. No figures printed. "I've changed my rule" is the drafter's.

## Can wait for a second edition
- **Ch 4:** "with my answers above" (17 Dec): Ant's answers never arrived, and the AI said so instead of guessing. The best example yet of missing context, and this time the missing context was on his side of the screen.
- **Ch 24:** the day one computer was signed out and eight runs ended before they began. The step only Ant can do cost a day.
- **Ch 22:** "414 open items", while every run said it had run out of work.
- All three are in the 20 Dec session notes ([JM-1996](https://hub.smoothey.co.uk/dashboard#ref/JM-1996)).
