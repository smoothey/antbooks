# Build the Thing: consistency and freshness pass (10 Dec 2026)

Separate reviewer, read only. Scope: chapters 00 to 99, outline.md, briefs.md, build.json, book.json, polish/. Task: [SB-17](https://hub.smoothey.co.uk/dashboard#ref/SB-17).
Each line: paragraph id [state] — what's wrong — "words at issue" — suggested fix.

## Top 5 for Ant
1. Meshy is told two ways. 13-18 [agreed] says Meshy "rescued" 3D Jimmy in chapter 12. Chapter 12 [draft] stops before Meshy. 20-06 [agreed] says the Meshy version (eight) "went wrong". Decide the story, then fix 13-18, 28-13 and the end of ch 12.
2. 00-08 [agreed] promises "there are no money figures". 23-23 [agreed] prints three plan prices (your exception, 30 Nov). 25-04 and 25-05 [draft] print dollar figures. Reopen 00-08, or limit the promise to "my own spending".
3. 09-06 [agreed] says the former colleague is "thanked by name at the back". Since 7 Dec he stays unnamed. Reopen and cut "by name".
4. Dated promises have passed. 08-09 (cloud broker "waiting for me to switch it on"), 31-13 ("by 30 November"), 30-13 ("after a week or so"), 10-14 (first Sunday review, 29 Nov). Each needs its result written in.
5. Wrong cross-references in drafts: 28-13 points to ch 12 for the U-turn (it's ch 20). 26-01 says "two brokers" (ch 8 has three). 26-04 says the morning brief was the first loop (ch 2 and ch 5 say the night run came first). 25-01 says ch 24 "counted ... money" (it doesn't).

## 1. Chapter numbers and cross-references
Files, outline.md and build.json agree: 00 intro, 01 to 31, then closing, appendix, glossary, notes. book.json "chapters": 31 matches. Every "chapter N" in the prose was checked against what that chapter is about; most are right. Problems:
- 13-18 [agreed] — ch 12 has no Meshy, and ch 20 says Meshy failed — "The tool that rescued my 3D Jimmy in chapter 12" — point to ch 20 and drop "rescued", or finish ch 12 to match.
- 28-13 [draft] — the "bullet" U-turn is version eight, in ch 20 (20-05); ch 12's version one took one evening — "The clearest case was 3D Jimmy in chapter 12" — change to chapter 20.
- 16-09 [agreed] — forward reference to a section that doesn't exist yet — "in 'How this book was made'" — keep only if that section is written (outline: open until upload, SB-10).
- 15-08 [agreed] — ch 1 only tells the firewall changes; the server move is first told in 11-07 — "On the client work in chapter 1" — "On the firewall client's work" or point to ch 11.
- 25-01 [draft] — ch 24 declines to give money figures — "Chapter 24 counted what this cost me in time and money" — "in time, and in work not done".
- 00-07 [agreed] — Part 4 summary was written before ch 27 (Ways of working) was added, and the book now ends with the closing, not ch 31 — "how to start small ... ending with where I think this goes next" — reopen to add ch 27.
- Two files numbered 31 — 31-closing.md sorts before 31-what-comes-next.md by name — build.json orders them correctly; any tool that sorts by file name will put Closing before ch 31. Rename to 32-closing or 95-closing.
- build.json — figure file "fig16-production-line.png" keeps the old chapter number (now ch 29). Cosmetic, but rename with the next build. Figures fig10-lesson-seven-times and figclose-lines-to-date exist but aren't placed; c-02 has a [FIGURE] placeholder with no build.json entry.
- polish/22 header — says "31-06 repeat of 22-09"; the repeat is in the closing, c-01 — fix the note.
- outline.md — header says "draft 7, 27 Nov" but holds changes to 30 Nov. The history runs out of order (29 Nov 21:30 before 29 Nov 02:21) and says the token draft both "21b became 22b" and "moved from 20b to 22b". Tidy the header and history.
- outline.md ch 14 says "drafted 29 Nov (13 paragraphs); interview ... still to do"; ch 20 says "Ending waits on the third-AI fix". Both chapters are agreed (7 Dec). Update.
- briefs.md — no brief for ch 23; header stops at 27 Nov; "Introduction (drafted, not yet reviewed)" is stale. The ch 14 brief says the "bullshit" rule of thumb is "from ch 12" (it's only in ch 14 and the closing). The ch 19 brief says the "why not?" idea is "not used", but 19-10 uses it with his yes.
- book.json — "state": "outline" and firstDraft 6 Dec are stale (ch 12 unfinished, ch 25 draft). Update state and dates.

## 2. Facts that may have changed since agreed
- 08-09 [agreed] — src says "CHECK at review: still not switched on" (due 27 Nov) — "As I write, its parts are built and waiting" — confirm and update.
- 31-13 [draft] — 30 Nov milestone has passed; 18 Dec will pass before upload — "No steps that need my laptop, by 30 November" — say where each landed.
- 30-13 [draft] — helper trial from 21 Nov — "After a week or so, we'll compare runs" — write the result.
- 10-14 [draft] — first Sunday review was 29 Nov; src asks for the result — "Every Sunday, a review reads them" — add how it went.
- 30-14 and 31-10 [draft] — "a new PC is coming" — check if it has arrived. 27-22 (6 Dec) says another of your computers has died; check the PC counts still hold.
- 20-05, 21-03 [agreed] — version nine "has to pass" its pose test — check its status before print.
- 31-05 [draft] — 15-06 [agreed, 7 Dec] says the instructions now have the chat name the repo and you say the word — "even though its standing instructions already say it may" — align with 15-06.
- 05-01, 07-01 [agreed], 26-01 [draft] — "seven projects" — 28-02 [draft] lists eight (adds the craft business and this book) — pick one count or say "the projects at the time".
- 05-03 [agreed] — "Most projects also get a second shift" — 28-10 [draft] says three smaller projects lost theirs on 22 Nov, after 05-03 was agreed — re-count.
- 05-14 [agreed] — "Recent weeks had been running past ninety per cent" — 22-12 [agreed] says a 90% reading on 26 Nov was wrong (real 36%). Check the "past ninety" claim used real readings.
- 28-06 [draft] — "which is where this book still sits" (bronze) — check the register.
- 28-02 [draft] — "At the time of writing" project list — src: confirm the craft business is on the register.
- 23-13 [agreed] — model names and version numbers — likely to date fast; check at proof.
- 25-05 [draft] — the 2 December 2026 deadline has passed — "companies have until 2 December 2026" — change tense.
- 16-11, 16-24 [agreed] — src asks to re-check the executive order and "still being in power" at SB-17 — I can't look outside the repo; still open.
- 18-09 [agreed] — "that's next on my list of work" — src: if [JM-1480](https://hub.smoothey.co.uk/dashboard#ref/JM-1480) shipped, say it's done.
- 21-05 [agreed] — "I still don't have one" (camera) — src: check before print.
- 31-07 vs 31-09 [draft] — "nearly a hundred thousand pictures" vs "tens of thousands of photos" — use one figure.
- 02-11 [agreed] first brief "06:14" vs 05-11/06-06 [agreed] "06:13" — fine if the first one ran a minute late; otherwise align.
- 26-01 [draft] — "two brokers" — ch 8 has three (merge, cloud, capacity); src claims "ch 8 (agreed: two brokers)" — fix both.
- 26-04 [draft] — "My first useful loop was exactly that: a morning brief" — 02-10 and 05-01 have the night run first; src already says "Ant to check" — decide.
- 22-02 "five projects" (lines) and 03-14 "six of my project repositories" (changes) — different measures, fine; just don't let a reader compare them.
- 25-27 [draft] — src: Charlie's okay on this story is still to get before print.

## 3. Stories told twice or told differently
- Meshy and 3D Jimmy: 13-18 ("rescued"; found via "a newsletter and an advert"), 20-06 (Meshy version eight went wrong; Gemini added as a third AI), 28-13 (U-turn credited to ch 12), ch 12 [draft] ends before Meshy. Polish/20 already flags it. One story, decided once.
- Home models cost research (21 Nov): told three times. 13-15 [agreed] "the lowest-priced model run by an AI company ... cost about the same"; 27-08 [draft] "a new small model ... saved far less than I'd assumed"; 30-09 [draft] "the electricity ... cost about as much". Details agree. Suggest 27-08 points back to 13 and 30 instead of retelling.
- Night work goes to a pull request: three origins. 15-01/15-02 [agreed]: the 21 Oct refusal, rule changed "a couple of weeks later". 06-12 [agreed]: rule "written the next day" after Charlie's birthday night ("this is where it came from"). 19-05 [agreed]: live every night until the freeze. These can all be true, but 06-12's "this is where it came from" and 15-02 compete. Consider "this is where the last part came from".
- Network and sign-in outage: 14-05 to 14-11 [agreed] gives one cause (the client's backup connection). 17-03 [agreed] says the AI can "untangle three stacked causes of a fault"; its src is a different note (a directory sign-in failure). A reader will link 17-03 to ch 14. Make 17-03 clearly a different incident, or drop "three stacked".
- Same work built twice: 11-02 [agreed] five items built by helpers and a chat at once; 11-10 [agreed] "a night's work thrown away" (src: about 45 minutes; you kept the wording); 05-05 and 24-07 are separate cases. Consistent enough.
- Firewall work: 01-13, 02-07, 04-10, 10-09, 11-06, 11-07, 15-08 to 15-10, 26-12. Consistent ("a few hours" down to "minutes"). Only the "chapter 1" pointer in 15-08 is off (see section 1).
- Check that never failed / screenshots: 24-16, 24-17, 18-06, 22-10, 30-17. Numbers agree (300+ pictures; 25 runs and nearly 2.5 hours in 18-06 is a separate pull request). Fine.
- Charlie's birthday night: 06-08 to 06-14, 24-10, 15-03, 24-07. Dates and details agree (refusals from 2 Nov; stall from 01:37). Fine.
- Stale uploads: told once (29-10, 25 Oct, two books). Fine.
- Merge broker reviews: 27-05 (Chrome blocker; five faults in batch merges) and 08-15 (any site could open the window) are different events. Fine, but 27-05 could say "the first time".
- "Attach repos": 02-11, 15-06, 31-05. Only 31-05 is out of step (section 2).
- Agency test "fourteen checks": 06-02 and 10-08 agree. Lessons "53" (10-06) and "more than fifty" (10-13) agree.

## 4. Source comments pointing at the wrong paragraph
- c-01 [draft] — cites "chapter 22, 22-11 (draft: chapter 1's ledger)"; the ledger is in 22-09, and 22-11 is agreed — change to 22-09.
- 13-02 [agreed] — cites "as 13-01 ('anchored in the scientific method')"; that phrase is in neither 13-01's text nor its src — point to the interview note that has it.
- 26-01 [draft] — cites "chapter 8 (agreed: two brokers)"; ch 8 describes three — fix.
- 22-04 [agreed] — cites "30-14 (draft: the safe share)"; 30-14 says "nineteen out of twenty", not "safe share" — reword the gloss.
- 13-18 [agreed] — "CHECK at ch 12 draft: Meshy found via newsletters/adverts" — ch 12 never got there; still open.
- 28-04 [draft] src "ch 9 isn't drafted yet"; 26-10 and 31-05 [draft] src "check once ch 15 is drafted" — both chapters are agreed; clear the notes.
- 16-24 [agreed] — mentions "(was 14-14)"; no 14-14 exists now. Fine as history.
- 17-10 [agreed] — mentions "17-11"; the note says you dropped it on 7 Dec. Fine as history.
- 26-12 [draft] — mentions "19-12" (an interview answer number, not a paragraph). Fine, but could confuse.
- State labels in src are out of date in 23 places: the src says "draft" but the cited paragraph is now agreed. Examples: 06-15 → 05-14, 08-15 → 18-02, 15-03 → 24-10, 17-03 → 15-10 and 18-02, 22-10 → 24-16, 23-11 → 24-04, 31-13 → 21-09. Harmless in print; worth a bulk tidy.
- All other paragraph ids cited in src comments exist, and their quoted words were found in the cited paragraph (166 citations checked by script).
