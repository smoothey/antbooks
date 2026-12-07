# Chapter 17: What you're actually talking to

<!--
First draft, 27 Nov 2026. Ant's theme (27 Nov 18:11): LLMs, intelligence and sentience and the distinctions, pragmatically; recognising the differences and frictions; when to speak normally and when to tailor the ask. Placed after ch 15 (Ant, 18:11). Source: store r2antbooks notes/interviews/build-the-thing/2026-11-27-theme-what-ai-is.md.
General background on how language models work (17-02) isn't from the store: it's plain, widely known background, kept deliberately simple. Ant to check the wording; any claim beyond it gets a cited source.
Sentience (17-04): say it's an open question; don't settle it.
Gap: a moment Ant was fooled into treating the AI as a person (17-11, answer later).
-->

<!-- p: 17-01 | agreed 2026-12-07 -->
It's very easy to forget what you're talking to. The AI writes like a person. It says "I think". It apologises when it gets something wrong, makes the odd joke, and thanks me for a good idea. It has learnt from an enormous amount of human writing, so of course it sounds human. That's what makes it so pleasant to work with. It's also what makes it so easy to misjudge. One of the most useful things I've learnt is to keep three words apart: language model, intelligence and sentience.
<!-- src: theme note (Ant, 27 Nov 18:11: "AI mimics human traits so closely, it is easy to be fooled that you are dealing with a human"). The examples of human manner are the drafter's: agreed by Ant, 7 Dec -->

<!-- p: 17-02 | agreed 2026-12-07 -->
A large language model is the thing itself. It has been trained on a vast amount of text to predict, again and again, what comes next. That sounds too simple to matter. But done at enormous scale, it turns into something that can explain, reason through a problem, write code and hold a conversation. Nothing in that description says it remembers you, knows what day it is, or wants anything.
<!-- src: general background (not from the store), kept deliberately plain; agreed by Ant, 7 Dec, as is (repeats 16-05/16-19 on purpose, for readers who skip around). Theme note (Ant: "LLMs, Inteligence and Sentience and the distinctions") -->

<!-- p: 17-03 | agreed 2026-12-07 -->
Intelligence is a harder word, and I've stopped arguing about it. Whatever you call it, the AI does things that would look intelligent in a person. In chapter 15 it noticed backups nobody had looked at for seventeen months. But its intelligence is uneven in a way no colleague's would be. The same AI that can untangle three stacked causes of a fault will forget to tell me to fetch the latest code before I deploy, as chapter 18 tells. So I judge it by the result, task by task, not by the word.
<!-- src: chapter 15, 15-10 (draft: six machines unbacked for about seventeen months); store notes/source-material/build-the-thing/2026-11-21-client-azure-ops-ai-usage.md ("An LDAP auth failure turned out to be three stacked causes"); chapter 18, 18-02 and 18-03 (draft: deploying without pulling). "uneven in a way no colleague's would be" is the drafter's: agreed by Ant, 7 Dec -->

<!-- p: 17-04 | agreed 2026-12-07 -->
Sentience is the hardest of the three: whether there's anything it feels like to be the AI. The honest answer is that nobody knows for certain, and serious people disagree. I don't need to settle it to work with it well. What I do need is to stop its human manner from making me assume it has human traits it doesn't. That's where most of the friction comes from.
<!-- src: theme note (Ant: sentience and the distinctions, "pragmatically"). The framing of sentience as an open question is deliberate (briefs.md ch 17): don't claim either way in print -->

<!-- p: 17-05 | agreed 2026-12-07 -->
Here are the differences that have cost me most. It doesn't remember. Unless it's given the context, every new conversation starts from nothing, however friendly the last one was. Chapter 4 asked whether the AI is stupid or just missing context, and most of the time it's the context. It doesn't know what time it is, either. Its picture of the world goes stale inside a single conversation: it doesn't know I've just merged something from my phone, as chapter 18 tells.
<!-- src: chapter 4 (agreed: "Is the AI stupid, or missing context?"); store notes/interviews/build-the-thing/2026-11-22-theme-context.md; chapter 18, 18-04 and 18-05 (draft: the AI's picture goes stale; merging from a phone). "nine times out of ten" replaced by ch 4's own "most of the time" (Ant, 7 Dec) -->

<!-- p: 17-06 | agreed 2026-12-07 -->
It has no feel for its own speed. Left to itself, it plans as though a team of people were doing the work, until it's shown its own pace, as chapter 3 described. It agrees too easily, and the more it knows about you, the more it agrees, as chapter 13 showed. And it sounds just as sure when it's wrong as when it's right. In chapter 15 it reported a job as failed with total confidence, and the job was fine.
<!-- src: chapter 3 (agreed: the borrowed pace); chapter 13 (agreed: AI built to fit your preferences; memory makes it agree more); chapter 15, 15-09 (draft: the false FAILED report) -->

<!-- p: 17-07 | agreed 2026-12-07 -->
None of that makes it less useful. It means the person working with it has to fill the gaps a human colleague would fill without being asked. A colleague would say "hang on, has that been merged?" A colleague would know what day it is. The AI won't, unless you build that into how you work with it.
<!-- src: drafter's synthesis from 17-05 and 17-06; ties to chapter 18 (draft: the habits nobody writes down). Agreed by Ant, 7 Dec -->

<!-- p: 17-13 | agreed 2026-12-07 -->
There's a limit at the other end too. It forgets everything between conversations, but within one, it can only hold so much at once. That space is called its context window, and it's big, but it isn't endless. Well before it's full, things start to slip. An instruction from early in the session gets less weight. A detail you settled an hour ago gets buried under everything since. I call it the context ceiling.
<!-- src: Ant, 2 Dec 11:23 ("note for the book, the context ceiling, how to manage context better"). That quality slips before the window is full: general knowledge, fact-check at SB-17. Context explained in ch 4 (agreed) and the glossary. Store note r2antbooks notes/interviews/build-the-thing/2026-12-02-context-ceiling.md -->

<!-- p: 17-14 | agreed 2026-12-07 -->
My night runs hit it all the time. A session meant to last for hours would stop part way through, saying it had run out of room, anywhere from about twenty minutes to nearly two hours in. Part of the reason was what we loaded before it started. Each run read about a hundred and eighty thousand characters of rules, roughly a short novel, before it had done any work at all. Since then we've cut that to about forty-five thousand, a quarter of what it was. Each run now starts from a short card that says what to read in full, and it reads the rest only when a step needs it.
<!-- src: Jimmy Hub project doc claude/night-utilisation-plan.md, 22 Nov ("`context` ... Since 10 Nov it fired anywhere from 22 to 112 minutes in"; "Each run reads about 180 KB of rules before it starts"; both Charlie Doll shifts "stopped on `context` (session too long) after about 45 minutes"); r2jimmy decision night-utilisation-plan-2026-11-22. "Roughly a short novel" is the drafter's comparison (180 KB is about 30,000 words). Store note r2antbooks notes/interviews/build-the-thing/2026-12-02-context-ceiling.md  Measured 7 Dec (Ant asked): what a Charlie Doll night run reads in full today, per its run card (smoothey/jimmy governance/loops/cards/nightly-charliedoll.md, "Read in full: this card, your project runbook (nightly-charliedoll.md), and merging.md"; CONTRACT.md and nightly-common.md "by section"): card 4,862 + runbook 16,745 + merging.md 19,972 + repo CLAUDE.md 2,826 = 44,405 characters, about a quarter of the 180 KB of 22 Nov. CONTRACT.md and nightly-common.md now split into parts (contract/, common/; about 73 KB and 70 KB in all), read by section. -->

<!-- p: 17-15 | agreed 2026-12-07 -->
Even this book has hit it. The chat I write it in has filled up more than once. When that happens, it carries on from a summary of itself, and a summary keeps the gist and loses the detail. So we have a rule: what's agreed is checked in the chapter files themselves, never taken from a summary of them.
<!-- src: This chat (Jimmy project chat) continued from a summary after running out of context, Nov 2026; Jimmy Hub project doc claude/ant-smoothey-books.md ("Check what's agreed from the paragraph markers in the chapter files, not from this doc"). Store note r2antbooks notes/interviews/build-the-thing/2026-12-02-context-ceiling.md -->
<!-- Ant happy to print that the book's chat ran out of room (7 Dec) -->

<!-- p: 17-16 | agreed 2026-12-07 -->
Managing it comes down to a few habits. Give each session one job, and start a fresh one when the job changes. Finish a long piece of work with a hand-over note, so the next session starts from what matters rather than from everything. Keep standing instructions short, and point to where the rest are kept instead of pasting it all in; we cut each project's standing instructions to about four lines, with the rest in a rules page they point to, for exactly that reason. Give each project its own chat, so one project's history isn't eating another's room. And keep the truth outside the conversation, in the store, so nothing important lives only in the AI's head.
<!-- src: Ch 5 (agreed: relay shifts and hand-overs); ch 23, 23-11 (fresh sessions with a good hand-over); r2jimmy decision scheduling-off-desktop-2026-11-29 and claude/scheduling-off-desktop.md ("Project instructions to about four lines; rules in governance/projects/<name>.md", JM-620; modular prompts, JM-617); ch 28 (each project has a chat of its own); ch 4 (agreed: one place for the truth). Store note r2antbooks notes/interviews/build-the-thing/2026-12-02-context-ceiling.md  Updated 7 Dec: done. The Jimmy Hub Project instructions are four lines pointing to claude/rules.md; masters in smoothey/jimmy governance/projects/instructions/<name>.md. -->

<!-- p: 17-08 | agreed 2026-12-07 -->
So when do I just talk to it, and when do I change how I ask? My rule has two halves. The first is about the job. When I'm thinking, exploring an idea or making a decision, I talk normally, as I would to a colleague. I ask it to interview me, to argue the other side, to walk me through something. When it has to do work without me there, I tailor the ask: precise, written down, and something it can check. That's why the night runs read written rules before they start, and why the instructions say "check it live, not from memory".
<!-- src: theme note; Ant, 27 Nov 18:11 (picked both suggested rules: "Talk normally to explore and decide; tailor (precise, written down, checkable) when it has to do the work unattended", Claude's wording chosen by Ant); chapter 13, 13-13 (agreed: asking it to argue the other side); chapter 27 (draft: interview me, walk me through); smoothey/jimmy CLAUDE.md (check a pull request's state on GitHub now, never from memory); governance/loops/CONTRACT.md (runs read their runbook first) -->

<!-- p: 17-09 | agreed 2026-12-07 -->
The second half is about who's listening. I talk normally to the main assistant I work with every day. When it's another AI, or a tool, the ask gets short and literal. Chapter 20 tells how the image tool refused long, careful prompts, and did what it was asked with one line. That isn't rudeness. It's speaking the language the listener actually understands.
<!-- src: Ant, 27 Nov 18:11 (picked "Talk normally to the main assistant; tailor short and literal when it's another AI or a tool", Claude's wording chosen by Ant); chapter 20, 20-08 (draft: Gemini refused long prompts; one-liners went through). "That isn't rudeness" is the drafter's -->

<!-- p: 17-10 | agreed 2026-12-07 -->
The best tailoring I've done is telling the AI what good looks like, in a form it can check. In chapter 12, version one of 3D Jimmy ticked every box I'd asked for and still looked wrong. The fix was a test anyone could apply: in a still, could you take him for the drawing at a glance? Once that test was written down, the AI had something to aim at that wasn't my mood.
<!-- src: chapter 12, 12-04 and 12-05 (draft: the test; the goal as first phrased). "that wasn't my mood" is the drafter's: agreed by Ant, 7 Dec -->

<!-- p: 17-11 | draft 2026-11-27 -->
[A moment you treated the AI like a person and it cost you, in your words.]
<!-- q: SB-6 17-11: a time you caught yourself treating the AI as if it were a person (assuming it remembered, trusting its tone, being polite instead of precise) and it cost you something -->

<!-- p: 17-12 | draft 2026-11-27 -->
So I try to treat it as what it is. Not a person, and not a calculator either. Something new, that's brilliant at some things, blind to others, and very good at sounding like one of us. The better I know where the differences are, the less they trip me up, and the more of its real ability I get to use.
<!-- src: drafter's closing. Ant to agree -->
