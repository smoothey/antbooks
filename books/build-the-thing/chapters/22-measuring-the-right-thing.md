# Chapter 22: Measuring the right thing

<!--
First draft, 27 Nov 2026. Ant's theme (27 Nov 17:56), agreed as a chapter before "What it costs" (17:58). Source: store r2antbooks notes/interviews/build-the-thing/2026-11-27-theme-measurement.md (Ant's words; Claude's survey of the measures in the system; Ant's console screenshot). Ties together ch 3, 5, 12, 13 and 24: point back, don't retell. No money figures.
The quantum gravity preprint (22-06) is outside news: cite the paper itself before print, and check its title and arXiv number (news reports differ on the title).
-->

<!-- p: 22-01 | agreed 2026-12-08 -->
Once you start building a machine like this, numbers turn up everywhere. A night is four hundred and eighty minutes. Work is sized as a share of a night. The Wall counts the lines written to date. A chart counts changes saved each week. This book keeps a ledger of the words I've typed against the words that ended up in it. The home models have pass marks. There's a brake on how much of my weekly plan gets used. I didn't set out to measure all of this. Each number arrived to answer a question. The hard part has been remembering which question each one answers.
<!-- src: theme-measurement note, survey (share of a night, decision sizing-night-share; minutes used out of 480, decision night-utilisation; lines to date, state/output-stats and the Wall; changes per week, fig03b; words ledger, PROCESS.md; the local model's bars, decisions local-model-route-2026-11-20 and shadow-safe-share-2026-11-27; the 85% plan brake, decision model-lanes-2026-11-26); Ant, 27 Nov 17:56 ("there are so many places where we are adding metrics") -->

<!-- p: 22-02 | agreed 2026-12-08 -->
Take lines of code. Counting them as a measure of progress was discredited long ago, and rightly. Pay people by the line and you get long, bloated code. Yet I count lines, and I find it really useful. By 23 November the Wall showed nearly half a million lines written across five projects, counting both code and the documents around it. It draws the total growing day by day. It's one of the best pacing measures I have. If the curve flattens, something has stalled. If it jumps, something big has landed.
<!-- src: theme-measurement note (Ant: "Even crude metrics like LoC that have been rightly descredited as a measure of progress ... they give a really good pacing metric"); figures/README.md, figclose-lines-to-date (r2jimmy state/output-stats, asOf 23 Nov: 489,335 lines across five projects, net lines of code, docs and governance). "If it jumps" agreed; count made clear (Ant, 8 Dec) -->

<!-- p: 22-03 | agreed 2026-12-08 -->
The condition is that the count never becomes the goal. The day "more lines" is what success means, the number stops telling me anything and starts steering the work the wrong way. There's a name for this: Goodhart's law. When a measure becomes a target, it stops being a good measure. Chapter 13 described how an AI anchors on what you show it. Show it a counter it can push up, and it will push it up.
<!-- src: theme-measurement note (Ant: "as long as I don't anchor our success criteria on generating as much as possible"); chapter 13 (agreed: anchoring). Last sentence agreed; Goodhart's law added (Ant, 8 Dec). The wording is Marilyn Strathern's 1997 summary of Charles Goodhart's 1975 point: check at SB-17 -->

<!-- p: 22-04 | agreed 2026-12-08 -->
This is the distinction I've come to rely on. Some measures are for pace: how fast is the work moving? Share of a night, minutes used, lines written, and changes per week are all pace. Other measures are for value: did it make anything better? Those are fewer, and harder. A user story that's no longer a gap, from chapter 11. A home model that gets the answer right often enough to be trusted on its own. A lesson that stops repeating. The trouble starts when a pace measure is read as a value measure.
<!-- src: theme-measurement note (survey; the Ant-agreed distinction is "a pacing metric" against "a measure of progress"/"value"); chapter 11 (draft: stories with gaps); chapter 30, 30-14 (draft: the safe share); chapter 10 (draft: a lesson logged seven times). Pace and value framing agreed (Ant, 8 Dec) -->

<!-- p: 22-05 | agreed 2026-12-08 -->
Which brings me to tokens. It has become normal to brag about them: how many you've used, how many your tools have produced. I don't, because I think token counts are a worse rehash of lines of code. Lines at least leave something behind that you can read. You can burn through a great many tokens and produce nothing of value at all.
<!-- src: theme-measurement note (Ant: "I'd argue that token bragging (both consumption and production) is actually a worse rehash of LoC which is why I don't use it. You can burn through a lot of tokens and it have no generation of value"). "Lines at least leave something behind that you can read" agreed (Ant, 8 Dec) -->

<!-- p: 22-06 | agreed 2026-12-08 -->
In the week I wrote this, a physicist posted an eighty-three-page paper proposing a way to describe gravity with quantum mechanics. It hadn't yet been checked by other scientists. Its acknowledgements credited an AI model with helping on calculations and proofs over several months, and said the work used about four hundred million tokens. Over the same seven days, my own account showed about three hundred million tokens used. Whether his paper is right is for physicists to judge. The point is that the two numbers say nothing about which piece of work was worth more.
<!-- src: theme-measurement note (Ant, 27 Nov 17:56, two screenshots: a newsletter item and his API console, last 7 days, about 303 million tokens, up 127%); news reports of the preprint, all 26 to 27 Nov 2026: The Rundown (83 pages, unreviewed, submitted to arXiv 25 Nov, credits GPT-6 Astra with help on calculations and proofs), Archyde ("Acknowledgments disclose roughly 400 million tokens of GPT-6 Astra compute provided by OpenAI"), Time News (calculations and proofs derived through months of iterative work). Before print: cite the paper itself (title and arXiv number differ between reports), physicist and model left unnamed (Ant, 8 Dec). "In the week I wrote this": posted 25 Nov, reported 27 Nov; Ant's console covers the seven days to 27 Nov -->

<!-- p: 22-07 | agreed 2026-12-08 -->
I'd guess he didn't have my caching rate. Eighty-eight per cent of what my runs sent that week was read back from a cache: a copy the AI keeps of text it has just seen. Reading it back is much cheaper than sending it fresh. That's exactly the trouble with token counts. The same number can mean very different amounts of spend, and very different amounts of work.
<!-- src: theme-measurement note (Ant: "I doubt they had our cacheing rate"; console: prompt caching 88% hit rate, last 7 days). Caching explanation agreed (Ant, 8 Dec). No money figures -->

<!-- p: 22-08 | agreed 2026-12-09 -->
So I use tokens for what they're good at. They're a measure of spend, and of pace. When the week's use passes eighty-five per cent of my plan's limit, the brake comes on and the night runs ease off. Each piece of work is given a lane, so the expensive models only get the work that needs them. Those are decisions about how fast to go and what it costs. None of them is a claim about value.
<!-- src: theme-measurement note (Ant: "tokens are a better measure of expenditure (and again pacing) than of value"); r2jimmy decision model-lanes-2026-11-26 ("Model lanes per item, and a weekly plan brake at 85%"). "the night runs ease off" kept as is (Ant, 9 Dec); the decision says night shifts take light items only at or over 85% -->

<!-- p: 22-12 | agreed 2026-12-09 -->
A measure that acts by itself needs its inputs watched. On the night of 26 November, the brake came on for the first shifts, because it read my week's plan use as ninety per cent. The real figure was thirty-six per cent. Nothing was wrong with the rule. The number going into it was wrong, so for the first part of the night the brake slowed the work down for no reason at all. The more a number is trusted to make decisions on its own, the more it matters that someone can see what it's reading.
<!-- src: smoothey/jimmy governance/reports/2026-11-26/morning-brief.md ("The plan brake was on for the first shifts on a wrong 90% reading; Ant's real figure was 36% (00:05), and later shifts ran unbraked"); r2jimmy decision model-lanes-2026-11-26 (the 85% brake). Ant, 27 Nov 23:48: cut from ch 6 (06-15); this is the one full telling. Last two sentences agreed (Ant, 9 Dec) -->

<!-- p: 22-09 | agreed 2026-12-09 -->
Value needs a person. For this book, the most honest number is the ledger. For chapter 1, I typed about two thousand and eighty words, and the agreed chapter came to about two thousand two hundred. Roughly one to one. The AI didn't multiply my words. What it gave me was time, structure and a second pair of eyes, and only I can judge whether that made the book better.
<!-- src: briefs.md, Closing chapter (Ant, 22 Nov: chapter 1, "about 2,080 words typed by Ant, about 2,220 in the approved chapter, about 3.5 hours. The honest reading so far: about one to one on words; the leverage is time, quality and scaffolding"); PROCESS.md, Words in, words out. The closing chapter plans to use the final ledger: keep these two from repeating each other. Figure kept as at agreement, 22 Nov (2,318 words on 9 Dec after polish) (Ant, 9 Dec) -->

<!-- p: 22-13 | agreed 2026-12-29 -->
There's one number from the machine itself that I do trust a little. In early December we counted what happened to the work the runs handed me. Over a month they'd opened nine hundred and thirty-four pull requests. I'd accepted nine hundred and six of them exactly as they were, about ninety-seven in every hundred, and not one had been undone afterwards, that we could find. That could mean the work is good. It could also mean I'd stopped looking. The number can't tell me which. So we did two things with it. Where my review was adding nothing, on tests and written notes, we started planning for it not to need me. And where it matters, we made it harder for me to say yes without reading.
<!-- src: JM-1522 (https://hub.smoothey.co.uk/dashboard#ref/JM-1522), r2jimmy state less-ant-merge-stats, measured 8 Dec for 9 Nov onwards: 934 opened, 906 merged as left, 0 reverted; an undo under another title wouldn't show, hence "that we could find" -->
<!-- rev: new, from the 21 Dec review; agreed by Ant, 29 Dec 2026 17:51 -->

<!-- p: 22-10 | agreed 2026-12-09 -->
And every measure goes stale. Chapter 12 showed how changing the way you work changes what you should measure. Chapter 24 tells of a check that never failed, so its green light only ever meant "it ran". A number that was right last month can be quietly wrong today. So every so often I ask of each one: what is this actually telling me now?
<!-- src: chapter 12, 12-06 (draft: changing the method changes the metric); chapter 24, 24-16 (draft: a check that never fails stops being a check). The habit in the last sentence confirmed (Ant, 9 Dec) -->

<!-- p: 22-11 | agreed 2026-12-09 -->
Count whatever helps you see the pace. Trust only a few numbers to tell you about value, and expect a person to be behind most of them. And never let a measure of how fast you're going become the thing you're aiming for.
<!-- src: drafter's closing from 22-01 to 22-10. Agreed (Ant, 9 Dec) -->
