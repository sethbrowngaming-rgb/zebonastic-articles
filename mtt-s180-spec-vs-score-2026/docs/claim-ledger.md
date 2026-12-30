# Claim ledger: The Spec Sheet and the Score

Article: `spec-sheet-and-score.html`. Research date: December 30, 2026. Source numbers match the article.

How read: the stock exchange filing [1] was read in full in Chinese. Both videos [6], [7] were watched to the result screen, and the second was enlarged to read it. The UL pages [8] to [11] were read in full. The NVIDIA table [5] and the 3DMark medians [12] were read as raw data. Chinese, German and Russian sources were read in the original, and translations are the article's own. The Chinese launch slides were seen only through the press.

## Main claims
| # | Claim | Class | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| C1 | Moore Threads lists 57.6 teraflops, 96 GB and 920 GB per second for the MTT S180 | Observation (the company's figures) | [2], [3], [4] | Confirmed as stated | none |
| C2 | The RTX 5080 works out at 56.3 teraflops | Observation (arithmetic on NVIDIA's figures) | [5] | Confirmed | Real cards often run above the listed clock |
| C3 | One filmed Speed Way run scored 3,461 at 34.62 frames per second | Observation | [6], [7], [13], [14] | Confirmed as filmed. Not confirmed through the public database [14] | A setting changed off camera |
| C4 | The two videos show the same run | Interpretation | [6], [7] | Strong inference: same score, same decimal, posted about five minutes apart | Two runs with the same result |
| C5 | Middle uploaded scores are 9,379 for the RTX 5080 and 3,570 for the RTX 5060 | Observation | [12] | Confirmed on December 30 | Uploads include overclocked cards |
| C6 | NVIDIA cards get 140 to 193 points per teraflop, and the S180 gets 60 | Observation (arithmetic) | [2], [5], [12]; method from [13] | Confirmed for these inputs | An early driver lowers the S180 figure |
| C7 | The gap is not explained by peak computing power or memory speed | Interpretation, using the Roofline model | [2], [5], [15] | Strong inference | The S180's real clock may be below the one behind the 57.6 |
| C8 | UL says to compare 3DMark scores only when approved drivers are used | Observation | [8] | Confirmed | none |
| C9 | Moore Threads does not appear on UL's approved driver page | Observation | [8] | Confirmed on December 30 | UL may add it later |
| C10 | Four reports on the score did not mention the approval rule | Observation | [13], [14], [24], [25] | Confirmed for those four | Other reports may have |
| C11 | The result screen shows a warning triangle and no game estimate | Observation | [7] | Confirmed as filmed. The text behind the triangle is not readable | It may refer to something other than the driver |
| C12 | The filing says the card is mainly for personal AI computing, creative work and entertainment, with no sales revenue yet | Observation | [1] | Confirmed | none |
| C13 | The MTT S80 averaged 42 frames per second in four games where a GTX 1650 averaged 117 | Observation | [16] | Confirmed as measured in March 2024 | The two cards ran with different processors |
| C14 | The S80 had about 4.8 times the teraflops of a GTX 1650 | Observation (arithmetic) | [5], [16] | Confirmed | The company's page says 14.7, which gives 4.9 |
| C15 | Drivers raised the S80's Fire Strike score from 3,365 to 8,147 | Observation | [16] | Confirmed | none |
| C16 | In September 2026 the S80 still showed only a handful of test games without errors | Observation | [23] | Confirmed as reported | none |
| C17 | The 15 times and 50 times promises are against the S80 | Reported, not stated by the company to investors | [19], [20], [21] | Moderate | Another baseline |
| C18 | The S80 has no ray tracing hardware | Observation | [17] | Confirmed | none |
| C19 | The 7 times AI figure is for reading a prompt, and writing was 2.2 to 2.9 times as fast | Observation (the company's test, through the press) | [3], [21] | Confirmed as stated | none |
| C20 | The AI gap comes from memory size | Reported by a Chinese site | [21] | Weak to strong inference | The rival was set up badly |
| C21 | The card carries two chips in one package | Interpretation from pictures | [2] | Strong inference | none |
| C22 | Better drivers will probably raise the score | Interpretation | [6], [16] | Weak to strong inference | The hardware is the limit |
| C23 | A related card, the MTT S4000, matched or beat an RTX 4060 in several tests in July 2025 | Community report | [26], [27] | Tier 3. Unverified, and used as evidence against the article's pattern | The gaming card may differ from the workstation card |

## The arithmetic
- Teraflops = cores x 2 x boost clock in GHz / 1,000. RTX 5080: 10,752 x 2 x 2.62 = 56.3. RTX 5060: 3,840 x 2 x 2.50 = 19.2. GTX 1650: 896 x 2 x 1.665 = 2.98.
- 57.6 / 56.3 = 1.02. 920 / 960 = 0.96.
- 3,461 / 9,379 = 37%. 3,461 / 3,570 = 97%. 9,379 / 3,461 = 2.7.
- 34.62 x 100 = 3,462. The screen shows 3,461, which fits rounding.
- 14.4 / 2.98 = 4.8. 42 / 117 = 36%.
- 8,147 / 3,365 = 2.42. 3,461 x 2.42 = about 8,380. Used only to show scale.

| Card | Middle score | Teraflops | Points per teraflop |
|---|---|---|---|
| RTX 5090 | 14,640 | 104.9 | 140 |
| RTX 5080 | 9,379 | 56.3 | 166 |
| RTX 5070 Ti | 7,903 | 43.9 | 180 |
| RTX 5070 | 5,963 | 30.8 | 193 |
| RTX 5060 Ti | 4,170 | 23.7 | 176 |
| RTX 5060 | 3,570 | 19.2 | 186 |
| RTX 3070 | 3,482 | 20.4 | 171 |
| MTT S180 | 3,461 (one run) | 57.6 | 60 |
| RTX 4060 Ti 8 GB | 3,226 | 22.1 | 146 |
| RTX 4060 | 2,663 | 15.1 | 176 |

## Removed or left out for lack of support
- That the score is fake or that the driver cheats. Nothing suggests it.
- What the warning triangle says. It is not readable.
- The type of memory. Press sites worked out LPDDR5X from the speed, and the company has not confirmed it.
- Why the card gets so few points per teraflop. Four explanations are listed, and none is picked.
- Any forecast of the final score or the price.
- That the S180 has the S80's faults. It is a new design.
