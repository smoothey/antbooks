# Chapter 16: What counts as AI?

<!-- Drafted 29 Nov 2026 from Ant's idea (29 Nov 21:27; placement agreed 21:30). Store: notes/interviews/build-the-thing/2026-11-29-what-is-ai-and-ethics.md. Ant will expand after this first draft ("I have a lot to say myself"). General-knowledge explanations to be fact-checked at the consistency pass (SB-17). -->

<!-- p: 16-01 | draft -->
Most of this book uses one kind of AI. But the word covers a whole family, and most of the family has nothing to do with chatbots. Before the next chapter looks at what you're actually talking to in a chat, it's worth a step back to see the rest of the family.
<!-- src: Ant, 29 Nov 21:27 ("A discussion about what is AI (LLMs, machine learning, genetic algorithms are overdue some attention)"); ch 17 (draft) -->

<!-- p: 16-02 | draft -->
The oldest member is a set of rules written by hand. Someone decides exactly what the program should do in each case, and it does that, every time. A chess program that searches through moves, or an old spam filter that bins anything with certain words in the subject: plenty of what was once called AI worked like this. Nothing is learnt. If the rules are wrong, it's wrong the same way forever.
<!-- src: general knowledge (rule-based systems); fact-check at SB-17 -->

<!-- p: 16-03 | draft -->
Machine learning turns that round. Instead of writing the rules, you give the program examples and let it work out its own. Show it thousands of photos marked "cat" or "not cat", and it learns to tell them apart. The rules it ends up with are millions of numbers that nobody wrote and nobody can easily read. Most of the AI in everyday things over the last decade, from recommendations to unlocking your phone with your face, works this way. It's only as good as the examples it learnt from.
<!-- src: general knowledge (supervised machine learning); fact-check at SB-17 -->

<!-- p: 16-04 | draft -->
Genetic algorithms borrow from evolution, and they're overdue some attention. You start with lots of random attempts at an answer and a way of scoring each one. Keep the best, mix them together, change a few at random, and score the new generation. Repeat a few thousand times. They're useful when you can tell a good answer when you see one but can't work out how to build it. NASA once used one to design an aerial for a satellite: an odd, bent shape no engineer would have drawn, which did the job.
<!-- src: Ant, 29 Nov ("genetic algorithms are overdue some attention"); general knowledge (genetic algorithms; NASA's evolved antenna for the ST5 mission, 2006). Verify the NASA example against NASA's own source at SB-17 before print -->

<!-- p: 16-05 | draft -->
Large language models are the newest branch, and the one this book runs on. They're machine learning trained on a huge amount of text to do one thing: predict what comes next. Do that well enough, at a big enough scale, and it can write code, draft a chapter or plan a night's work. Chapter 17 is about what that means in practice.
<!-- src: general knowledge (LLMs as next-token predictors); ch 17 (draft) -->

<!-- p: 16-06 | draft -->
The lines between these get blurry fast, and an example shows how. Say I write a program that blurs a photo, by hand. Each dot in the picture becomes the average of the dots around it, and one setting decides how far around to look. Every step is a rule I wrote. Nothing is learnt.
<!-- src: Ant, 29 Nov 21:27 ("making an algorithm that blurs a photo by hand"); the blur described is a simple box blur -->

<!-- p: 16-07 | draft -->
Now say I ask an AI to help choose that setting. It tries a few values on some test photos and suggests the one that looks best. I change one number in my program. Then I use it to blur a photo of my own. Was that photo edited by AI?
<!-- src: Ant, 29 Nov 21:27 ("if you later use AI to help you tune the default parameters and then use the updated algorithm to edit a picture - is that picture editted by AI?") -->

<!-- p: 16-08 | draft -->
You can argue it either way. No: every step that touched the photo was a rule a person wrote, and the AI never saw the picture. Yes: a choice that shaped the result came from an AI. Which answer feels right depends on what you're worried about. If it's who made it, the person did. If it's whether a machine shaped what you see, one did, a little.
<!-- src: drafter's framing of Ant's question; Ant to add his own answer (q below) -->

<!-- p: 16-09 | draft -->
Amazon has to draw this line for every book on its shelves. Its publishing rules split AI-generated work, where an AI tool created the text or images, even if they were edited a lot afterwards, from AI-assisted work, where you made it yourself and used AI to edit, refine or check it. Only the first has to be declared. By that test, my blurred photo is AI-assisted at most. Where this book falls is a question I answer at the end, in "How this book was made".
<!-- src: KDP Help, content guidelines (kdp.amazon.com/en_US/help/topic/G200672410: AI-assisted is content you created yourself and used AI tools to "edit, refine, error-check, or otherwise improve"); reported by The Guardian, 12 Sep 2023 (AI-generated: "text, images or translations created by an AI-based tool", "even if substantial edits are made afterwards"; AI-assisted needn't be disclosed). SB-10: Ant decides the book's own answer at publish time; this paragraph mustn't pre-empt it -->

<!-- p: 16-11 | draft -->
Even the name is up for grabs. In September 2026, President Trump signed an order telling the American government to stop saying "artificial intelligence" and say "Super Intelligence", or SI, instead. Government departments are told not to acknowledge the old name at all. Here's the part I can't get past: the order defines Super Intelligence as whatever American law already calls AI. Same technology, same definition, two new letters. And superintelligence already meant something: a machine that outthinks the people who built it. Calling a spam filter that is, in my view, plain stupid. It doesn't change what the thing is. It just makes it harder to talk about what it is.
<!-- src: Ant, 29 Nov 21:46 (a paragraph on the rename; "stupidity" is Ant's view, kept as his opinion); Executive Order 14434, "Inaugurating the Era of Super Intelligence", 29 Sep 2026 (whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/; Federal Register 2026-20321): the executive branch "will not acknowledge the usage of 'Artificial Intelligence' and 'AI'"; SI means the technologies "encompassed by the term 'artificial intelligence'" in 15 U.S.C. 9401(3); The Next Web, Sep 2026 (superintelligence in research means machines that outthink their builders). Fact check (Ant said "legislating to prevent people doing it"): it's an executive order for the federal government only, not a law, and it doesn't bind companies or the public (TechRepublic, 30 Sep 2026); it gave the President's science adviser 60 days, to 28 Nov 2026, to propose a legal definition (Freshfields, 1 Oct 2026). Re-check at SB-17 whether that proposal has gone to Congress -->
<!-- q: SB-6 16-11: Ant to confirm the wording, and whether to mention the 60-day legal definition if it's become a bill by publication -->

<!-- p: 16-10 | draft -->
So when someone says "AI", it's worth asking which kind. The answer tells you what to expect. Hand-written rules do exactly what they were told, no more. Machine learning is as good as its examples. A genetic algorithm can find answers nobody designed. And a language model sounds just as sure when it's wrong as when it's right, which is where the next chapter starts.
<!-- src: summary of 16-02 to 16-05; ch 15 (confidently wrong) and ch 17 (draft) -->
<!-- q: SB-6 16: Ant to expand after this draft ("I'll expand after we generated some content for those chapters - I have a lot to say myself", 29 Nov 21:30). In particular: his own answer to the blur question; anything he's built that uses machine learning or a genetic algorithm (the photo masks? Snappier?) -->
