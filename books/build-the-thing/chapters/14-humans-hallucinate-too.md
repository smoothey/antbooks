# Chapter 14: Humans hallucinate too

<!-- Drafted 29 Nov 2026 from Ant's notes of 29 Nov (02:06 to 02:33). Store: notes/interviews/build-the-thing/2026-11-29-check-your-own-work.md and 2026-11-29-right-tools-and-automation-first.md. The client story is anonymised: no client, colleague or employer names, no addresses. Interview questions a to d are on SB-6; their answers will deepen 14-03 and may add a paragraph after it. -->

<!-- p: 14-01 | agreed 2026-12-07 -->
Chapter 13 was about the AI agreeing with you too easily. This chapter is the other half of that. You can be just as wrong, and you're harder to catch, because you believe yourself. My rule of thumb is blunt: other people's bullshit is dangerous, but believing your own is deadly. This is where that comes from.
<!-- src: Ant, 23 Nov ("other peoples bullshit is dangerous, believing your own is deadly"); Ant, 28 Nov ("bullshit" can go in, the line to be expanded on); Ant, 29 Nov 02:19 (chapter idea: "Don't believe your own bullshit - humans can hallicinate too!"). Overlap: the closing chapter's c-05 also uses the rule; keep it in full here and let c-05 point back -->

<!-- p: 14-02 | agreed 2026-12-07 -->
When something breaks, the first question I ask isn't whose fault it is. It's whether it was mine. Check your own work before you blame someone else's. That goes for people, and it goes for the AI. When an answer comes back wrong, I ask whether the AI got it wrong, or whether I asked the wrong question, or didn't give it enough to go on.
<!-- src: Ant, 29 Nov 02:06 ("check your own work before you blame someone elses - it applies to AI too. Is it the AI's mistake or is it yours. Also in Human to Human interaction") -->

<!-- p: 14-03 | agreed 2026-12-07 -->
It isn't a habit I picked up from AI. I've worked this way for as long as I can remember, and it comes down to two things. I always want to understand. And I try not to be wrong, knowing full well that sometimes I will be. Being able to take that, and carry on, is a skill in its own right.
<!-- src: Ant, 29 Nov 02:06 ("this has always been my approach even before AI came along, fundamentally it is a combination of a) I always want to understand. b) I try not to be wrong (though it is inevitable and being resilient to that is a skill in itself)") -->
<!-- SB-6 14 a to c dropped by Ant, 7 Dec: paragraph stands as is -->

<!-- p: 14-04 | agreed 2026-12-07 -->
What AI has changed is the cost of checking. It used to take time, so it was tempting to skip it. Now, with an AI and permission to use it, checking my own work is close to free. There's no longer a good excuse not to. So I check more than I used to. My default now is to get the AI to write a discovery script first: a small script that looks at how things really are, to confirm the current state and to test my theory, before anyone changes anything.
<!-- src: Ant, 29 Nov 02:06 ("if you have AI and the consents to use it available - it's truly trivial to check you own work") -->
<!-- src: Ant, 7 Dec 15:05, answering SB-6 14 d ("Yes I will check with AI, and often default to getting AI to write discovery scripts to both confirm the current state and test my hypothesis") -->

<!-- p: 14-05 | agreed 2026-12-07 -->
The clearest time I did this was for a client of a company I used to work for. My team had built them a service that checks sign-ins to their network: two servers in the cloud that let each device prove who it is with a certificate, a kind of digital ID card. It worked. Then it stopped. First the servers lost their way out to the internet, then sign-ins started failing. A colleague suspected our servers.
<!-- src: store note 2026-11-29-check-your-own-work.md (Ant's own notes from the time, Aug to Sept 2026: RADIUS servers in Azure, certificate sign-in, outbound loss, then failing sign-ins, a colleague suspected the servers). Anonymised -->

<!-- p: 14-06 | agreed 2026-12-07 -->
Before pointing anywhere else, we checked our own work. With me steering, the AI wrote discovery scripts to see whether anything in our setup had drifted from how we'd built it. Nothing had. We checked the settings and the logs. Then it wrote the scripts that recorded the network traffic as it reached our servers.
<!-- src: Ant, 29 Nov 02:19 ("One of the first things we did is run scripts to see if there was any config drift- there wasn't. I steered the AI to generate the scripts, we checked both the configuration and the logs. The AI made the scripts we used to capture the network logs.") -->

<!-- p: 14-07 | agreed 2026-12-07 -->
The recording told the story. Our servers answered everything they received, within milliseconds. Every sign-in stopped at the same step: the moment the device sends its certificate. That message was too big to travel in one piece, and the pieces never arrived. Not one. Our servers weren't dropping it. Something on the way was.
<!-- src: store note (capture: every attempt stops before the client's certificate packet, about 1,936 bytes, needing fragmentation; zero fragments in the capture; the server answers everything it receives within milliseconds) -->

<!-- p: 14-08 | agreed 2026-12-07 -->
Then came the part nobody had told us. The client had had an outage, switched over to a backup connection, and was still running on it. Nobody had passed that on: not to me, not to our support team, not to the network specialists who looked after them. Just like an AI without the right context, all of us were troubleshooting with one hand tied behind our backs. It's chapter 4's question again, turned round: were we being stupid, or had nobody given us the right context?
<!-- src: Ant, 29 Nov 02:19 ("they'd failed over to a backup connection after an outage and were still running on it - this context hadn't been provided to me, nor our Cloud Support Team, nor our Networking SMEs that supported the client. Just like AI it severely hampered our ability to effectively troubleshoot"); chapter 4, 04-01 (agreed) -->

<!-- p: 14-09 | agreed 2026-12-07 -->
Because the scripts had been built for exactly that one problem, I had evidence, not a hunch. So I could go to the client and say it flatly: something has changed, and it isn't our service. What changed around the time this started?
<!-- src: Ant, 29 Nov 02:19 ("by being able to approach and evidence with the scripts AI had built -specific to this exactly one problem, I was able to approach the customer and flatly say - something must have changed and it wasn't the PKI conflict - what changes have occured in the timeframe of this issue"); "PKI conflict" read as "our service": confirmed by Ant, 7 Dec -->

<!-- p: 14-10 | agreed 2026-12-07 -->
The AI did more than gather the evidence. It turned raw network logs, which almost nobody can read, into diagrams and plain explanations. It helped me draft the emails, and it suggested checks the network specialists could run to test what we thought was happening. Without it, I'd have spent weeks going back and forth, gathering the evidence and writing the scripts by hand.
<!-- src: Ant, 29 Nov 02:09 ("taken information that a human would struggle to understand (raw network logs) and using AI to generate diagrams and content to explain it directly. We cut through weeks of two and fro"); 02:19 (drafted emails, explainers, suggested avenues for the network SMEs; "this could have taken weeks mainly in two and from and me having to manually gather evidence to support my case, or making scripts by hand") -->

<!-- p: 14-11 | agreed 2026-12-07 -->
Then I handed it over. I emailed our cloud support team, then rang them and talked it through. They agreed with what we'd found, and took it to the client and the network team with the evidence and explanations we'd made, needing very little more from me. Strictly, the outage wasn't ours to fix. We helped anyway, because it was the right thing to do.
<!-- src: Ant, 29 Nov 02:09 ("I called our Cloud Support team after emailing them and explained it in person, they agreed with the assessment and ran with both challenging the client and the network team with the evidence and content we provided with minimal additional support from myself"); 02:06 ("but we helped anyway because it was the right thing to do!") -->

<!-- p: 14-12 | agreed 2026-12-07 -->
The same goes when the AI is the one I want to blame. Often, when it's taken the long way round, the cause has been on my side: a tool I hadn't told it to use, or a rule I hadn't written where it would read it. Chapter 30 has an example, from the same night I wrote this chapter.
<!-- src: Ant, 29 Nov 02:33 ("This stuff isn't because my AI is dumb, it's because I've yet to set up my skills, project instructions, governance etc to ensure it happens the most efficient way"); chapter 30, 30-18 (draft: the Blender MCP, 29 Nov) -->

<!-- p: 14-14 | draft -->
Hallucinations don't care where they come from. A confident claim that's wrong does the same damage whether a chatbot made it up or a person did, and people swallow both. I'd go further. People accepting confident nonsense, whoever it comes from, is the only explanation I have for Donald Trump still being in power as this book comes out.
<!-- src: Ant, 29 Nov 21:46 ("a wry point on people mistakingly accepting hallucinations regardless of whether they come from a human or AI is the only reason Trump is still in power at the time of publishing"). Ant's opinion, in his voice. Check at publish time that it's still true (SB-17) -->
<!-- q: SB-6 14-14: Ant to confirm placement (here, before the closing line, or in ch 16 next to 16-11). Political point: Ant is happy to lose those readers (29 Nov 21:48: "I don't want any money from an idiot that still supports Trump"); not for print unless he says so -->

<!-- p: 14-13 | draft -->
If you believe your own bullshit, and you're not prepared to challenge your own assumptions, what you build with AI will suffer from the echo chamber of your ego. The AI will agree with you. Make sure you don't always agree with yourself.
<!-- src: Ant, 29 Nov 02:33 ("If you believe your own bullshit and are not prepared to challenge your own assumptions, what you build with AI will suffer from the echo chamber of your ego"); last two sentences the drafter's, linking back to ch 13 -->
