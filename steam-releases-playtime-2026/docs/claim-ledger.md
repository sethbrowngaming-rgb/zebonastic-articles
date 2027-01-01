# Claim ledger: More Games, Less Playtime

Article: `more-games-less-playtime.html`. Research date: January 1, 2027. Source numbers match the article.

How read: Valve's yearly Steam-wide shares [1] were read from the data inside its public Replay pages for 2022 to 2026, on three different pages that agreed. No person's page is named here. The most-played lists [10] and store dates [16] were read as raw data, and the "Released in" labels were read from the rendered pages. The release count [9] was made with `count_releases.py`, results in `steam_counts.json`. SteamDB's page blocks automated reading, so its figures come from [2] and [3]. TweakTown [4] was seen as a headline only. The other articles were read in full.

## Main claims
| # | Claim | Class | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| C1 | SteamDB counts 36,144 games released on Steam in 2026 and 21,132 in 2025, up 71% | Observation | [2], [3] | Confirmed as reported. SteamDB's own page not read | SteamDB revises its counts |
| C2 | Steam's store listed 34,115 games dated 2026 and 18,708 dated 2025 on January 1, 2027, up 82% | Observation (own count) | [9] | Confirmed for that day and a signed-out visitor | Removed games make older years look smaller |
| C3 | New games' share of playtime: 17%, 9%, 15%, 14%, 10% for 2022 to 2026 | Observation | [1] | Confirmed | None. The same five figures appear in [8] |
| C4 | Releases rose in both 2023 and 2024 while the share fell, then rose | Observation | [1], [9] | Confirmed | None |
| C5 | The release count alone does not set the share | Interpretation | C4 | Strong inference. Five points only | A threshold that only bites above some number of games |
| C6 | Kotaku's "third year in a row" does not match its own list | Observation | [8] | Confirmed | Kotaku may mean something it does not explain |
| C7 | Extra new games can only add hours to the new-games side directly | Interpretation (arithmetic) | [1] | Confirmed as logic | They can still bury other new games |
| C8 | 1,925 of 11,127 games, demos and add-ons in November had more than 10 players at once | Observation (an estimate) | [11] | Confirmed as stated. Alinea's estimate | Short single-player games can sell without a crowd |
| C9 | Those small releases could reach about 1% of the players in the top 100, at most | Interpretation (arithmetic) | [11], [12] | Strong inference | The 7.4 million is one holiday moment |
| C10 | New games in the 100 most played: 12, 12, 16, 18, 11 to 13 | Observation (own lookup) | [10], [16], [14] | Confirmed, with one undated entry in each of 2022 to 2024 and two unidentified in 2026 | Valve may adjust the 2026 list |
| C11 | The fall was more likely decided among a few dozen big games | Interpretation | C7 to C10 | Moderate. 2022 does not fit the pattern | Crowding caused the lack of new hits |
| C12 | Part of the rise of the oldest group is games crossing the eight-year line | Interpretation | [1], [10], [16], [21] | Strong inference that it happens. Size not known | None for the direction |
| C13 | Valve's Replay data dates Palworld to 2024 in one year and to 2026 in the other, and its chart labels it "Released in 2026" | Observation | [1], [10], [16] | Confirmed | None |
| C14 | Palworld's 2026 hours were counted as new-release playtime | Interpretation | C13 | Strong inference. Valve publishes no rule | Replay may use a separate list |
| C15 | 43% of 2026's games came out in October to December, against 29% in 2025 | Observation (own count) | [9] | Confirmed for the store's current dates | Removed games may be spread unevenly |
| C16 | 2,439 games dated December 15 to 31 fall outside Replay's period | Observation | [1], [9] | Confirmed | None |
| C17 | New releases' share of Steam revenue in first halves: 29%, 27%, 21% | Observation (an estimate) | [15] | Confirmed as stated. Alinea's estimate | None |
| C18 | Hours on new games probably fell, not just the share | Interpretation | [1], [19] | Strong inference | Each user may play far more hours than before |
| C19 | GTA VI on consoles may have drawn players away | Reported opinion | [6], [18] | Speculation. At most 26 days of the period | None |
| C20 | Too many releases caused the fall | Reported or implied by some outlets | [5], [6] | Not shown. Not ruled out | C11, C12, C15, C19 |

## The arithmetic
- 36,144 / 21,132 = 1.710. 34,115 / 18,708 = 1.824.
- Own count: 2022 10,102; 2023 11,831 (+17.1%); 2024 16,014 (+35.4%); 2025 18,708; 2026 34,115.
- 11,127 - 1,925 = 9,202. x 10 = 92,020. / 7,402,037 = 1.2%.
- Whole year: 36,144 x 83% x 10 = about 300,000. / 7,402,037 = 4.1%. Uses November's 83% for every month.
- October to December: (3,989 + 5,804 + 4,884) / 34,115 = 43.0%. 2025: (1,809 + 1,926 + 1,601) / 18,708 = 28.5%.
- Average days on sale by December 14: monthly totals placed at mid-month. 2026 134, 2025 165.
- Hours: 14 / 10 = 1.40. With rounding, 13.5 / 10.5 = 1.29 and 14.5 / 9.5 = 1.53. 43.5 / 41.6 = 1.046.
- Top 100, first sold that year, counts test versions and new editions. 2025 includes the Battlefield 6 beta and GTA V Enhanced. Without them it is 16.
- By Valve's own "Released in" labels the counts are 13, 13, 16, 19 and 14. The labels use full-release dates.
- 2018 games in the 2026 top 100: The Forest, Rust, Subnautica, Monster Hunter: World, House Flipper, Overcooked! 2, Among Us, Bloons TD 6.

## Removed or left out for lack of support
- That AI tools caused the rise in releases. Game Rant says so. It is a separate question and this article did not test it.
- Valve's 2022 split of the two older groups. It does not match later years.
- A correlation figure for five points. It would suggest more certainty than five points can give.
- Any estimate of how many hours GTA VI or Palworld took.
