# Claim Ledger: "The Cancelled Next Fest: What Is Documented and What Is Not"

Central question: What do the available sources establish about why Valve cancelled the February 2027 Steam Next Fest, and about whether generative AI is the cause?

Source numbers match the article's Sources section. Research date: Dec 1, 2026. Valve's two posts (S1, S3) were retrievable only as title, time and description; wording beyond that is from outlets quoting them.

## Claim ledger

| # | CLAIM | CLASS | EVIDENCE | SOURCE | CONFIDENCE | ALTERNATIVE EXPLANATION |
|---|-------|-------|----------|--------|------------|-------------------------|
| 1 | Valve cancelled the Feb 22 to Mar 1, 2027 Next Fest, announced Nov 30, 2026, 1:05 PM PST | Observation | Post title, time and description; multiple outlets | S1, S4, S5 | Confirmed | None |
| 2 | Steamworks Feb 2027 page still showed the event as scheduled on Dec 1 | Observation | Page fetch | S2 | Confirmed as retrieved | Stale or cached copy |
| 3 | Valve cites a substantial increase in games and content (demos, DLC) causing review delays | Observation | Quoted by outlets | S4, S6 | Confirmed (secondary; full text not read) | Paraphrase drift |
| 4 | Valve also cites an influx of new Steam Direct partners | Observation | Reported | S4, S6 | Confirmed (secondary) | None |
| 5 | Valve is hiring, building reviewer tools, exploring submission changes; targets June 2027; no replacement event | Observation | Reported | S4, S5 | Confirmed (secondary) | None |
| 6 | Registered developers are removed automatically | Observation | Reported | S5 | Confirmed (single outlet) | None |
| 7 | Announcement does not name generative AI | Observation | Two outlets that read it | S4, S5 | Confirmed (secondary) | Outlets could miss wording |
| 8 | Nov 3 post: target 3 to 5 business days, up to 12 now, re-reviews a major cause | Observation | Quoted by GamingOnLinux; title and date retrieved | S3, S9 | Confirmed (secondary) | None |
| 9 | Nov 3 post did not explicitly cite rising new-game volume | Observation | Japanese outlet | S10 | Moderate (single outlet) | Wording in unread text |
| 10 | Valve's emphasis moved from re-reviews (Nov 3) to volume (Nov 30) | Interpretation | Claims 3, 8 | S6, S9 | Moderate | Same bottleneck described two ways |
| 11 | Valve's fixes are consistent with a review-capacity limit | Interpretation | Claim 5 | S4 | Strong inference | Process, not headcount, is the limit |
| 12 | 2026 releases passed all of 2025 on Oct 16 (21,388 vs 21,248, SteamDB) | Observation | Kotaku | S11 | Confirmed (secondary) | Live count drift |
| 13 | SteamDB via GOL: 27,286 vs 21,185 releases; peak month 3,738 vs 2,415; flagged 13,445 vs 4,682 | Observation | GamingOnLinux | S9 | Confirmed as reported | Counting method |
| 14 | Total rose 29% (6,101); flagged +8,763; unflagged would fall 2,662 | Arithmetic | Claim 13 | S9 | Confirmed (arithmetic) | Partial vs full year; dataset definitions |
| 15 | PCGame.com: 30,474 vs 20,552 total; flagged 12,351 vs 4,937; unflagged +16%; flagged 75% of net growth | Arithmetic | Prior Zebonastic analysis | S24 | Confirmed as stated by analyst | Dataset definitions |
| 16 | The two datasets differ ~12% on 2026 total six days apart; six days of releases cannot explain it | Arithmetic and inference | 30,474 / 27,286; ~70 per day | S9, S24, S25 | Strong inference | Different release-date methods |
| 17 | Both datasets put most or all net growth in flagged releases | Interpretation | Claims 14, 15 | S9, S24 | Moderate | Flag self-reported; changing disclosure habits |
| 18 | Flagged growth is what loaded Valve's review queue | Interpretation | None found | none | Unsupported; removed as a claim, kept as open question | H2 to H5 |
| 19 | Next Fest demos: Jun 2025 2,645; Feb 2026 3,536; Jun 2026 4,390 published (4,397 PC Gamer; over 4,300 Naavik); Jun 2022 just over 1,000 | Observation | SteamDB-based counts | S12, S13, S14, S16 | Confirmed as reported | Basis differences |
| 20 | Jun 2026 submissions 8,764 (next.ink); 8,682 demos (GamesRadar) | Observation | Two outlets | S12, S15 | Confirmed as reported | Submission vs publish definitions |
| 21 | Oct 2026 counts: 8,011 (PC Gamer), 8,202 (Shazoo), over 7,000 (Actugaming); 7,300 Alinea via Digg | Observation | Four outlets | S13, S17, S18, S19 | Confirmed as reported; Alinea figure Tier 4 | Different snapshot dates |
| 22 | October vs June: 1.8x if published basis; 8% below if submission basis; basis unstated | Arithmetic and gap | 8,011/4,390; 8,011/8,682 | S12, S13, S15 | Confirmed (arithmetic); basis unknown | None |
| 23 | June 2026: 1,704 flagged of 8,764 submissions; 550 flagged of 4,390 published | Observation | next.ink; PC Gamer 551 of 4,397 | S12, S14 | Confirmed as reported | Tag timing |
| 24 | ~50% of submissions published; flagged 32% vs others 54%; flagged 19% of submissions, 13% of published | Arithmetic | Claim 23 | S12 | Confirmed (arithmetic) | Withdrawal vs moderation (unknown) |
| 25 | About 1,200 flagged demos were incomplete or removed; reason not stated | Observation | next.ink | S12 | Confirmed; reason not established | Developer withdrawal |
| 26 | Valve (Oct 28): will not dictate tools; prefers improving store over limiting access; early random exposure then personalization; trade-off exposes some low-quality games | Observation | GamesRadar via Inven | S21 | Confirmed (secondary) | None |
| 27 | Top-50 October demos: four AI disclosures (PC Gamer), three (Inverse) | Observation | Two outlets | S20 | Confirmed; conflicting | Tally method |
| 28 | Gap to next Next Fest: 112, 126, 126 (cancelled), 238 days | Arithmetic | Start dates | S2, S22, S23 | Confirmed (arithmetic); June is a stated target | Dates may shift |
| 29 | Itch.io alternative festival | Observation | 80.lv | S4 | Dropped from article; single-outlet, post not seen | None |
| 30 | AI is the cause of the surge | Opinion/Interpretation | Claims 17, 18 | none | Speculation as a causal claim; presented as competing hypothesis H1 | H2 to H5 |

## Devil's Advocate Review (hostile pass on first draft)

| Attack | Verdict | Action |
|--------|---------|--------|
| "Valve's own stretch targets frame the scale" was meaningless wording | Valid | Rewrote to plain arithmetic: 2.4 to 4 times |
| "Giardino said AI accelerated clones" over-attributes; report does not clearly name the speaker | Valid | Reworded to "the report adds / the same report says" in 2.3 and 5.1 |
| "Valve will not limit developer access" turns a preference into a promise | Valid | Changed to "prefers improving the store to limiting access" |
| Six-day dataset gap argument used an August per-day rate as if current | Valid | Reworded "reported earlier in the year"; peak-month pace also stays below the gap |
| Doubling of demos presented as plausible without basis | Valid | Basis problem made explicit in 3.4, Table 4 and conclusion |
| Funnel result could be read as "AI games rejected more" | Valid | Kept reason as an evidence gap; stated withdrawal alternative |
| 17% flagged-share figure for October | Valid | Not used; stated base missing |
| Itch.io festival claim rested on one outlet | Valid | Omitted |
| Broken anchor (#s19b) | Valid | Fixed to #s20 |
| "AI flood" framing under-weights strong correlation | Partly valid | Added as strongest opposing view with explicit weaknesses of this article's caution |

## Fact-check pass (sentences with numbers, dates, quotes, named people, causal or absolute words)

| Statement | Status |
|-----------|--------|
| Cancellation date, time and scheduled dates | CONFIRMED (S1, S2) |
| Valve reasons, plans, June target | CONFIRMED (secondary; full text unread) |
| 3 to 5 vs up to 12 business days | CONFIRMED (secondary) |
| All counts and percentages recomputed in Python (1.66x, 1.82x, 8%, 19.4%, 12.5%, 32.3%, 54.4%, 50.1%, 28.8%, 143.6%, 74.7%, 11.7%, 112/126/238 days) | CONFIRMED (arithmetic) |
| Two quotes from Valve-related sources, each under 15 words, one per source | CONFIRMED |
| Review capacity was the binding constraint | INFERRED (labelled strong inference, then "we think") |
| AI-flagged releases probably contributed to volume | INFERRED (moderate) |
| Flagged growth caused the review backlog | SPECULATIVE; not asserted |
| Why flagged June entries published less often | UNSUPPORTED; stated as unknown |
| Nothing left UNSUPPORTED in the text as an assertion | - |

Image check: all 8 images embedded as data URIs; loaded in headless Chrome with no broken images, every one has alt text; all citation anchors resolve and every source is cited.
