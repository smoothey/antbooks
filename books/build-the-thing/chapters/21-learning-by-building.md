# Chapter 21: Learning by building

<!--
First draft, 27 Nov 2026 (Ant's pick from the content brainstorm, 17:25). Sources: Ant in the Jimmy project chat, 26 Nov (late: "enjoying learning through the Wall graphics work"); project docs claude/wall-space-theme.md, claude/jimmy-9.md; r2jimmy decisions sprint-2026-11-25-pods, sprint-2026-11-25-idles-3, own-photo-models-2026-11-21, togmatic-runs-build-live-coaching-2026-11-02; Ant's notes on the camera app (Nov 2026: no camera yet; wants a Canon). The craft business named only as "a craft business I run" (Ant, 27 Nov 17:25).
Gaps for Ant at 21-07.
-->

<!-- p: 21-01 | agreed 2026-12-07 -->
Some of the deepest learning I've done since September started as play. The graphics on the Hub's Wall began as a bit of whimsy. They were also an excuse: a reason to learn more, and to look into areas I'd never explored properly. Late one night in November, deep in another round of them, I noticed I was enjoying the work for a reason I hadn't expected. It wasn't only the result. It was what I was picking up on the way.
<!-- src: store notes/interviews/build-the-thing/2026-11-27-learning-by-building-and-dan.md (Ant, 17:43: "The Wall's space graphics started a bit of whimsey and a premise to learn more and explore areas I hadn't explored as fully"; "seriously deep learning can come from play"); Ant, Jimmy project chat, 26 Nov late (enjoying learning through the Wall graphics work). Replaces the drafter's "more new things in the last two months than in the five years before" -->

<!-- p: 21-02 | agreed 2026-12-07 -->
The Wall is a page on the Hub that shows everything that's going on, as space. Each project is a planet. The computers doing the work are satellites that fly out and circle the planet they're working for. Jimmy sits in the middle, lighting the planets. The sky changes with the hour, like the sky over London through the day. I'd never built anything like it. I knew how a star field is drawn, how light falls on a sphere, and how to make a sky change gradually rather than jump. But I'd never done any of them for real, and if I'd had to code them myself, I couldn't have justified the time.
<!-- src: Ant, 25 Nov (space theme: projects as planets, runners as satellites flying out to circle the planet they work for, planets lit from Jimmy in the middle, the sky changing with the hour); Ant, 26 Nov (an all-day London sky colour); Ant, 27 Nov ("wants the sky to change gradually, never cut over"); project doc claude/wall-space-theme.md. Ant, 7 Dec 17:22: "I do know all of those things - but I've never implemented them and if I'd had to code them myself I couldn't justify the time/effort" -->

<!-- p: 21-09 | agreed 2026-12-07 -->
Then something I hadn't planned happened. The Wall stopped being a toy. It's becoming my main workspace, with the monitoring rolled into the same screen. When something on it needs fixing, I can start the fix from there, and it hands straight over to the Cockpit. That's now faster than doing the same job in Claude's desktop app, and it uses far fewer tokens. A thing I built to learn on is turning into the thing I work in.
<!-- src: store notes/interviews/build-the-thing/2026-11-27-learning-by-building-and-dan.md (Ant, 17:43: "in doing so the Wall is becoming my main workspace and monitoring rolled into one, using the fix functionality and integration with the cockpit is now becoming faster than doing it in Claude desktop and is much more token efficient"); Ant, 24 Nov (the Wall's "Investigate" button on Jimmy's thoughts); chapter 31 (draft: the Cockpit).  "the desktop app" (Ant, 27 Nov 17:48). New id 21-09 (after 21-02) -->

<!-- p: 21-03 | agreed 2026-12-29 -->
3D Jimmy taught me more. I now know what a rig is: the bones and controls that move a 3D model. And I know why the model needs one closed skin before it will bend. I know that fur drawn live, as the model moves, is usually a trick: layers of shells drawn one over another. I know what a range-of-motion test is, putting the model through every pose to check it bends properly, because version ten had to pass one before anything pretty went on. None of those were on my list of things to learn. I learnt them because I needed the words to steer.
<!-- src: claude/jimmy-9.md (one closed skin; Rigify's cat skeleton; "soft layered fur drawn by the web viewer (shell fur, a well-known cheap trick for real-time fur)"; the range of motion test); chapter 20 (draft: version nine). "I learnt them because I needed the words to steer" agreed (Ant, 7 Dec) -->
<!-- rev: P9: version nine never reached its pose test; version ten did; agreed by Ant, 29 Dec 2026 17:51 -->

<!-- p: 21-04 | agreed 2026-12-07 -->
That's how the learning happens. You ask for something. It comes back wrong. To say why it's wrong, you need a word you didn't have, and the AI gives you that word along with the fix. Chapter 12 was about steering. This is what steering teaches you. The next time, you can ask for the right thing first.
<!-- src: chapter 12 (draft: driving, or being driven; the test anyone can apply). Drafter's synthesis agreed; moved to follow 21-03 (Ant, 7 Dec) -->

<!-- p: 21-10 | agreed 2026-12-07 -->
What I learn in one place turns up in another. On the Roblox game, I learnt how to connect the AI to a program on my own computer, through an MCP server like the one in chapter 2, so it could work that program directly. We took that set-up across to the 3D work on Jimmy. Then I noticed that several chats could be using it at once and treading on each other's work, so we added a lock: one chat at a time. Next we copied the whole set-up onto my second PC. That raised the next problem. The 3D models and other files couldn't just live on one computer, and they needed keeping safe. None of it was planned. Each step came out of the one before.
<!-- src: store notes/interviews/build-the-thing/2026-11-27-learning-by-building-and-dan.md (Ant, 17:43: "Some of what I learnt from Robyn's Roblox graphics and AI fed into my 3d work"; 17:47: "the setup how to set up an MCP server, we took that and developed a lock idea when I identified I could have multiple chats interfering with each other, we then duplicated the setup on Balrog, we then realised the assets couldn't just live on one computer (and also needed to be preserved)").  The MCP server was for Blender (Ant, 27 Nov 17:48). "MCP server" is explained in chapter 2; points back to it (Ant, 7 Dec). PC name left out. Last two sentences agreed (Ant, 7 Dec) -->

<!-- p: 21-11 | agreed 2026-12-07 -->
The way I work with the tools grew up too. At first, the AI wrote the prompts and I pasted them into Gemini myself. Now it drives Gemini directly, in my browser, while I watch and step in. That's chapter 20's idea of one AI driving another. I only got there because I'd done it the slow way first, and learnt what good looked like.
<!-- src: store notes/interviews/build-the-thing/2026-11-27-learning-by-building-and-dan.md (Ant, 17:43: "We went from you giving me prompts to paste into Gemini, to you driving Gemini itself"); claude/jimmy-9.md ("Gemini in Ant's Chrome, Create image tool", 27 Nov 15:00); chapter 20, 20-07 (draft: using one AI to drive another). Last sentence agreed; Gemini named (Ant, 7 Dec). New id 21-11 (after 21-04) -->

<!-- p: 21-05 | agreed 2026-12-07 -->
Sometimes I build the tool before I've learnt the craft at all. The camera coaching app is meant to help me be a better photographer, and to act as an assistant on a shoot. I started building it before I owned a camera. I still don't have one. I'll pick up a Canon when I can. By then, the app will already know more about coaching than I do about photography, and I'll learn photography with it.
<!-- src: Ant's notes on the camera app (Nov 2026: "Wants Togmatic to help him (and potentially others) be a better tog, and to work as a shoot assistant"; "Doesn't have a camera yet; wants to pick up a Canon when he can to get started"); r2jimmy decision togmatic-runs-build-live-coaching-2026-11-02 (night runs build new live coaching features every night). "I still don't" true on 7 Dec: check before print. Last sentence agreed (Ant, 7 Dec) -->

<!-- p: 21-06 | agreed 2026-12-07 -->
The same goes further out. We're training AI models of our own on my photos, a field I'd never have touched in my spare time. Chapter 31 says why we're doing it. And a craft business I run is next in line for a website with a shop. That means learning how an online shop takes payments properly, which I've never had to know.
<!-- src: r2jimmy decision own-photo-models-2026-11-21; chapter 31, 31-09 (draft: why own photo models); Ant's notes on the craft business (Nov 2026: one of its first asks is a new website; an online shop on his Azure; would prefer Square for payments). Named only as "a craft business I run" (Ant, 27 Nov). Last sentence agreed (Ant, 7 Dec) -->

<!-- p: 21-07 | agreed 2026-12-07 -->
Does the learning stick? I'm honestly not sure yet. I can ask for a closed skin and know what I'll get. But I couldn't build one by hand. Maybe that doesn't matter. Most of what I learnt in my career, I learnt the same way, by needing it for a job. The difference is that the job used to have to be one I was paid for. Now it can be anything I'm curious about.
<!-- src: drafter's reading; chapter 1 (agreed: learning on the job across a career). Agreed as his view (Ant, 7 Dec) -->

<!-- p: 21-08 | agreed 2026-12-07 -->
That's chapter 1's ceiling again, seen from a different side. Every word I learn widens what I can ask for, and every new thing I can ask for is a new thing I can build. Nothing I learnt was wasted, even the parts that looked like messing about. All knowledge and experience have value. You just have to learn to recognise it. And some of the deepest learning comes from play.
<!-- src: store notes/interviews/build-the-thing/2026-11-27-learning-by-building-and-dan.md (Ant, 17:43: "All knowledge and experience have value, you just have to learn to recognise it, and seriously deep learning can come from play"); chapter 1 (agreed: "where is the ceiling, really?"). "Nothing I learnt was wasted, even the parts that looked like messing about" agreed (Ant, 7 Dec). Overlap with 31-12 checked: different angle -->

