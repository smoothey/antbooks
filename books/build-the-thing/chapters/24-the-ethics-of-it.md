# Chapter 24: The ethics of it

<!-- Drafted 29 Nov 2026 from Ant's idea (29 Nov 21:27; placement agreed 21:30). Store: notes/interviews/build-the-thing/2026-11-29-what-is-ai-and-ethics.md. Every fact cited to its source below; checked 29 Nov 2026. The draft sets out each side; Ant's own views come after it ("I have a lot to say myself") and go where the q markers are. Re-check every figure at SB-17: several of these are moving fast. -->

<!-- p: 24-01 | draft -->
Chapter 23 counted what this cost me in time and money. Some of the costs of AI never show up on my bill, though. People ask about them, and they deserve a fair hearing rather than a shrug. This chapter sets out the points that come up most, with the best case on each side. Where I have a view of my own, I'll say it's mine.
<!-- src: Ant, 29 Nov 21:27 (an ethics chapter covering the common talking points); ch 23 (What it costs) -->

<!-- p: 24-02 | draft -->
Start with energy. The International Energy Agency expects the electricity used by data centres worldwide to more than double by 2030, to around 945 terawatt-hours, slightly more than all of Japan uses today, with AI the biggest reason. In 2025 alone, data centres' electricity use rose by 17 per cent, against 3 per cent for electricity as a whole.
<!-- src: IEA, Energy and AI (Apr 2025): data centre demand "set to more than double by 2030 to around 945 terawatt-hours (TWh), slightly more than the entire electricity consumption of Japan today. AI will be the most significant driver" (iea.org/news/ai-is-set-to-drive-surging-electricity-demand-from-data-centres...); IEA news, 2026: "Electricity demand from data centres soared by 17% in 2025 ... well outpacing growth in global electricity demand of 3%" (iea.org/news/data-centre-electricity-use-surged-in-2025...). Figures kept as figures: exact, long and compared -->

<!-- p: 24-03 | draft -->
Look at a single request, though, and the picture changes. In August 2025 Google published its own measurements: a typical text prompt to its Gemini assistant used about the energy of watching nine seconds of television and about five drops of water, and the energy per prompt had fallen 33-fold in a year. Critics, among them a researcher whose work Google cited, said the water figure left out water used to generate the electricity in the first place. Both things can be true. Each request is small. The total is large, and growing fast.
<!-- src: Google Cloud blog and technical paper (arXiv 2508.15734), Aug 2025: median Gemini Apps text prompt 0.24 Wh, 0.03 gCO2e, 0.26 mL water ("about five drops"), "less than nine seconds" of TV, 33x energy and 44x carbon reduction over 12 months; TechRadar on Shaolei Ren (UC Riverside): "They're just hiding the critical information"; his earlier estimate included off-site water used for power generation -->
<!-- q: SB-6 24 energy: Ant's view. Does running models on his own PCs (ch 29) change how he thinks about it? -->

<!-- p: 24-04 | draft -->
Then there's what the models learnt from. They're trained on vast amounts of text and pictures, much of it made by people who were never asked. The first big case to finish was brought by authors against Anthropic, the company that makes Claude, the AI this book was written with. In June 2025 the judge ruled that training on books bought legally was fair use, but that keeping millions of pirated books in a library was not. In July 2026 a court approved a settlement of 1.5 billion dollars, about 3,000 dollars a book. It was the first settlement among dozens of cases still going through the courts.
<!-- src: AP via First Amendment Center, 24 Jul 2026 ("about $3,000 per book"; "the first major settlement in dozens of AI copyright lawsuits"); Euronews, 21 Jul 2026 (Judge Alsup's June 2025 ruling: training on lawfully acquired books was fair use, storing pirated books in a "central library" was not); National Law Review, 31 Jul 2026 (final approval 20 Jul 2026). Money figures here are public court figures, not Ant's money; confirm with Ant that they're fine under the book's no-money-figures rule -->
<!-- q: SB-6 24 IP: Ant's view, as an author whose own words fed this book, and who uses Claude. -->

<!-- p: 24-05 | draft -->
If AI can make text and pictures, how do you tell what it made? One answer is to mark it at the source. In the European Union, from 2 August 2026, the AI Act requires that people are told when content is AI-generated, and that the content carries a machine-readable mark; companies have until 2 December 2026 for that last part. The big AI companies have started building invisible watermarks into their output. The catch is that marks can be removed. Researchers have shown watermarks being scrubbed or faked for under 50 dollars, and a public tool released in 2026 defeats Google's own image watermark. A mark helps honest people label their work. It doesn't stop dishonest ones.
<!-- src: SSL.com guide to Article 50 (from 2 Aug 2026, a legal duty to disclose AI-generated content); Cloud Security Alliance research note, Jul 2026 (watermarking sub-obligation runway to 2 Dec 2026; spoofing and scrubbing "for under $50 per attack"; "a public tool released in 2026 defeats Google's own SynthID detector on images it produced"); InfoQ, Aug 2026 (major providers adopting watermarking and C2PA). Not legal advice; Ant isn't a lawyer -->

<!-- p: 24-06 | draft -->
The other answer is to look at the finished work and guess. That's what AI detectors do, and they show what goes wrong when a guess is treated as proof. When Turnitin, the plagiarism checker many universities use, added AI detection in 2023, it claimed a false positive rate of about 1 per cent. Vanderbilt University worked out what that meant for them: of the 75,000 papers they'd submitted the year before, around 750 could have been wrongly flagged. They switched it off. The University of Waterloo did the same in September 2025, citing research that detectors are unreliable and biased against students whose first language isn't English.
<!-- src: Vanderbilt University, 16 Aug 2023, "Guidance on AI detection and why we're disabling Turnitin's AI detector" (1% claimed false positive rate; 75,000 papers in 2022; around 750; feature enabled with under 24 hours' notice); University of Waterloo, "Discontinuing use of AI detection functionality in Turnitin: September 2025" (unreliable; biased toward students whose first language is not English; flagged human-written text as 100% AI) -->

<!-- p: 24-07 | draft -->
It's chapter 14 again, from the other side. Before you accuse someone, check your own work. A score from a tool that can't explain itself isn't evidence, and the cost of being wrong lands on a student, not on the tool.
<!-- src: ch 14 (draft, "check your own work before you blame someone else's"); drafter's link -->
<!-- q: SB-6 24 detection: Ant's view on Turnitin; anything from his own experience? -->

<!-- p: 24-08 | draft -->
There's one more side to all this, and it's a more hopeful one. AI has turned keeping computers cool into a problem worth a lot of money, and money gets problems solved. Microsoft spent two years running a sealed data centre on the seabed off Orkney. Its servers failed at an eighth of the rate of the same servers on land, and it used no water for cooling. Microsoft doesn't run any today, but it says the lessons feed into how it builds on land.
<!-- src: Ant, 29 Nov ("how the demand for AI has really created an economic incentive to solve cooling issues (submerged datacenters, datacentres in space)"); Microsoft Research, Project Natick (Northern Isles, Orkney; "failure rate one-eighth that of the land-based control group"; "Natick datacenters consume no water for cooling"); Microsoft News, Sept 2020 (retrieval; lessons inform sustainability strategy); Windows Central via Yahoo, 2024 (Microsoft no longer has any active underwater data centres) -->

<!-- p: 24-09 | draft -->
Others are looking up instead. On 1 October 2026, Google launched a test satellite carrying four of its AI chips, part of a research project called Suncatcher, to find out whether data centres could one day run in orbit on solar power. Google says solar panels in orbit can collect up to eight times more energy than on the ground. A startup, Starcloud, flew a satellite with an Nvidia AI chip a year earlier. These are experiments, not answers. But nobody would be launching them without the demand AI has created.
<!-- src: Fortune, 10 Oct 2026 (Suncatcher test satellite, four AI chips, SpaceX launch, 1 Oct); NPR via OPB, 2 Oct 2026 (Starcloud launched an Nvidia H100 "last November", i.e. Nov 2025); Entrepreneur, 25 Sep 2026 ("Solar panels in low Earth orbit can collect up to eight times more energy than panels on the ground, according to Google") -->

<!-- p: 24-10 | draft -->
None of these has a tidy answer, and I'm not going to pretend otherwise. What I can do is be clear about my own choices, and the reasons for them.
<!-- src: drafter's bridge to Ant's own views -->
<!-- q: SB-6 24 close: Ant's own views ("I have a lot to say myself", 29 Nov 21:30): his choices (local models, the book's AI disclosure at SB-10, what he won't use AI for) and where he lands on each point above -->
