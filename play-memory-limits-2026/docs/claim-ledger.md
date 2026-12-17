# Claim ledger: The Seven-Day Window

Article: `the-seven-day-window.html`
Research date: December 16, 2026
Central question: How will Google Play decide that an Android game uses too much memory, and what does a seven-day measurement window change for a small developer?

Source numbers match the article's source list.

## Major claims

### C1. Enforcement of the memory requirements begins February 15, 2027
- **Classification:** Observation
- **Evidence:** The December 9 announcement gives February 15, 2027 as the compliance deadline; the requirements page opens its rule with the same date.
- **Source:** [1], [2] (Tier 1)
- **Confidence:** Confirmed
- **Alternative explanation:** None for the text as published. The requirements page and the enforcement page are marked "Preview," so the date or terms could still change.

### C2. The live requirements page evaluates daily P90 over a rolling 7-day period
- **Classification:** Observation
- **Evidence:** "How it works" section of the requirements page, read live on December 16, 2026. The bitmap vitals documentation (updated December 16) independently states that findings are generated over a rolling 7-day period.
- **Source:** [2], [7] (Tier 1)
- **Confidence:** Confirmed
- **Alternative explanation:** None as to the wording. How the seven daily values are combined is not stated (see C13).

### C3. Earlier guidance said Play would use the last 28 days of data
- **Classification:** Observation
- **Evidence:** A stored copy of the UK English technical quality requirements page, retrieved November 30, 2026, states a 28-day window; the same sentence appeared in a search index's text for that Google page on December 16. Two third-party summaries from August and September describe the same rule. The live US and UK English pages, read December 16, no longer contain it.
- **Source:** [3] (Tier 1, earlier wording via stored copy), [10], [11] (Tier 3, corroboration only)
- **Confidence:** Strong inference. The earlier version was not viewed live, and no official changelog was found.
- **Alternative explanation:** The 28-day sentence may have been boilerplate carried over from other Android vitals metrics and may never have reflected the intended memory method.

### C4. Memory data: earlier text said Android 13 and up; the live page says reported on Android 16 and up
- **Classification:** Observation
- **Evidence:** Same stored copy as C3; live requirements page FAQ; daily.dev summary repeats the Android 13 figure.
- **Source:** [2], [3], [11]
- **Confidence:** Confirmed for the live wording. Strong inference for the earlier wording.
- **Alternative explanation:** "Evaluated from 13" and "reported on 16+" could describe different things. The article reports both wordings and does not claim a cause.

### C5. Games' P90 limits for anonymous RSS + swap (foreground / background)
- **Classification:** Observation
- **Evidence:** 4 GB: 2.25 / 2.0. 6 GB: 2.75 / 2.5. 8 GB: 3.5 / 2.75. 12 GB: 4 / 3.2. 16 GB: 5 / 3.5 (GB). User-perceived services matches background in every games row. No limit under 3,200 MB, over 18,432 MB, or for the cached state.
- **Source:** [2] (Tier 1, read live)
- **Confidence:** Confirmed
- **Alternative explanation:** None. Google says thresholds may change over time [4].

### C6. Bitmap limits: 200 MB user-perceived services, 200 MB background, 400 MB cached, none in foreground
- **Classification:** Observation
- **Evidence:** Requirements page and bitmap vitals page agree.
- **Source:** [2], [7] (Tier 1)
- **Confidence:** Confirmed
- **Alternative explanation:** None.

### C7. Each process state with a threshold is evaluated independently
- **Classification:** Observation
- **Evidence:** Stated on the bitmap vitals page.
- **Source:** [7] (Tier 1)
- **Confidence:** Confirmed
- **Alternative explanation:** None.

### C8. The bitmap metric page defaults to a 28-day summary while findings use 7 days
- **Classification:** Observation
- **Evidence:** Stated on the bitmap vitals page, last updated December 16.
- **Source:** [7] (Tier 1)
- **Confidence:** Confirmed for bitmap memory, per documentation. The article does not claim the same default for anonymous RSS + swap, whose documentation describes a daily timeline [6]. No Play Console account was inspected.
- **Alternative explanation:** The console UI could differ from its documentation.

### C9. Enforcement can include seven listed actions, up to removal
- **Classification:** Observation
- **Evidence:** Product Requirements Enforcement page, read live.
- **Source:** [8] (Tier 1)
- **Confidence:** Confirmed that the actions are listed. Which action a memory failure triggers is not established.
- **Alternative explanation:** Memory failures may in practice draw only the milder actions. The December 9 announcement names visibility, update limits and paused installs [1].

### C10. A single-process app sampled while pausing or stopping is counted as user-perceived services
- **Classification:** Observation (mechanism); Interpretation (consequence for games)
- **Evidence:** Android vitals documentation describes the oom_score_adj = 200 hold during pause-activity and stop-activity and states which bucket such a sample lands in.
- **Source:** [6] (Tier 1)
- **Confidence:** Confirmed for the mechanism. Weak inference that it matters in practice, since frequency of such samples is unknown.
- **Alternative explanation:** These samples may be too rare to move any game's P90.

### C11. Unity retains memory pages after a peak
- **Classification:** Observation
- **Evidence:** Google's Unity memory optimization guide for Android.
- **Source:** [12] (Tier 1)
- **Confidence:** Confirmed as Google's documented description. No game was measured. Not extended to other engines.
- **Alternative explanation:** Behavior may vary with Unity version and allocator settings.

### C12. A shorter window flags a bad release sooner and clears a fix sooner
- **Classification:** Interpretation
- **Evidence:** Arithmetic on a hypothetical series (2.0 GB baseline, 2.6 GB for 14 days, 2.25 GB limit), assuming the window score is the mean of daily P90s: over the limit on days 3 to 18 (7-day) and days 12 to 30 (28-day). Reproduced by `docs/numbers-check.py`.
- **Source:** Calculated for this article
- **Confidence:** Strong inference for the direction. Speculation for the specific day counts applying to Play, because the aggregation method is unpublished.
- **Alternative explanation:** If Google uses a different rule (for example, any single day over, or a count of days over), the timing changes.

### C13. Google has not published how daily values become a finding, a minimum sample count, or how long a restriction lasts
- **Classification:** Observation about absence
- **Evidence:** Not found on [2], [6], [7] or [8].
- **Source:** [2], [6], [7], [8]
- **Confidence:** Strong inference. Absence on the pages read is not proof that no such document exists.
- **Alternative explanation:** It may be documented somewhere not searched, or shown only inside Play Console.

### C14. The reason for the change from 28 to 7 days is unknown
- **Classification:** Observation about absence
- **Evidence:** The December 9 announcement contains no measurement window at all [1]. No explanatory post or changelog was found.
- **Source:** [1], [2], [3]
- **Confidence:** Confirmed that the pages read do not explain it.
- **Alternative explanation:** Four readings are laid out in Table 3 of the article; none is endorsed as fact.

### C15. Android 17's per-app limiter compresses, then may terminate; Google cited memory prices
- **Classification:** Observation
- **Evidence:** Android Developers Blog, August 19, 2026.
- **Source:** [5] (Tier 1)
- **Confidence:** Confirmed as Google's stated description.
- **Alternative explanation:** Google's stated reason may not be its only reason.

### C16. DEX rule applies to games over 50 MB of DEX code and apps over 10 MB, at 25%
- **Classification:** Observation
- **Evidence:** Requirements page, DEX section.
- **Source:** [2] (Tier 1)
- **Confidence:** Confirmed
- **Alternative explanation:** None.

### C17. Level Up eligibility depends on meeting the memory thresholds once enforced
- **Classification:** Observation
- **Evidence:** Level Up guidelines (updated December 11) and requirements FAQ.
- **Source:** [2], [9] (Tier 1)
- **Confidence:** Confirmed
- **Alternative explanation:** None.

## Devil's advocate review

| Attack | Outcome |
|---|---|
| "Google tightened the rule" states an intent nobody confirmed | Never asserted. Article says the text changed and lists four explanations |
| The 28-day wording is not live, so how do we know it existed? | Sourced to a dated stored copy plus corroboration, and disclosed in Limitations |
| "The dashboard shows 28 days" overgeneralizes | Narrowed to bitmap memory, the only metric whose docs state that default |
| Figure 3 looks like data | Banner on the image reads "Hypothetical game, not measured data"; assumption stated in image, caption and Limitations |
| Case B could scare developers over a negligible effect | Limitations and counterargument state that frequency is unknown and the effect may be a rounding error |
| Draft said a loading spike raises samples "for the next half hour" | Invented durations removed |
| Draft said "the cheapest phones have no limit" | Replaced with the documented criterion, under 3,200 MB reported memory |
| Draft said most developers would not think to profile the exit | Unsupported claim about developers removed |
| Draft said Google "published no estimate" of failing titles | Narrowed to "I found no published estimate from Google" |
| The article may inflate a non-event | Made the lead counterargument |

## Fact-check pass

| Sentence type | Classification |
|---|---|
| All dates (Aug 19, Aug 26, Dec 9, Feb 15, 2027) | CONFIRMED against [1], [4], [5] |
| Nov 30 date and 28-day wording | CONFIRMED for the stored copy; INFERRED as to what was live on any given day |
| All GB and MB thresholds, tier boundaries | CONFIRMED against [2], read live |
| "Rolling seven-day period" | CONFIRMED against [2], [7] |
| P99/P50 ratio of 3.5 | CONFIRMED against [6], including Google's caveat |
| "Because / caused" statements about why Google changed the rule | None made |
| Worked-example day counts | CONFIRMED as arithmetic; SPECULATIVE as a description of Play |
| "May" statements in case-study analysis | INFERRED, labeled Interpretation |
| Claims about how many games will be affected | None made |
