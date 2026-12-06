# Claim Ledger: "Two Numbers for One GPU: What Steam's November Survey Can and Cannot Say About the RTX 5070"

Central question: When two sets of figures for the same month circulate and the lead is under two tenths of a point, what does "most popular GPU on Steam" establish?

Source numbers match the article's Sources section. Research date: Dec 5, 2026. Valve's pages were read as stored copies through a fetch tool (retrieved Dec 5, 2026). Valve's combined-platform view for November could not be retrieved. Every derived figure is reproduced in `numbers-check.py`.

| # | CLAIM | CLASS | EVIDENCE | SOURCE | CONFIDENCE | ALTERNATIVE EXPLANATION |
|---|-------|-------|----------|--------|------------|-------------------------|
| 1 | Valve's Nov 2026 All Video Cards table lists RTX 5070 3.91% (+0.13) and RTX 3060 3.74% (-0.04) | Observation | Valve video-card page, stored copy | S2 | Confirmed | Page changed after retrieval |
| 2 | Valve's DirectX 12 GPUs table lists 4.06% (+0.13) and 3.94% (-0.05); DX12 GPUs are 90.53% (-0.10) of systems | Observation | Same page | S2 | Confirmed | None |
| 3 | Jul to Nov All Video Cards series: 5070 3.62, 3.77, 6.15, 3.78, 3.91; 3060 3.88, 3.92, 3.66, 3.78, 3.74 | Observation | Same page | S2 | Confirmed | None |
| 4 | Outlets printed 3.91% for the 5070 (Notebookcheck, TweakTown, PC Guide, TheFPSReview, HotHardware) and 3.74% for the 3060 (Notebookcheck, PC Guide) | Observation | Outlet text | S4, S5, S10, S11, S12 | Confirmed | None |
| 5 | Other outlets printed 3.68% for the 5070 (PC Gamer, TechPowerUp, Guru3D) and 3.57% for the 3060 (TechPowerUp) | Observation | Outlet text | S6, S7, S8 | Confirmed | None |
| 6 | No table on Valve's page as read shows 3.68% directly | Observation | Page as retrieved | S2 | Confirmed as retrieved | Combined view not retrieved |
| 7 | All three November sets (0.17, 0.12, 0.11 points) rank the 5070 first | Observation | Arithmetic on S2 and S6/S7 | S2, S6, S7 | Confirmed | None |
| 8 | DX12-table share x DX12 share of systems reproduces 3.68 and 3.57 (Nov) and 3.62 and 3.56 (Oct, implied from change columns) | Observation | `numbers-check.py` asserts; Oct figures match PC Gamer and Guru3D | S2, S6, S9 | Confirmed as arithmetic | Coincidence; a different mechanism with similar outputs |
| 9 | The second set is consistent with a different denominator | Interpretation | Claim 8; control row shows simple Windows-share scaling does not reproduce it (3.659 and 3.499) | S1, S2 | Moderate | Valve's combined all-OS view (two outlets tie Sept 5.86% to it); both may be true |
| 10 | Which Valve view each outlet used, and why they differ, is not established by the sources | Evidence gap | Sources document the event, not the reason | S4 to S11 | Confirmed as a gap | None |
| 11 | TheFPSReview says its GPU figures come from the Windows All Video Cards table and language figures from the combined summary | Observation | Outlet text | S10 | Confirmed as reported | Outlet misdescribed its source |
| 12 | Notebookcheck prints +0.12 beside 3.91% where Valve shows +0.13 | Observation | Outlet text vs Valve page | S4, S2 | Confirmed | Typing error or different source; reason not stated |
| 13 | TechPowerUp prints 17.7% for 16 GB VRAM where Valve shows 17.07% | Observation | Outlet text vs Valve page | S7, S1 | Confirmed | Typing error; reason not stated |
| 14 | PC Guide's body attributes September's jump to speculation about internet cafes and reports no Valve explanation | Observation | Outlet text | S11 | Confirmed as retrieved | Explanation in an unretrieved passage |
| 15 | Valve calls participation optional and anonymous; the page gives no sample size or further method | Observation | Valve survey page | S1 | Confirmed as retrieved | Method elsewhere on Valve's site |
| 16 | A 2010 Valve post says selection is random and Steam asks whether to take part | Observation | Valve post, via fetch summary | S3 | Confirmed for 2010; currency unverified | Method has changed since |
| 17 | In 2018 Valve found Asia-based cyber cafes could complete the survey multiple times from one PC and deployed a fix | Observation | Tom's Hardware, May 4, 2018 | S21 | Confirmed as reported | None |
| 18 | The 2018 episode is a precedent for one mechanism and is not evidence about 2026 | Interpretation | Causality test 5: practice attributed across years | S21 | Strong | None |
| 19 | Nov VRAM: 8 GB +8.09 to 35.01%; 12 GB +7.90 to 20.81%; 16 GB -9.28 to 17.07% | Observation | Valve survey page | S1 | Confirmed | None |
| 20 | TechPowerUp suggests a possible VRAM reporting bug that Valve has not confirmed; TheFPSReview calls the VRAM data unreliable | Observation | Outlet text | S7, S10 | Confirmed as their view | Real shift in VRAM mix |
| 21 | Valve acknowledged the month before the Feb survey that VRAM on some cards was misreported and fixed it | Observation | TechSpot community repost; page undated | S20 | Moderate (secondary, undated) | Paraphrase of a different Valve note |
| 22 | The sources do not establish whether the November VRAM swings affect the GPU table | Evidence gap | No source ties them | S7, S10 | Confirmed as a gap | None |
| 23 | Feb 2026: 5070 2.87% to 9.42% (+6.55) and first place; Simplified Chinese +30.74 to 54.60% | Observation | PC Gamer, TechSpot | S18, S20 | Confirmed | None |
| 24 | Feb: PC Gamer called the figures implausible and pointed to China and Lunar New Year; several other cards also jumped | Observation | Outlet text | S18 | Confirmed as their view | Real wave of purchases |
| 25 | Tom's Hardware equates 54.6% Simplified Chinese with 54.6% of users being from China | Observation | Outlet text | S19 | Confirmed as wording | Client language is not location |
| 26 | Sep 2026: 5070 +2.38 to 6.15% (Windows table); 5.86% on the combined view; Simplified Chinese +7.42 to 31.39%; English -4.05 to 34.20% | Observation | Wccftech, TheFPSReview, Xenospectrum | S15, S16, S17 | Confirmed | None |
| 27 | Aug Simplified Chinese 23.97% | Observation (derived) | 31.39 - 7.42 | S15 | Confirmed as arithmetic | Valve rounding |
| 28 | Oct 2026: 5070 -2.37 and tied with 3060 at 3.78%; Simplified Chinese -9.41 to 21.98% | Observation | TheFPSReview, TweakTown; matches Valve Nov change column (21.90 + 0.08) | S13, S14, S1 | Confirmed | None |
| 29 | Nov 2026: Simplified Chinese 21.90% (-0.08); English 39.50% (+0.46); Windows 93.57% | Observation | Valve survey page | S1 | Confirmed | None |
| 30 | The 5070 fell 38.5% (share terms) from Sep to Oct | Observation (derived) | (6.15 - 3.78) / 6.15; HotHardware says nearly 39% | S2, S12 | Confirmed as arithmetic | None |
| 31 | The two largest 5070 readings came in the two months with the largest language swings, and the 5070 fell back when the language share did | Observation | Five monthly pairs | S1, S2, S13, S15, S18 | Confirmed as a pattern in five points | Chance |
| 32 | Respondent mix contributed to the Feb and Sep leads | Interpretation | Claim 31; outlet analysis | S15 to S19 | Moderate; no source measures it | Real change; duplicates; table differences |
| 33 | The cause of the language shifts (Lunar New Year, internet cafes) | Speculation | Outlet suggestions only | S11, S18 | Speculation | Genuine surge of players |
| 34 | The 5070 rose May to Aug on Valve's Windows table: 3.09, 3.29, 3.62, 3.77 | Observation | TheFPSReview | S16 | Confirmed as reported | None |
| 35 | Under simple random sampling the 0.17 gap clears 2 SE above about 105,900 respondents and the 0.11 gap above about 239,700 | Theory | `numbers-check.py` | S2, S6, S7 | Confirmed as arithmetic; illustration only | Survey is not a simple random sample, so real uncertainty is larger |
| 36 | Valve publishes no sample size or weighting method | Observation | Valve pages as retrieved | S1, S2 | Confirmed as retrieved | Published elsewhere |
| 37 | The November lead is smaller than the 2.49 points the 5070 held over the 3060 in Sep | Observation | 6.15 - 3.66 | S2 | Confirmed | None |
| 38 | The 5070 is the most-used card on Steam | Opinion (not asserted) | Survey cannot show this by itself | | Not claimed | See claims 7, 32, 35, 36 |

## Removed or softened after review

- "Strong inference" for the denominator route changed to "consistent with, moderate confidence". Four matches at two decimals is notable, but the combined all-OS view may produce the same numbers.
- Removed the claim that PC Guide's headline says Valve addressed inflated results. The retrieved text shows only a linked article's URL slug, which is not evidence of what Valve said.
- Removed English at 22.27% in February. The only retrieved source for it is not in the Sources list. The article says English fell to second place, per TechSpot.
- Corrected the introduction after checking each outlet: TweakTown's retrieved text shows 3.91% but not 3.74%, and PC Gamer's shows 3.68% but not 3.57%.
- Softened "Valve acknowledged a VRAM bug in Feb" to what TechSpot reports: Valve acknowledged the month before the February survey that some VRAM was misreported, and fixed it.
- Replaced "the lead is the smallest of the three" (February's lead over second place was not fully sourced) with a comparison to September's 2.49 points.
- Noted that Tom's Hardware's wording treats client language as location, and that the 2010 Valve description is sixteen years old.
- Table 5 changed from "probably influenced by respondent mix" to "the evidence suggests respondent mix contributed, though no source measures it".

## Devil's Advocate Review

1. **"You show the numbers differ by view. You have not shown the 5070 is not first."** Correct, and the article says so. All three sets rank the 5070 first. The article claims the size of the lead and its meaning are uncertain, not that the order is wrong.
2. **"Four exact matches prove the denominator route."** They do not. The control and the all-OS alternative are in the article, and the confidence is moderate.
3. **"Five months is not a correlation."** Agreed. It is labeled an association in five points with no cause.
4. **"The sampling illustration is meaningless without n."** It is labeled an illustration, assumes a design the survey lacks, and states that real uncertainty is larger.
5. **"You rely on stored copies."** Disclosed in Source Limits and Limitations. Valve's combined view is listed as an evidence gap.
6. **"A Chinese-language surge could be real."** Included under Counterarguments.
7. **"The 2018 duplicate fix explains 2026."** The article states it does not show the 2026 cause.

## Fact-Check Pass

Every sentence with a number, date, quote, name or word such as because, caused, first or never was checked against the source text and `numbers-check.py`.

- **Quotes:** one, "Participation in the survey is optional, and anonymous." (Valve, S1, 8 words). One, "we'd treat November's VRAM data as unreliable." (TheFPSReview, S10, 7 words). One per source.
- **Dates:** Dec 3 reports (Notebookcheck), Jul 15 2010 post, May 4 2018 article, Dec 5 2026 retrieval, all as stated by the sources.
- **Derived numbers:** 0.17, 0.12, 0.11 gaps; 3.6755, 3.5669, 3.6161, 3.5618 products; 38.5% fall; 23.97% August language share; 105,878 and 239,665 sample thresholds; -0.26 to +0.17 gap series. All reproduced in `numbers-check.py`.
- **Causal words:** no sentence says a language shift or duplicate submissions caused a spike. Mechanisms are labeled suggestions or speculation.
- **Superlatives:** "most popular" appears only in quotation of the headline question and in the title of cited pieces. "First" is used for ranking on a named table.

Result: CONFIRMED for observations; INFERRED for claims 9 and 32; SPECULATIVE for claim 33; UNSUPPORTED claims removed (see above).
