# Claim ledger: Five Words in Twenty Notices

Article: `gta6-takedown-notices.html` · Compiled December 14, 2026

**Central question:** What do Take-Two's GitHub takedown notices about unofficial GTA VI PC ports establish about a commercial PC release, and how many notices, projects and repositories did they actually reach?

**Claims needed to answer it:** (1) what the archive holds and how many notices carry the sentence; (2) what the sentence does and does not say; (3) what Take-Two and Rockstar had published about platforms; (4) how many repositories GitHub processed; (5) how reported figures and headlines compare with the archive; (6) what can reasonably be inferred about a PC release.

**How sources were read:** GitHub's public DMCA archive (`github/dmca`, snapshot of December 14, 2026, commit 22ff380) was cloned and every Take-Two notice from 2026-11-18 to 2026-12-03 was read and counted with `analyze-archive.py` (raw output in `notice-data.json`; repository names are not stored there). Eight earlier Take-Two notices from 2024 and 2025 were searched for the phrase. Company and press pages were read as page text on December 14, 2026. This is a reading by a non-lawyer, and not legal advice. Take-Two's allegations are recorded as allegations. Repository names and owners are deliberately left out.

Confidence levels: Confirmed, Strong inference, Weak inference, Speculation. Source tiers follow the GRW hierarchy. Numbers match the article's source list.

## Sources

| # | Source | Tier |
|---|---|---|
| 1 | GitHub, public DMCA notice archive (`github/dmca`): Take-Two notices of 2026-11-18, 11-24, 12-01, 12-03; earlier Take-Two notices 2024–2025 | 1 |
| 2 | Take-Two Interactive Software, "Reports Results for Fiscal Second Quarter 2027", Business Wire, Nov 9, 2026 | 1 |
| 3 | Rockstar Games Support, "Grand Theft Auto VI Platforms, Editions, and Versions" | 1 |
| 4 | VGC, Zelnick/Bloomberg interview report, May 5, 2026 | 2 |
| 5 | PC Gamer, "…Take-Two casually confirmed its own 'commercial release' of GTA 6 on PC" | 2 |
| 6 | Hypebeast, "…Confirms a PC Version Is Coming", Dec 2026 | 2 |
| 7 | MP1st, "Take-Two Confirms GTA 6 PC Version Through DMCA Takedowns" | 2 |
| 8 | GamesRadar, "GTA 6 PC 'commercial release' mentioned by Take-Two…over 7,000 unofficial projects", Dec 2, 2026 | 2 |
| 9 | Help Desk Geek, "Take-Two references a commercial GTA VI PC release in takedown notices" | 2 |
| 10 | Android Headlines, "Take-Two issues DCMA to GitHub for unofficial GTA 6 PC port", Dec 2026 | 2 |
| 11 | GTABoom, "Take-Two just hinted at GTA 6 on PC while taking down 14,000 unofficial ports" | 2 |
| 12 | Notebookcheck, "7,800 GitHub repos for GTA 6 PC ports vanish…", Dec 1, 2026 | 2 |
| 13 | TweakTown, "Take-Two is playing whack-a-mole with GTA 6 PC ports…" | 2 |
| 14 | Make Tech Easier, "Take-Two GitHub notices, GTA 6 PC" | 2 |
| 15 | Mixvale, "GTA 6 PC port repositories removed from GitHub…", Dec 4, 2026 | 2 |
| 16 | TorrentFreak, "Github Removes GTA Fan Projects re3 & reVC Following New Take-Two DMCA Notice", Oct 2021 | 2 |

## Observations

| # | Claim | Evidence | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| O1 | The archive holds 26 Take-Two notices from Nov 18 to Dec 3, 2026: 4 (Nov 18, GTA V), 1 (Nov 24), 11 (Dec 1), 10 (Dec 3) | File listing of the archive tree and a read of each file | 1 | Confirmed | Notices added after Dec 14 would change the count |
| O2 | 22 notices concern GTA VI; 21 target PC ports and 1 targets a fan remake of an in-game arcade minigame | Notice text read for each; classification in `analyze-archive.py` | 1 | Confirmed | "PC port" is this article's label for projects the notices describe as running the game on PC |
| O3 | No Take-Two notices from Jan–Oct 2026 appear in the archive | Archive tree searched by filer name (take-two, take2, rockstar, 2k) | 1 | Strong inference | A Take-Two notice filed under another name would be missed |
| O4 | 20 of the 22 GTA VI notices contain the same passage, including the five words "prior to Take-Two's commercial release". The same 20 carry the §1201 argument and the "unreleased console builds" wording | Text search with apostrophe normalized; same set confirmed by script | 1 | Confirmed | Minor whitespace variants would be caught by normalization |
| O5 | The passage is absent from the Nov 24 notice, the arcade-remake notice, and the 8 earlier Take-Two notices (2024–2025) checked | Search for "commercial release": 0 hits in each | 1 | Confirmed | Notices from before 2024 were not checked |
| O6 | The sentence names no platform, date or price for the commercial release, and says nothing on whether it was announced | Reading of the sentence in each of the 20 notices | 1 | Confirmed | None |
| O7 | The notices say Xbox and PS5 builds were obtained and distributed starting on or about Nov 20, 2026; the Nov 24 notice says the first PC-port repository opened on Nov 21 | Basis-for-takedown paragraphs | 1 | Confirmed (that the notices say so) | These are Take-Two's allegations and were not tested |
| O8 | Take-Two's Nov 9 release lists GTA VI for PS5 and Xbox Series X|S on Nov 19, 2026, and does not list PC for the game | Product Releases table | 2 | Confirmed | A later release could add platforms |
| O9 | Rockstar's platforms page describes pre-orders for PS5 and Xbox Series X|S | Page text | 3 | Confirmed | The page could be updated |
| O10 | Coverage gives Nov 19, 2026 as the day the game went on sale on PS5 and Xbox Series X|S | Help Desk Geek release table | 9 | Confirmed | Secondary source; matches Take-Two's scheduled date |
| O11 | Take-Two's outlook assumptions mention PC, mobile and other platform opportunities in general terms, not naming GTA VI | Outlook for Fiscal Year 2027 section | 2 | Confirmed | None |
| O12 | In May 2026 Zelnick said, per VGC, that Rockstar starts on console and PC versions come later; he named no PC date | VGC report of a Bloomberg interview | 4 | Confirmed (that VGC reports it) | Remarks were general to Rockstar, not GTA VI specifically |
| O13 | GitHub processed each notice against the whole fork network; per-notice sizes: 3,007 (Nov 24); Dec 1: 3.4k, 2.7k, 1k, 282, 156, 113, 85, 54, 50, 15, 2; Dec 3: 1.2k, 1.2k, 242, 141, 132, 62, 17, 16, 15, 3 | Note at the top of each notice | 1 | Confirmed | Counts above 1,000 are rounded in GitHub's note |
| O14 | Sums: Dec 1 ≈7,857 (7,707–8,004); Dec 3 ≈3,028 (2,928–3,126); Nov 24 3,007; GTA VI total ≈13,892 (13,642–14,137) | Arithmetic on O13, with ±50 for a one-decimal "k" value | 1 | Confirmed (arithmetic) | Repositories may overlap between networks; the ±50 band assumes one decimal of rounding |
| O15 | Three notices (3.4k, 3,007, 2.7k) account for ≈9,107 repositories; six notices reach fewer than 20 | Arithmetic on O13 | 1 | Confirmed | None |
| O16 | GitHub added a note about insufficient anti-circumvention information to 19 of the 20 notices that argue §1201, while finding other valid copyright claims | Note text | 1 | Confirmed | The remaining notice lacks the note; the reason is not stated |
| O17 | The arcade-remake notice rests on the repository's own description of itself as a Godot 4 remake of an in-game minigame and a side-by-side comparison; it has no PC-build sentence or §1201 argument; network of 2 | Notice text | 1 | Confirmed | None |
| O18 | The Nov 24 notice has no §1201 argument and no sentence about a commercial release; it cites Rockstar's terms of service and rejects the "bring your own files" framing; network of 3,007 | Notice text | 1 | Confirmed | None |
| O19 | All 26 notices end with a statement of accuracy under penalty of perjury | Text search | 1 | Confirmed | None |
| O20 | PC Gamer, Hypebeast and MP1st headlines say Take-Two "confirmed" a PC release; PC Gamer's text says it tells nothing about timing and MP1st's text says the notices "appear to" confirm | Headlines and article text | 5, 6, 7 | Confirmed (that they say so) | Headline verbs are compressed |
| O21 | Help Desk Geek notes the sentence is not a Rockstar announcement and does not name PC; Android Headlines says neither company has said PC is coming | Article text | 9, 10 | Confirmed (that they say so) | None |
| O22 | GamesRadar's headline says over 7,000 "projects"; the archive shows 11 notices over fork networks totalling ≈7,857 repositories | Headline vs O13/O14 | 8 | Confirmed | "Projects" may be used loosely for repositories |
| O23 | Notebookcheck and TweakTown report 11 notices and about 7,800 repositories; Make Tech Easier reports ten PC-port notices of eleven, whole fork networks of about 7,850 and the §1201 note on nine of ten; Mixvale and GTABoom put the total near 14,000 | Article text vs archive | 12, 13, 14, 15, 11 | Confirmed (consistent with the archive) | "Over 14,000" would not be consistent; none of these says it |
| O24 | GTABoom reads the sentence as pointing to PC (or possibly a next-generation version) from the console launch, notes the quoted wording does not mention PC, and offers a window before Mar 31, 2027 as its own reasoning | Article text | 11 | Confirmed (that GTABoom says it) | None |
| O25 | The notices describe the leaked console builds as unreleased while saying distribution began Nov 20, after launch; they do not define "unreleased" | Notice text, O7, O10 | 1, 9 | Confirmed (observation of wording) | Pre-release or internal builds, or boilerplate; the sources do not establish which |
| O26 | Take-Two took down GTA fan projects before (2021 re3 and reVC case) | Article text | 16 | Confirmed | None |

## Inferences

| # | Claim | Evidence | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| I1 | The sentence presumes a further commercial release beyond the console launch | "Prior to" looks ahead; consoles on sale from Nov 19; builds obtained from about Nov 20 | 1, 9, O7, O10 | Strong inference | Pleading language that still presumes something later; the sentence may refer to a different release (reading C) |
| I2 | That further release is most plausibly a PC version | Sentence is about PC builds; no other platform is mentioned in it | 1 | Strong inference (conditional on I1) | A version for newer consoles or another product (GTABoom allows it); no source points to one |
| I3 | The sentence reflects an actual Take-Two release plan | Identical in 20 notices; fits a company with a plan | 1, 4 | Weak inference | Template advocacy wording meant to argue harm |
| I4 | "Confirmed" overstates what the sentence establishes | O6, O20, O21 | 1, 5–7, 9, 10 | Strong inference | "Confirmed" read loosely as "stated in legal filings" |
| I5 | Headline "projects" figures are repository counts in fork networks, many of which are likely copies of the same code | O13, O14, O22 | 1, 8, 14 | Strong inference | GamesRadar and others use "projects" loosely |

## Evidence gaps (no claim made)

| # | Gap |
|---|---|
| G1 | Why the sentence is absent on Nov 24 and present from Dec 1. The available sources document the pattern but do not establish the reason. |
| G2 | Why GitHub's anti-circumvention note is absent from one of the 20 notices. |
| G3 | What makes a build "unreleased" in the notices (O25). |
| G4 | Whether any Take-Two or Rockstar statement addresses the sentence. None appears in the coverage reviewed. |

## Speculation (not asserted in the article)

| # | Claim | Evidence | Confidence |
|---|---|---|---|
| S1 | Take-Two has set a PC date and will announce it soon | None in the notices, Take-Two's Nov 9 lineup or the coverage reviewed | Speculation |
| S2 | The PC release falls before March 31, 2027 | One outlet's own reasoning from the fiscal year (O24); the outlet says the notices do not confirm it | Speculation |

## Review notes (devil's advocate and fact-check pass)

Statements changed after review:

- "Taken on or about November 20" changed to "obtained and distributed starting on or about November 20", which is what the notices say.
- "GitHub removed them all" changed to "GitHub processed each notice against the full network"; "removed" overstated what the notes show.
- The line that the arcade notice explains why "some outlets counted 10 and others 11" was rewritten. Only Make Tech Easier was verified to give both numbers, so the article no longer attributes the difference to unnamed outlets.
- The claim that no earlier 2026 Take-Two notices exist was softened to "searching by filer name turned up none", since it rests on file names.
- "GTABoom noted the PC link is its own inference" was reworded to match what GTABoom actually says: it draws the inference from the console launch and the wording it quotes does not itself mention PC.
- The outlet table no longer cites TalkEsport or CD-Romance, whose pages could not be re-read for this ledger.
- Zelnick's remark about PC becoming "more important" was removed because only the console-first remark was verified for May 2026.
- The strongest opposing view now notes that PC Gamer's and MP1st's own text is more careful than their headlines.
- Quotations from the archive were cut to one short phrase, to stay inside the one-quote-per-source limit.

Statements that survived review unchanged: the 20-of-22 count, the 19-of-20 GitHub note count, the network sums and their ranges, the "no platform, date or price" reading, and the two speculation items marked as such.

Checks run on the built article: 8 of 8 images embedded and loaded at 1000 px and 390 px, every image has alt text over 20 characters, no external requests, no horizontal overflow, every in-text citation has a target, every source is cited, and the page contains no HTML tables.
