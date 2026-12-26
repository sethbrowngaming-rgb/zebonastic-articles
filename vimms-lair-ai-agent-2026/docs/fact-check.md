# Devil's advocate review and fact-check pass (Dec 26, 2026)

## Hostile review, and what changed
- "Nothing in the report describes a new kind of attack": OVERSTATED. The tool itself is fairly new. Narrowed to: Censys does not present any of these flaws as a new kind.
- "The other routes belong to familiar types": UNSUPPORTED as written. Replaced with one checkable comparison (same type as the 2022 flaw).
- "It was not needed to make the job possible": narrowed to the one flaw that a person is recorded using by hand.
- "None of the instructions names a method": one mentions setting traps for the admin. The text now quotes that idea and says none gives technical steps.
- "A volunteer-scale site": UNSUPPORTED. Removed.
- "Before agents like this one were in use" (about 2023): UNSUPPORTED. Changed to "with no AI on record".
- Figure 1 note said a missing marker means no time was given: WRONG for one Vimm's Lair entry. Rewritten.
- "What we know" read as settled fact: it rests on one firm. The sentence now says so.
- Strongest objection left standing: the split between person and agent might be close to the 2025 case. The article says that "AI attack" would then be fair.
- Also left standing: the argument leans on one company's word choices. Stated under weaknesses.

## Statements with numbers, dates, names and quotes
| Statement | Class |
|---|---|
| Dec 21, 2026 swap; owner's words "using generative AI" | CONFIRMED [1][2] |
| Kotaku's headline words "AI Malware Attack" | CONFIRMED [4] |
| 3,062 files; report dated Dec 22 | CONFIRMED [1] |
| Site online since 1997 | CONFIRMED [2] |
| Table 1 figures: 129,444; 59; 508; 18,792; 13,442; 89,651; 6,933; 275 | CONFIRMED [1] |
| 525 submissions, 453 sources | CONFIRMED [1] |
| 38 hours; 56 min; 16 min; 14 h 10 min; 2 h 26 min; 3 h 9 min; 31 min | CONFIRMED (own subtraction, checked by script) |
| 1,749 days; 32 days | CONFIRMED (own count, checked by script) |
| Central times in Figure 3 | CONFIRMED (UTC minus 6 hours; three of them match the moderator's times [3]) |
| 604 hosts, 36 domains, 150 seconds | CONFIRMED [1] |
| More than 20 model providers; authorized testing only | CONFIRMED as the project's own description [7] |
| WP Rocket 3.15 to 3.24.1; fixed in 3.24.2 on Nov 19 | CONFIRMED [8] |
| First attempt Nov 25, by hand; automated within a day | CONFIRMED [9] |
| Second of eleven; more false alarms | CONFIRMED from the abstract [11] |
| 80 to 90%; four to six decision points; invented credentials | CONFIRMED as the company's account [12] |
| CurseForge statement of June 7, 2023 | CONFIRMED [13] |
| "Range and pace" | INFERRED, labelled |
| Why Ziperto was still open to the flaw | NOT ESTABLISHED, said so |
| Moderator's exposure window and advice | CONFIRMED as stated [3]; Tier 3, attributed |

## Safety choices
- The article does not describe how to carry out any step and does not list the malware's addresses.
- The hacked sites and the attack tool are named but not linked.

## Video narration and description
| Line | Class |
|---|---|
| Headlines say an AI malware attack hit a game archive | CONFIRMED [4] |
| Downloads on Vimm's Lair swapped on December 21; Censys counts five sites | CONFIRMED [1][2] |
| Researchers went through files left open on the attacker's server; 3,062 files on screen | CONFIRMED [1] |
| A person set the goal and gave short orders in Russian; an AI agent found a way into each site and changed the downloads | CONFIRMED as reported [1] |
| Two holes were already public; one from 2022, one fixed for 32 days | CONFIRMED [1][8][10] |
| Range and pace, not a new kind of break-in | INFERRED; spoken as "my read" and labelled interpretation on screen |
| Which AI model and how much of the work: the report doesn't say | CONFIRMED [1] |
| Moderator's advice for people who ran a file | CONFIRMED as stated [3] |

Speech check: the narration was transcribed with the recognizer built into Windows (`check-speech.ps1`), and the sounds chosen for "AI", "Vimm's" and "Censys" were read from the voice engine. The recognizer is rough on names, so those are worth a listen.

Copyleaks (plagiarism and AI-content check) was not run on this article or its caption: the connector was not signed in.
