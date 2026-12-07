# Polish: Chapter 11 (applied 7 Dec 2026: Ant agreed all twelve; and all three Needs Ant points: rows added for separation of duties, pull before you build and the two-part scripts; rows put in chapter order; 11-03 says "methods")
Summary: The chapter reads well. It is plain, in Ant's voice, and the thread is clear: practices arrived to fix real problems, and got their textbook names later. Most of the proposals explain terms a general reader meets here for the first time ("DevOps", the night run's "helpers", "pushes"). The rest fix three unclear "it" or "that" references (one made unclear when 11-14 moved in after 11-02), one tense slip, one odd phrase, and two table rows. Numbers already follow the house style. No "learnt"/"learned" or "client"/"customer" clashes.

## Proposed changes
1. **11-02** — Before: "I never sat down and said "let's do DevOps properly"." → After: "I never sat down and said "let's do DevOps properly", meaning the formal way of running software work that the tool is named after." — Why: the chapter uses "DevOps" on its own here for the first time. Until now the book has only named the tool.
2. **11-02** — Before: "the night run's helpers and a chat I was working in" → After: "the night run's helpers (extra AI workers it hands pieces of the job to) and a chat I was working in" — Why: no earlier chapter says what a run's "helpers" are.
3. **11-03** — Before: "That isn't how it's normally done." → After: "Adding practices as the need shows up isn't how it's normally done." — Why: 11-14 now sits just before this paragraph, so "That" reads as the decision records, which 11-14 says didn't arrive by accident.
4. **11-04** — Before: "the brokers ended up as separation of duties, which I didn't set out to copy." → After: "the brokers turned out to be what IT calls separation of duties, which I didn't set out to copy." — Why: "ended up as" reads oddly, and the new wording matches "which IT calls problem management" in the sentence before.
5. **11-06** — Before: "before it pushes a change." → After: "before it saves a change to GitHub." — Why: "pushes" is jargon the book hasn't explained. Chapter 5 says a run "saves" its work.
6. **11-07** — Before: "On that same client," → After: "For that same client," — Why: grammar. "On a client" is IT shorthand.
7. **11-07** — Before: "there was no way to move them in place." → After: "there was no way to move them as they were." — Why: "move them in place" contradicts itself.
8. **11-07** — Before: "If anything fell over halfway through the first part, we'd lost time, not data." → After: "If anything fell over halfway through the first part, it cost us time, not data." — Why: "we'd lost" is the wrong tense for an "if" sentence.
9. **11-08** — Before: "and against each we noted what did it: an action, a page, a help screen. Or, where nothing did, we marked it as a gap." → After: "and against each we noted what on the site met it: an action, a page, a help screen. Where nothing did, we marked it as a gap." — Why: in "what did it", the "it" has nothing clear to point back to. Also drops a loose "Or,".
10. **11-10** — Before: "because you felt the pain it removes before you had it." → After: "because you felt the pain it removes before the practice existed." — Why: the second "it" could mean the pain or the practice.
11. **fig11, row 1** — Before: "A stopgap, then pushed for the real fix (the Jade crash)" → After: "A stopgap, then a push for the real fix (the Jade crash)" — Why: makes the row read like the others (all are noun phrases).
12. **fig11, row 2** — Before: "A configuration database (CMDB)" → After: "A configuration management database (CMDB)" — Why: matches the term in 11-04 and chapter 1. It still fits the column.

## Figures kept as figures
- **11-08** "21 November": a date.
- Chapter numbers (chapter 1, 3, 8 and 26 in 11-01, 11-03, 11-04 and 11-13): names, not counts, as agreed for chapter 8.

## Needs Ant (not polish)
- fig11 / 11-04 to 11-07: the table leaves out three practices the chapter names. Separation of duties (11-04) is missing. So are the two firewall habits: pull before you build (11-06) and the two-part scripts that change managers would call a rollback plan (11-07). Do you want rows for them, or is the table meant to cover only some?
- fig11: the rows run Jade (chapter 3) first, then the audit tool (chapter 1). 11-04 tells them in chapter order. Changing the row order changes nothing in meaning, but you agreed the rows "as they are", so it's your call.
- 11-03: the quote says "if we started with them", but the sentence before talks about "the method" (singular). The quote stays as you said it. If the mismatch bothers you, the lead-in could say "methods".
