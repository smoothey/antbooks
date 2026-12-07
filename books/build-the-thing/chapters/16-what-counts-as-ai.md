# Chapter 16: What counts as AI?

<!-- Drafted 29 Nov 2026 from Ant's idea (29 Nov 21:27; placement agreed 21:30). Store: notes/interviews/build-the-thing/2026-11-29-what-is-ai-and-ethics.md. Ant will expand after this first draft ("I have a lot to say myself"). General-knowledge explanations to be fact-checked at the consistency pass (SB-17). -->

<!-- p: 16-01 | agreed 2026-12-07 -->
Most of this book uses one kind of AI. But the word covers a whole family, and most of the family has nothing to do with chatbots. Before the next chapter looks at what you're actually talking to in a chat, it's worth a step back to see the rest of it.
<!-- src: Ant, 29 Nov 21:27 ("A discussion about what is AI (LLMs, machine learning, genetic algorithms are overdue some attention)"); ch 17 (draft) -->

<!-- p: 16-12 | agreed 2026-12-07 -->
The name is younger than you might think. In the summer of 1955, four researchers wrote a proposal for a two-month study at Dartmouth College the following year, and it's where the phrase "artificial intelligence" first appears. Their bet was that every part of learning, or anything else we call intelligence, could be described precisely enough for a machine to copy it. Seventy years on, we're still finding out how right they were.
<!-- src: McCarthy, Minsky, Rochester and Shannon, "A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence", 31 Aug 1955 (jmc.stanford.edu/articles/dartmouth/dartmouth.pdf): "every aspect of learning or any other feature of intelligence" can in principle be described so a machine can simulate it; Dartmouth, home.dartmouth.edu/about/artificial-intelligence-ai-coined-dartmouth (term coined at Dartmouth). Who coined it isn't confirmed from McCarthy's own words, so the paragraph doesn't say. Researcher brief 29 Nov -->

<!-- p: 16-13 | agreed 2026-12-07 -->
Since then, the word has kept moving. The computer scientist Larry Tesler put it neatly around 1970: intelligence is whatever machines haven't done yet. Once a machine can do something, it stops counting. When a computer beat the world chess champion in 1997, it was front-page news. Now nobody calls a chess program clever. Keep that moving line in mind for the rest of this chapter.
<!-- src: Larry Tesler's own CV page (nomodes.com/larry-tesler-consulting/adages-and-coinages): "Intelligence is whatever machines haven't done yet." (about 1970; he notes it's usually misquoted as "AI is whatever hasn't been done yet"). Don't attribute "as soon as it works, no one calls it AI" to McCarthy: unconfirmed (Quote Investigator, 20 Jun 2024). Chess (Ant chose the concrete version, 7 Dec): IBM's Deep Blue beat world champion Garry Kasparov, 11 May 1997 (IBM history page ibm.com/history/deep-blue); front page of the Los Angeles Times, 12 May 1997 (rarenewspapers.com item 725941); New York Times, 12 May 1997, "IBM Chess Machine Beats Humanity's Champ" -->

<!-- p: 16-02 | draft -->
The oldest member is a set of rules written by hand. Someone decides exactly what the program should do in each case, and it does that, every time. A chess program that searches through moves, or an old spam filter that bins anything with certain words in the subject: plenty of what was once called AI worked like this. Nothing is learnt. If the rules are wrong, it's wrong the same way forever.
<!-- src: general knowledge (rule-based systems); fact-check at SB-17 -->

<!-- p: 16-14 | draft -->
The law now agrees that this kind doesn't count. The European Commission's guidance on the EU's AI law says systems that only follow rules written by people aren't AI. One of its examples of something that falls outside is a chess program that searches through moves. So are spreadsheets and database filters.
<!-- src: European Commission, Guidelines on the definition of an AI system, C(2025) 5053 final, 29 Jul 2025 (ai-act-service-desk.ec.europa.eu, PDF): not binding; excludes "systems that are based on the rules defined solely by natural persons"; a "chess program using a minimax algorithm" is named as outside; basic data processing (spreadsheets, database filters) excluded -->

<!-- p: 16-03 | draft -->
Machine learning turns that round. Instead of writing the rules, you give the program examples and let it work out its own. Show it thousands of photos marked "cat" or "not cat", and it learns to tell them apart. The rules it ends up with are millions of numbers that nobody wrote and nobody can easily read. Most of the AI in everyday things over the last decade, from recommendations to unlocking your phone with your face, works this way. It's only as good as the examples it learnt from.
<!-- src: general knowledge (supervised machine learning); fact-check at SB-17 -->

<!-- p: 16-15 | draft -->
You've probably used machine learning several times today without calling it AI. Gmail's spam filter learns from what it sees, and Google says its protections block more than 99.9 per cent of spam, phishing and malware. An iPhone recognises your face using machine learning. Google Maps learns traffic patterns to guess when you'll arrive. Your bank scores every card payment for fraud in a fraction of a second. In one survey, only about half of Americans knew a spam filter used AI, and fewer than a third spotted all six everyday uses they were shown.
<!-- src: Google Workspace blog, 6 Feb 2019 (ML and other protections block "more than 99.9 percent" of spam, phishing and malware; figure kept as a figure: exact); Apple Support 102381 ("Face ID uses the TrueDepth camera and machine learning"); DeepMind blog, 3 Sep 2020 (Maps "uses machine learning to combine live traffic conditions with historical traffic patterns"); Mastercard press release, 1 Feb 2024 (Decision Intelligence scores transactions in under 50 milliseconds); Pew Research Center, 15 Feb 2023 (survey Dec 2022, 11,004 US adults: 30% identified all six uses; spam filter 51%). Researcher brief 29 Nov -->

<!-- p: 16-04 | draft -->
Genetic algorithms borrow from evolution, and they're overdue some attention. You start with lots of random attempts at an answer and a way of scoring each one. Keep the best, mix them together, change a few at random, and score the new generation. Repeat a few thousand times. They're useful when you can tell a good answer when you see one but can't work out how to build it. NASA used one to design an aerial for three small satellites launched in 2006: an odd, bent shape no engineer would have drawn, which did the job. It was the first hardware designed by a computer through evolution to fly in space.
<!-- src: Ant, 29 Nov ("genetic algorithms are overdue some attention"); general knowledge (genetic algorithms; NASA's evolved antenna for the ST5 mission, 2006). Verified 29 Nov: Hornby et al., AIAA Space 2006 (ntrs.nasa.gov/citations/20060024675, "an unusual organic looking structure"); NASA Tech Briefs, Jun 2010 (ntrs.nasa.gov/citations/20100023362): launched 22 Mar 2006, "the first computer-evolved hardware in outer space" -->

<!-- p: 16-17 | draft -->
Evolution also finds answers nobody would want. In 1996, a researcher called Adrian Thompson let a genetic algorithm design a circuit on a programmable chip, to tell a high tone from a low one. After about five thousand generations it worked, using only thirty-two of the hundred cells it was given. Some of those cells weren't even wired to the output, but the circuit failed without them. It had learnt to use quirks in the physics of that one chip, and it only worked at the temperatures it had evolved in.
<!-- src: Adrian Thompson, "An evolved circuit, intrinsic in silicon, entwined with physics", ICES96, Springer LNCS 1996 (cse-robotics.engr.tamu.edu/dshell/cs625/Thompson96Evolved.pdf): 10x10 cells of a Xilinx XC6216; 1 kHz vs 10 kHz tones; final circuit at generation 5,000 using 32 cells; unconnected cells still needed, "influencing the rest of the circuit by some means other than the normal cell-to-cell wires"; worked within roughly the 10°C range it evolved in -->

<!-- p: 16-18 | draft -->
Researchers at DeepMind call the general problem specification gaming: doing exactly what you scored, rather than what you meant. In one example, an AI learning to play a boat-racing game never finished the race. It went round in circles, hitting the same bonus targets over and over, because that scored more. It's the lesson of chapter 22 from the other side. You get what you measure.
<!-- src: Krakovna et al., DeepMind blog, 21 Apr 2020, "Specification gaming: the flip side of AI ingenuity" (deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/): an AI that "satisfies the literal specification of an objective without achieving the intended outcome"; the boat-race agent going "in circles and hitting the same green blocks over and over again". Mostly reinforcement learning, not genetic algorithms: the paragraph says "the general problem" for that reason. Ch 22 Measuring the right thing -->

<!-- p: 16-05 | draft -->
Large language models are the newest branch, and the one this book runs on. They're machine learning trained on a huge amount of text to do one thing: predict what comes next. Do that well enough, at a big enough scale, and it can write code, draft a chapter or plan a night's work. Chapter 17 is about what that means in practice.
<!-- src: general knowledge (LLMs as next-token predictors); ch 17 (draft) -->

<!-- p: 16-19 | draft -->
Underneath, it's the same learning as before, only about words. Text is chopped into pieces called tokens. Given some text, the model gives each possible next token a chance of coming next. In training, it compares its guess with the real next word and nudges its numbers to do better next time. Those numbers are called parameters, and the big models have billions of them. Nobody wrote them, just as nobody wrote the cat detector's.
<!-- src: Burtell and Toner, CSET Georgetown, 8 Mar 2024, "The Surprising Power of Next Word Prediction" (cset.georgetown.edu/article/the-surprising-power-of-next-word-prediction-large-language-models-explained-part-1/): "words are chunked into parts, called tokens"; "the model generates probabilities for possible next words"; training "adjusts the numbers inside the model". "Billions": general knowledge, fact-check at SB-17 -->

<!-- p: 16-06 | draft -->
The lines between these get blurry fast, and an example shows how. Say I write a program that blurs a photo, by hand. Each dot in the picture becomes the average of the dots around it, and one setting decides how far around to look. Every step is a rule I wrote. Nothing is learnt.
<!-- src: Ant, 29 Nov 21:27 ("making an algorithm that blurs a photo by hand"); the blur described is a simple box blur -->

<!-- p: 16-07 | draft -->
Now say I ask an AI to help choose that setting. It tries a few values on some test photos and suggests the one that looks best. I change one number in my program. Then I use it to blur a photo of my own. Was that photo edited by AI?
<!-- src: Ant, 29 Nov 21:27 ("if you later use AI to help you tune the default parameters and then use the updated algorithm to edit a picture - is that picture editted by AI?") -->

<!-- p: 16-08 | draft -->
You can argue it either way. No: every step that touched the photo was a rule a person wrote, and the AI never saw the picture. Yes: a choice that shaped the result came from an AI. Which answer feels right depends on what you're worried about. If it's who made it, the person did. If it's whether a machine shaped what you see, one did, a little.
<!-- src: drafter's framing of Ant's question; Ant to add his own answer (q below) -->

<!-- p: 16-20 | draft -->
The people who label news photos have had to answer my question for real. Photos can carry a standard tag saying how they were made. One tag covers a change made by ordinary maths, such as sharpening or reducing noise, that doesn't change what the picture shows. Another covers a photo a phone builds by merging several shots, the way night mode does. Only a third tag says generative AI made it. By those rules, my blurred photo was enhanced by an algorithm, not made by AI.
<!-- src: IPTC Digital Source Type vocabulary (cv.iptc.org/newscodes/digitalsourcetype/): algorithmicallyEnhanced ("such as sharpening or applying noise reduction", without changing the main content); computationalCapture (added 17 Sep 2024; merged frames, signal processing and/or non-generative AI, e.g. smartphone HDR); trainedAlgorithmicMedia ("Created using Generative AI"). Used by Content Credentials (contentcredentials.org; C2PA guide, 30 Jul 2026) -->

<!-- p: 16-21 | draft -->
Samsung got the opposite case in 2023. Someone shrank and blurred a photo of the moon until almost no detail was left, put it on a monitor and photographed the screen with a Galaxy phone. The phone's picture had detail the original didn't. Samsung explained that the camera recognises the moon and uses a deep-learning engine to enhance it, which users could switch off. Most people taking moon photos had no idea. Were their photos edited by AI? I'd say yes, and they never asked for it.
<!-- src: The Register, 13 Mar 2023 (Reddit test: 170x170 pixel blurred moon photographed on a monitor; phone "adding detail where there is none"); Samsung Mobile Press, 15 Mar 2023 ("deep-learning-based AI detail enhancement engine"; "users can easily deactivate Scene Optimizer"). "I'd say yes" is the drafter's: Ant to confirm -->
<!-- q: SB-6 16-21: Ant to confirm his answer to the moon photos -->

<!-- p: 16-22 | draft -->
Every rule book draws the line somewhere different. World Press Photo bans generative fill, but allows AI tools that clean up noise, as long as they don't change much. It also turns away phone photos taken in portrait mode, because the phone, not the lens, makes the blurred background. So my hand-written blur would pass, and the blur your phone adds for you wouldn't. In 2023, a photographer won a category of the Sony World Photography Awards with an image made by AI, then turned the prize down to make the point that AI isn't photography.
<!-- src: World Press Photo, "What counts as manipulation" (2027 contest; worldpressphoto.org/contest/verification-process/what-counts-as-manipulation): "no use of artificially generative fill is allowed"; "AI-powered enhancement tools" such as Denoise allowed without "significant changes"; phone photos only "in standard shooting mode", portrait mode not eligible. CBS News, 19 Apr 2023 (Boris Eldagsen declined the Creative Open prize: "AI is not photography"). News source; find Eldagsen's own statement at SB-17 -->

<!-- p: 16-09 | draft -->
Amazon has to draw this line for every book on its shelves. Its publishing rules split AI-generated work, where an AI tool created the text or images, even if they were edited a lot afterwards, from AI-assisted work, where you made it yourself and used AI to edit, refine or check it. Only the first has to be declared. By that test, my blurred photo is AI-assisted at most. Where this book falls is a question I answer at the end, in "How this book was made".
<!-- src: KDP Help, content guidelines (kdp.amazon.com/en_US/help/topic/G200672410: AI-assisted is content you created yourself and used AI tools to "edit, refine, error-check, or otherwise improve"); reported by The Guardian, 12 Sep 2023 (AI-generated: "text, images or translations created by an AI-based tool", "even if substantial edits are made afterwards"; AI-assisted needn't be disclosed). SB-10: Ant decides the book's own answer at publish time; this paragraph mustn't pre-empt it -->

<!-- p: 16-11 | draft -->
Even the name is up for grabs. In September 2026, President Trump signed an order telling the American government to stop saying "artificial intelligence" and say "Super Intelligence", or SI, instead. Government departments are told not to acknowledge the old name at all. Here's the part I can't get past: the order defines Super Intelligence as whatever American law already calls AI. Same technology, same definition, two new letters. And superintelligence already meant something: a machine that outthinks the people who built it. Calling a spam filter that is, in my view, plain stupid. It doesn't change what the thing is. It just makes it harder to talk about what it is.
<!-- src: Ant, 29 Nov 21:46 (a paragraph on the rename; "stupidity" is Ant's view, kept as his opinion); Executive Order 14434, "Inaugurating the Era of Super Intelligence", 29 Sep 2026 (whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/; Federal Register 2026-20321): the executive branch "will not acknowledge the usage of 'Artificial Intelligence' and 'AI'"; SI means the technologies "encompassed by the term 'artificial intelligence'" in 15 U.S.C. 9401(3); The Next Web, Sep 2026 (superintelligence in research means machines that outthink their builders). Fact check (Ant said "legislating to prevent people doing it"): it's an executive order for the federal government only, not a law, and it doesn't bind companies or the public (TechRepublic, 30 Sep 2026); it gave the President's science adviser 60 days, to 28 Nov 2026, to propose a legal definition (Freshfields, 1 Oct 2026). Re-check at SB-17 whether that proposal has gone to Congress -->
<!-- q: SB-6 16-11: Ant to confirm the wording, and whether to mention the 60-day legal definition if it's become a bill by publication -->

<!-- p: 16-24 | draft 2026-12-07 -->
Hallucinations don't care where they come from. A confident claim that's wrong does the same damage whether a chatbot made it up or a person did, and people swallow both. I'd go further. People accepting confident nonsense, whoever it comes from, is the only explanation I have for Donald Trump still being in power as this book comes out.
<!-- src: Ant, 29 Nov 21:46 ("a wry point on people mistakingly accepting hallucinations regardless of whether they come from a human or AI is the only reason Trump is still in power at the time of publishing"). Ant's opinion, in his voice. Check at publish time that it's still true (SB-17) -->
<!-- Moved from ch 14 (was 14-14) to sit beside 16-11, so both Trump points are together (Ant, 7 Dec 15:17). Political point stays (Ant, 29 Nov 21:48) -->

<!-- p: 16-23 | draft -->
The best test I've found comes from the lawmakers. The EU and the OECD, a group of mostly wealthy countries, define an AI system in much the same way: one that works out, from what it's given, how to produce its output. Not whether it's clever. Not what it's called. Did it work out its own rules, or did a person write them? That's a better question than "is it AI?", and it's one you can actually answer.
<!-- src: EU AI Act, Regulation (EU) 2024/1689, Article 3(1): a system that "infers, from the input it receives, how to generate outputs" (wording read at artificialintelligenceact.eu; cite EUR-Lex before print); OECD.AI, 29 Nov 2023 (revised definition; aims to "foster broad alignment") -->

<!-- p: 16-10 | draft -->
So when someone says "AI", it's worth asking which kind. The answer tells you what to expect. Hand-written rules do exactly what they were told, no more. Machine learning is as good as its examples. A genetic algorithm can find answers nobody designed. And a language model sounds just as sure when it's wrong as when it's right, which is where the next chapter starts.
<!-- src: summary of 16-02 to 16-05; ch 15 (confidently wrong) and ch 17 (draft) -->
<!-- q: SB-6 16: Ant to expand after this draft ("I'll expand after we generated some content for those chapters - I have a lot to say myself", 29 Nov 21:30). In particular: his own answer to the blur question; anything he's built that uses machine learning or a genetic algorithm (the photo masks? Snappier?) -->
