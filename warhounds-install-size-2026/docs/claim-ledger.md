# Claim ledger: One Setting, 82 Gigabytes

Article: `one-setting-82-gigabytes.html`. Research date: December 29, 2026. Source numbers match the article.

How read: the studio's December 28 post [1] was read in full on X. Steam posts [8], [14], [15] and [18] were read through Steam's news feed. The two Steam threads [6], [7] were read live, and the developer replies carry Steam's "[developer]" badge. The store records [4], [5] were read as raw data. The studio's December 24 apology was read through GamerFuzion [17] and Pure Xbox [2], not on X.

## Main claims
| # | Claim | Class | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| C1 | The studio says an unnecessary batching configuration made the Xbox build much bigger than the PC version, raised memory use and contributed to crashes | Observation (the studio's statement) | [1] | Confirmed as stated | The studio may be simplifying |
| C2 | The studio says the build went from about 100 GB to 18 GB with nothing removed | Observation (the studio's statement) | [1], [2] | Confirmed as stated | none |
| C3 | The new Xbox package is 19,185,852,416 bytes, which is 19.2 GB, or 17.9 in units of 1,024 | Observation | [5] | Confirmed | It is a download size and may differ a little from the space used |
| C4 | The old build was about 100 GB | Observation (the studio's statement) | [1] | Not checked independently | The figure is rounded |
| C5 | The Steam version is a 25.3 GB download that takes up 75.0 GB | Observation | [4]; a player reported 28 GB and 75 GB in August [6] | Confirmed on December 29 | Read through a service that republishes Steam's data |
| C6 | The Microsoft Store Windows version is 24.8 GB | Observation | [5] | Confirmed | none |
| C7 | The gap between the old Xbox build and the PC version is about 30 GB or closer to 80 GB, depending on which PC figure is meant | Interpretation (arithmetic) | [1], [4], [5] | Strong inference | The studio may have meant another build |
| C8 | Warhounds is made with Unity | Observation (the studio's statement) | [8] | Confirmed as stated | none |
| C9 | Static batching copies a shape for every object that uses it and stores the copies in a combined mesh, which takes more memory | Observation | [9], [10] | Confirmed | none |
| C10 | "Batching" in the statement means static batching | Interpretation | [1], [9], [12] | Strong inference | A custom system, or loose wording |
| C11 | Static batching at build time makes the built files bigger | Interpretation, with a community report | [9], [10], [13] | Strong inference. The manual speaks of memory, not file size | The forum case may be a bug and not normal behavior |
| C12 | 82 GB is possible for a game with more than 250 locations | Interpretation (arithmetic) | [6], [13] | Weak to strong inference | Uneven spread; different point sizes |
| C13 | Moved copies do not compress away as exact copies can | Observation on made-up data | [19] | Confirmed for the test, weak inference for real games | Unity's own format may compress differently |
| C14 | Helldivers 2 went from about 154 GB to 23 GB on PC by removing copies made on purpose | Observation (the studio's statement) | [14], [15] | Confirmed as stated | none |
| C15 | A developer got 3.26 GB and 5.78 GB from one project built two ways with static batching on | Community report | [13] | Tier 3. Not confirmed by Unity | A setting in that project |
| C16 | Compression may have changed as well | Interpretation | [1], [4], [5] | Weak inference | The extra words in the post may describe the same fix |
| C17 | The Steam version may be large because its files are not compressed | Hypothesis | [4], [11]; a player's comment [6] | Weak inference, labeled unverified | The same batching fault; both |
| C18 | In August the studio put the PC size down to content and said a smaller build would probably come | Observation | [6], [7] | Confirmed | none |

## The arithmetic
- 100 GB - 18 GB = 82 GB. 82 / 100 = 82%.
- 82 GB / 250 locations = 328 MB each. 328 MB / 48 bytes = 6.8 million points. In units of 1,024, 82 GB is 88 billion bytes, which gives 352 MB and 7.3 million points. The article says "roughly 330 MB" and "about 7 million".
- 48 bytes = position (12) + normal (12) + tangent (16) + one texture coordinate (8), as 32-bit numbers. This is an assumption, not a figure from the studio.
- 75.04 / 19.19 = 3.9. 75.04 / 25.27 = 3.0.
- If the studio counts in units of 1,024, its 100 GB is 107.4 billion bytes. The gaps are then 32, 82 and 83 billion bytes. In decimal units they are 25, 75 and 75.

## The file size test (`copy-test.py`)
| Case | As saved | LZMA, whole file | zlib, 128 KB pieces |
|---|---|---|---|
| Stored once | 0.48 MB | 0.21 MB | 0.30 MB |
| 100 exact copies | 48.00 MB | 0.22 MB | 30.25 MB |
| 100 moved copies | 48.00 MB | 22.93 MB | 36.96 MB |

I also tried to measure static batching directly with the Unity editor on this PC. It has no active license, so the test did not run and nothing from it is used.

## Removed or left out for lack of support
- That the Steam version has the same fault. The evidence does not show it.
- That the crashes are fixed. No independent test turned up.
- That static batching is a mistake in general. Unity recommends it for one of its rendering systems.
- That the build tool fault in [13] affected Warhounds. It is listed only as a possibility with no evidence behind it.
- Any figure for how much of the 82 GB came from each cause.
