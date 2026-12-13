# Claim ledger: Two Thresholds

Article: `unreal-eula-5-9.html` · Compiled December 13, 2026

**Central question:** For someone who makes and releases something with Unreal Engine, what does the December 10, 2026 license change, and what stays the same?

**Claims needed to answer it:** (1) what the $10 million figure applies to; (2) whether royalty terms changed; (3) what counts as royalty revenue and as one product; (4) what may now be shared; (5) which license governs which project.

**How sources were read:** Epic's current license, previous license, change log, announcement and FAQ were read as page text on December 13, 2026. This is a reading by a non-lawyer. It is not legal advice.

Confidence levels: Confirmed, Strong inference, Weak inference, Speculation. Source tiers follow the GRW hierarchy. Numbers match the article's source list.

## Sources

| # | Source | Tier |
|---|---|---|
| 1 | Epic Games, Unreal Engine End User License Agreement, updated Dec 10, 2026 | 1 |
| 2 | Epic Games, Unreal Engine EULA, previous version (update 22) | 1 |
| 3 | Epic Games, Unreal Engine EULA Change Log | 1 |
| 4 | Epic Games, "What's changing in the Unreal Engine EULA with 5.9", Dec 10, 2026 | 1 |
| 5 | Epic Games, Unreal Engine licensing page | 1 |
| 6 | Epic Games, Unreal Engine FAQ | 1 |
| 7 | Epic Games, "Unreal Engine 5.9 Released", developer forums, Dec 10, 2026 | 1 |
| 8 | Epic Games, pricing announcement, Mar 12, 2024 | 1 |
| 9 | GamingOnLinux, report on the 5.9 license, Dec 11, 2026 | 2 |
| 10 | Godot Engine, license page | 1 |

## Observations

| # | Claim | Evidence | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| O1 | A new license took effect with Unreal Engine 5.9 on Dec 10, 2026 | License date; announcement; release post | 1, 4, 7 | Confirmed | None |
| O2 | The revenue threshold for seat licenses rose from $1,000,000 to $10,000,000 in company gross revenue over the last 12 months, counting the corporate group, advances and funds raised | Previous §6(b)(i); current §19(b); change log | 1, 2, 3 | Confirmed | None |
| O3 | Seats apply to developing Royalty-Free Products. Under the previous license too, a team that only made games offered to the public needed none | Previous §3(a) and §6(a); current §19(a); license page | 1, 2, 5 | Confirmed | A team that also did other Unreal work could still have needed seats |
| O4 | A seat costs $1,850 per year | Licensing page, FAQ, 2024 announcement | 5, 6, 8 | Confirmed (list price) | Custom agreements may differ |
| O5 | The royalty rate is 5%. The first $1,000,000 of lifetime gross revenue per Royalty Product and quarters under $10,000 are excluded. Both versions say so | Previous Royalty Addendum; current §21, §22(b) | 1, 2 | Confirmed | Reduced rates exist through Epic programs |
| O6 | Royalty revenue is counted before store or platform fees | Current §22(a); previous addendum counts revenue "regardless of who receives" it and gives a store example | 1, 2 | Confirmed | None |
| O7 | A user who only creates Linear Products (such as rendered video) needs no seat at any company size | §19(b); announcement | 1, 4 | Confirmed | None |
| O8 | Single-client work-for-hire is royalty-free only when the product is for the client's private use, under a written agreement giving the client authorship or copyright, with no further distribution | §17(c) | 1 | Confirmed | None |
| O9 | The new revenue list names sponsorships, brand integrations, product placements, wrapper advertising, data or telemetry monetization and Product Hardware. The previous list did not name these | §22(a) compared with previous addendum (text search: no "sponsorship" or "hardware" in the old version) | 1, 2 | Confirmed (that the wording is new) | The old catch-all clause may already have covered several of them |
| O10 | Epic's change log says the update expands the revenue in the royalty calculation and broadens the definition of "Ports" | Change log text | 3 | Confirmed (Epic's words) | None |
| O11 | Old Port test: another platform, OR crossplay/multiplayer compatible WITH substantially similar gameplay. New test: another platform, OR crossplay/multiplayer compatible, OR continued gameplay progression, OR substantially similar gameplay | Previous addendum; current §18 | 1, 2 | Confirmed | None |
| O12 | A Royalty Product includes its Ports | §18 | 1 | Confirmed | None |
| O13 | Engine source, modified or not, may be shared with anyone with a copy of the license. Before, sharing was limited to licensees, apart from short snippets | §3; FAQ; announcement | 1, 4, 6 | Confirmed | None |
| O14 | Publicly distributing modified engine code in source form gives Epic a broad, perpetual, royalty-free license to it | §5 | 1 | Confirmed | None |
| O15 | The previous license already gave Epic a license to code submitted through Epic's forums, wiki, GitHub network or repositories | Previous "Contributions" clause | 2 | Confirmed | None |
| O16 | A fork of the engine or editor must say it is an independently maintained fork, and engine code cannot be relicensed under MIT, GPL or another license | §7; announcement | 1, 4 | Confirmed | None |
| O17 | Each engine version is governed by the license Epic provided with it; a product mixing versions is governed by the license of the newest one | §8(a) | 1 | Confirmed | A separate custom license takes priority where it conflicts |
| O18 | The FAQ ties the new sharing right to being on 5.9 or later, or re-accepting the license on or after Dec 10 | FAQ text | 6 | Confirmed (that the FAQ says so) | The FAQ and §8(a) may be describing two routes to the same terms |
| O19 | A Release Form is required before distributing a revenue-generating Royalty Product. This was true before | §20; previous addendum | 1, 2 | Confirmed | None |
| O20 | Epic's FAQ says two games that each earn $600,000 owe nothing | FAQ text | 6 | Confirmed (that the FAQ says so) | The example does not say how alike the two games are |
| O21 | For its reduced-royalty program, Epic treats a sequel with materially different content as a new product | FAQ text | 6 | Confirmed (for that program) | The program answer may not describe how §18 is applied |
| O22 | Godot is released under the MIT license, which asks for the copyright and license notice and no royalty | Godot license page | 10 | Confirmed | None |
| O23 | GamingOnLinux wrote that the new license is not open source, and judged the changes favorably | Article text | 9 | Confirmed (that it wrote so) | Definitions of "open source" are applied by others |
| O24 | Editors and tools built from the engine could previously be distributed only through Fab or a fork of Epic's GitHub network; they may now be distributed outside Epic's channels with a fork notice and a Release Form | Previous "Engine Tools" clause; change log | 2, 3 | Confirmed | None |
| O25 | Seats were announced on March 12, 2024 for non-game companies above $1M, from Unreal Engine 5.4, with the game royalty model unchanged | 2024 announcement | 8 | Confirmed | None |
| O26 | AI agents may use the engine, need no seat of their own, and the user is responsible for them; the previous license did not mention AI agents | §8(e), §19(a); announcement; text search of the previous version | 1, 2, 4 | Confirmed | None |
| O27 | Epic's FAQ says the license gives Epic no right to train AI models on developers' content or code | FAQ text | 6 | Confirmed (that the FAQ says so) | The §5 license to publicly posted engine changes is broadly worded |
| O28 | Seat subscribers who accept the new license may qualify for a full or prorated refund | Announcement | 4 | Confirmed | None |
| O29 | Eligible Launch Everywhere with Epic releases pay 3.5%; Meta Horizon (formerly Oculus) Store revenue has a $5,000,000 allowance | Announcement; §22(b); previous addendum | 1, 2, 4 | Confirmed | None |

## Calculations (hypothetical cases, not real products)

| # | Claim | Working | Confidence | Assumptions |
|---|---|---|---|---|
| C1 | A game with $1.5M lifetime gross owes $25,000 | 5% × (1,500,000 − 1,000,000) | Confirmed arithmetic | Every quarter after the first $1M earns at least $10,000; no Epic Games Store or Fab revenue; 5% rate |
| C2 | Ten users doing non-linear royalty-free work at a $4M company: $18,500 a year before, $0 now | 10 × 1,850 | Confirmed arithmetic | No other exception applies; list price |
| C3 | A sequel earning $800,000 owes $0 as a separate product, or $40,000 if it counts as a Port of a first game that already passed $1M | 5% × 800,000 | Weak inference | Turns on an unresolved reading of §18; same quarter assumptions as C1 |

## Interpretations and opinions

| # | Claim | Type | Basis | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| I1 | The $10M change does not alter costs for a developer whose only Unreal work is games released to the public | Interpretation | O2, O3, O5 | Strong inference | They may also do demos or client work where seats apply |
| I2 | The higher threshold mainly helps companies between $1M and $10M doing royalty-free work that is not linear | Interpretation | O2, O7 | Strong inference | Adoption and headcounts are unknown |
| I3 | "Standard royalties don't change" describes the rate and thresholds, not the revenue wording or the Port test | Interpretation | O5, O9, O10, O11 | Strong inference | The new wording may only spell out what the catch-all already covered |
| I4 | Read literally, the new Port test could treat a similar sequel as part of the first product | Interpretation | O11, O12 | Weak inference | Epic may apply it narrowly; O20, O21 point that way. The sentence does not limit "already released Royalty Product" to your own, which suggests it is not meant mechanically |
| I5 | Updating a released game to 5.9 brings the new license to all engine code in that game | Interpretation | O17 | Strong inference | A custom license would override |
| I6 | Publishing engine changes has a cost to weigh: Epic receives rights to them | Interpretation | O14, O15 | Strong inference | Code already pushed to Epic's network was licensed to Epic before |
| OP1 | For a developer selling games, the revenue and Port wording deserve more attention than the $10M figure | Opinion | I1, I3, I4 | Author's view | A contract or visualization studio would rank the seat change first |

## Evidence gaps (stated in the article, not filled)

- Why Epic chose $10 million. Epic states a general aim (easier to use, modify and share) and no reason for the number.
- How Epic will apply "substantially similar gameplay" to sequels.
- Whether re-accepting the license changes royalty definitions for a product still built on an older engine version.
- How many developers the threshold change affects.

## Removed during fact-check

| Draft wording | What happened | Reason |
|---|---|---|
| Work-for-hire studios no longer need seats | Narrowed to work for one client's private use | §17(c) does not cover games a client goes on to distribute |
| "Many" work-for-hire studios build games for public sale | Removed the quantity | No source gives one |
| Outside your own organization, no restrictions may be added | Replaced with the employee and contractor exception | §3 is more specific than the announcement |
| Nothing shows any developer paying more in practice | Narrowed to what the reviewed documents record | No billing was observed |
| Seat price credited to the license text | Credited to the licensing page | The price is not taken from the license |

## Devil's advocate review

| Challenge | Outcome |
|---|---|
| The revenue list is only clarification, so "rewritten" overstates it | Kept as "rewritten" (the text did change); the article says the old catch-all may have covered the new items |
| The Port reading is alarmist | Labeled a weak inference; both FAQ answers that cut against it are stated next to it |
| "Unchanged" conflicts with "expands the revenue included" | The article limits "unchanged" to rate, $1M allowance and $10,000 quarter |
| The free, unmonetized game case contradicts Epic's licensing page | Stated as an open tension in Limitations; the license governs |
| Three days is too soon to judge | Limitations state the read date and that no billing was observed |
