# Build the Thing: freshness check (17 Dec 2026)

Book build run, read only. Task: [SB-17](https://hub.smoothey.co.uk/dashboard#ref/SB-17). No chapter has changed since 10 Dec, so this lists only what has moved since `freshness-2026-12-15.md`. Nothing agreed was changed.
Each line: paragraph id [state]: what the book says, what's true now, a suggested fix.

## New since 15 Dec
- **08-09 [agreed]: the cloud broker is switched on.** The book says its parts are "built and waiting for me to switch it on. Until then, those changes are scripts I run myself, signed in as me." Ant switched it on on 16 Dec. The same evening it made two changes to the Hub's cloud services, each on his approval; one other try failed ([JM-238](https://hub.smoothey.co.uk/dashboard#ref/JM-238) and the broker's run records in r2jimmy). Changing things with no tap at all is built but off ([JM-371](https://hub.smoothey.co.uk/dashboard#ref/JM-371)). Some scripts still run on his own computer. Suggest reopening 08-09 for its last two sentences. On [SB-6](https://hub.smoothey.co.uk/dashboard#ref/SB-6).
- **20-05, 20-06 and 21-03 [agreed]: version ten is now the live Jimmy.** It went live for everyone on 16 Dec ([jimmy#2535](https://github.com/smoothey/jimmy/pull/2535), [JM-1751](https://hub.smoothey.co.uk/dashboard#ref/JM-1751)). So 20-05's "put a bullet in the version you've got" has come true for version eight, but version ten took its place, not nine. 20-06 says Claude rebuilds the shape in Blender. For version ten, Meshy made a new body, Gemini did the Blender work, and Claude wrote the prompts and checked the results (project docs `claude/jimmy-10.md` and `claude/jimmy-10-swap-in.md`). The story now has an ending, so the question already on SB-6 can be settled. The chapter 12 ending still needs Ant's answer; Meshy ends about 19 Dec.

## Corrections to the 15 Dec list
- 31-13 [draft], the phone milestone: the 15 Dec list called "also done" wrong. The record is mixed. Ant closed the milestone on 14 Dec ([JM-394](https://hub.smoothey.co.uk/dashboard#ref/JM-394)), though its date also moved to 18 Dec for two leftover pieces. "Also done" can stand on his word.
- 20-05: the 15 Dec list said version eight was still the everyday Jimmy. That stopped being true on 16 Dec.

## Still open, checked again tonight
- 08-07, 08-12 and 08-13 [agreed], nothing merges without Ant's tap: still true. Since the start of 13 Dec, 62 merges on smoothey/jimmy's main carry "Approved-by: Ant" and none carries the rule's mark. The rule is on in the code, but its live test is still to do; as of 14 Dec it waited on Ant's Deploy press ([JM-1519](https://hub.smoothey.co.uk/dashboard#ref/JM-1519)).
- 31-13 [draft], the other dates: the daily driver milestone is tomorrow, 18 Dec. Ant's Cockpit-only day was planned for today and has no result recorded yet ([JM-1584](https://hub.smoothey.co.uk/dashboard#ref/JM-1584)). No laptop steps is still 23 Dec.
- The December changes to the nights (15 Dec list, section 1) stand. Last night's budget was again 960 minutes.
