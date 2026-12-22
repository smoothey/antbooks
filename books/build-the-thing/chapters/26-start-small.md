# Chapter 26: Start small: one loop, one record, one rule

<!--
Written fresh for the reader (outline). Ant's own advice to someone starting is still a gap (briefs.md ch 26; SB-6): see the q markers. The appendix (starter kit) holds the templates; this chapter says what to do with them, and in what order.
-->

<!-- p: 26-01 | draft 2026-12-21 -->
If you've read this far, you may be thinking that this is all very well for someone with seven projects, a hub, three brokers and a cat. It didn't start like that. The first night run lasted less than an hour. Everything else in this book was added one piece at a time, each piece because the last one had shown a need for it. You can start the same way, this week, with three things: one record, one loop and one rule.
<!-- src: chapter 5, 05-01 (agreed: "The first night run, on 18 October, lasted less than an hour"; seven projects); chapter 11 (draft: layered on as the need shows); chapter 8 (agreed: two brokers) -->
<!-- rev: 2026-12-21, Opus 5.6 review: count from the 10 Dec consistency check; confirm the number at the final pass or say "a few brokers" -->

<!-- p: 26-02 | draft 2026-11-25 -->
The record comes first, because everything else depends on it. It's a place, outside any chat, where the truth about your work lives: what you want done, why, and where each piece stands. It can be a plain text file. It doesn't need to be clever. What matters is that it isn't the AI's memory, which you can't fully see, and it isn't a chat, which starts empty next time. Chapter 4 is the long version of why.
<!-- src: chapter 4 (agreed: the store; "is it stupid, or has nobody given it the right context?"; value hidden in memories the user can't see; context starts empty in each new chat, glossary) -->

<!-- p: 26-03 | draft 2026-11-25 -->
Start the record with a short list of things you'd like done. For each one, write a line on what it is, a line on why it matters, and a line on what finished looks like. That last line is the one people skip, and it's the one the AI needs most. "Tidy the photos" is a wish. "Every photo from October is in a folder named by shoot, and there are no duplicates" is something a machine can do, and check that it did.
<!-- src: drafter's advice; the shape follows the store's backlog records (title, why, how; r2antbooks backlog SB-1 to SB-18 as seen 25 Nov) and the starter kit's backlog record (outline, appendix). The photo example is an illustration -->

<!-- p: 26-14 | draft -->
How do you pick which job to hand over first? I've used the same test since long before AI. First: will automating it take longer than just doing it? If not, automate it. If it will, it can still be worth it, for any of three reasons. Will I learn something from building it? Will any of what I build be reusable, which is a good argument for building in small pieces? And will I need to run it again, for this job or one like it? The classroom set-ups and the audit tool in chapter 1 both passed that test.
<!-- src: Ant, 29 Nov 02:33 (b: "Is it going to take longer to automate than it would take to do the task." c: "If it is, is it worth it ... c1) Will I learn anything from doing it? c2) Will any of my code be reusable (strong case for a modular approach) c3) Will I need to run this again either for the same task or similar tasks."); 02:38 ("My pre AI automation stories are largely contained in my assessment criteria"); chapter 1 (agreed: the classroom binder and the scriptable disk-copying tool; the audit tool) -->

<!-- p: 26-15 | draft -->
There's a fourth reason I don't always admit to: it's fun. I started out as a programmer, and programming is really just making something happen without a person doing every step. That's not a bad definition of automation, either. Pressing a button and watching it all happen gives me the same pleasure as watching a line of dominoes fall, each one setting off the next until the pattern is complete.
<!-- src: Ant, 29 Nov 02:33 (a: "It's actually fun for me, I started out as a programmer and fundamentally that is making something that happens where a human doesn't have to do all the steps, which I'd also argue is a pretty good definition of automation. Things happening after clicking a button is a very similar satisfaction as seeing a dominoe get knocked over spawning chain reactions that create beautiful patterns" ... "we defo need to polish this wording"). Wording polished as asked; Ant to agree -->

<!-- p: 26-04 | draft 2026-12-21 -->
The loop comes second. A loop is a job that runs on a schedule without you, does one thing, and writes down what it did. Make your first one modest. It could read your record each evening, pick the top item that it can safely do alone, do it, and write a short report. Or it could do no building at all, and simply read the record each morning and tell you what's stuck. One of my own earliest loops does exactly that: a morning brief that reads the night's reports and writes me one page.
<!-- src: chapter 2, 02-11 (agreed: the first morning brief, 06:14, one page); glossary needs "loop" (briefs.md ch 1 polish note: "loop" needs a glossary entry; added with this chapter). "My first useful loop" is the drafter's framing: the brief wasn't the very first loop (nightly loops existed before 18 Oct, jimmy-hub-first-chats note). Ant to check -->
<!-- rev: 2026-12-21, Opus 5.6 review: the night runs came before the brief, so "first" was wrong -->

<!-- p: 26-05 | draft 2026-11-25 -->
However small it is, set it up so that it proposes and you accept. If it writes code, its work goes on a pull request. If it writes anything else, it goes somewhere you'll look before it reaches anyone else. Then read every report it writes for the first week, all the way through. That's how you learn what it does when you're not watching, and it's cheaper to learn it now than later.
<!-- src: chapter 5, 05-06 (agreed: "nothing a night run builds reaches the real thing until I've seen it"); chapter 2, 02-11 context (Ant read every line of the first brief, 02-12: "I read every line") -->

<!-- p: 26-06 | draft 2026-11-25 -->
The rule comes third, and the best first rule is a "never". What must this never do? Never publish. Never spend money. Never touch these folders. Never put this person's name anywhere. Write it down in the place the loop reads before it starts work, not in a separate file it might never open. Chapter 10 is the story of what happens when a rule lives in the wrong place.
<!-- src: chapter 10 (draft, 10-05: "The thing that kept making the mistake never read the place where the lesson was kept"; 10-07: the rule moved into the Project instructions every chat reads first); smoothey/antbooks CLAUDE.md "Never" list (the shape); starter kit "never" list (outline, appendix) -->

<!-- p: 26-07 | draft 2026-11-25 -->
Then let it run, and resist the urge to build more. A week is enough to show you a lot. Some nights it will do more than you expected. Some nights it will stop for a reason you'd never have guessed. Each time something goes wrong, fix the cause and write one line about what you changed. That line is your first lesson. When the same thing goes wrong twice, look at where that lesson lives, and move it somewhere the loop will read it.
<!-- src: chapter 10 (draft: logging a lesson isn't learning it; 10-11: a lesson isn't learnt until it changes what the next run reads, a check, or the tool); chapter 6 (agreed: a limit he didn't know about) -->

<!-- p: 26-08 | draft 2026-11-25 -->
After a week or two, you'll know something no book can tell you: how much your loop actually gets done in a night. Write that down. It's your own pace, and it's worth more than any estimate. The AI will plan in a human team's weeks until you give it a better number. Chapter 3 is about that borrowed pace, and how much changed once we measured our own.
<!-- src: chapter 3, 03-10 (agreed: "we stopped borrowing a pace and made our own"); theme note 2026-11-21-theme-pace-anchoring ("measure your own pace, don't borrow one") -->

<!-- p: 26-09 | draft 2026-11-25 -->
Only then add the next piece, and only the one that hurts most. If you keep forgetting why you decided something, start writing decisions down. If the loop keeps running out of things it's allowed to do, write more items, or let it suggest some. If you find yourself checking ten places every morning, that's when a page that gathers everything starts to earn its keep. My Hub came about that way. It wasn't the first thing I built. It was the answer to having too many places to look.
<!-- src: chapter 11 (draft: practices layered on as the need shows); chapter 5, 05-09 (agreed: the "empty" stop); chapter 2 (agreed: the Hub, a home page where I could see every project). "It was the answer to having too many places to look" is the drafter's reading of ch 2: Ant to confirm -->

<!-- p: 26-10 | draft 2026-11-25 -->
There are two things I'd avoid at the start. The first is building the big system first. A hub with nothing feeding it is just a nice page. The second is giving the loop every power on day one. Let it read before it writes, and write before it publishes. Each new power is a decision, and it should feel like one. Chapter 8 is how I handle the powers that matter, and chapter 15 is about why I still hold some of them back.
<!-- src: chapter 8 (agreed: brokers and approvals for merges, spend and infrastructure; 08-13: chapter 15 explains why Ant keeps the friction); briefs.md ch 15 (holding back on access). Cross-reference to ch 15 to check once ch 15 is drafted -->

<!-- p: 26-11 | draft 2026-11-25 -->
You don't need my tools to do any of this. You need an AI that can run on a schedule, read and write files, and leave you a report. Several can, and by the time you read this there will be more. The particular product matters far less than the three pieces and the order you add them in. The appendix has a template for each one, ready to copy: a record, a night run, a lesson, and a never list.
<!-- src: drafter's advice; outline, appendix: starter kit (a contract page, a backlog record, a lesson record, a night run, a "never" list). Deliberately names no product -->

<!-- p: 26-12 | draft 2026-11-27 -->
If a friend asked me tomorrow how to start, I'd tell them this. Pick one job that annoys you every week, and get an AI to do it with you. Build the system around it later. That's how it began for me. The firewall changes in chapter 1 were that job: they came round again and again, and each one took me hours. Writing down how they should be done was the first piece of all this, long before there was anything to call Jimmy.
<!-- src: notes/interviews/build-the-thing/2026-11-27-sb6-answers.md (19-12: Ant picked the suggested answer "Pick one job that annoys you every week and get AI to do it with you; build the system around it later"; follow-up: his own first annoying job was the firewall requests); chapter 1, 01-13 (agreed: a change could take a few hours; he wrote down how the work should be done). "came round again and again" is the drafter's: Ant to check -->

<!-- p: 26-13 | draft 2026-11-25 -->
One record, one loop, one rule. It sounds like too little to matter. But each of them compounds. The record gets truer every night. The loop gets a little better with every lesson that's moved to where it's read. The rule list grows by one line each time something surprises you. That's the whole idea of this book, at the size of a single evening's set-up.
<!-- src: chapter 3 (agreed: what compounds is rules, tools, records; not effort); outline ch 3 -->
