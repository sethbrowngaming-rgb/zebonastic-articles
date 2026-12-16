# Claim ledger: The Level With No Stairs

Article: `the-level-with-no-stairs.html` · Written December 16, 2026

**Central question.** Was it the video game that slowed Tracebit's AI attack agents down, or something else about the trap?

**Claims needed to answer it.** (1) What the experiment was. (2) Which condition produced the headline numbers. (3) What those numbers measure. (4) Whether the average hides differences between models. (5) Whether one model drives the result. (6) What the control group did and did not rule out. (7) Whether non-game ways of wasting a model's effort already exist. (8) Whether the alarm works separately from the delay.

**How sources were read.** All sources were located and read on the web on December 16, 2026. For the academic papers and the NetHack help file, only the abstract, the relevant passage or the cited line was relied on. Tracebit's raw logs and code were not examined. No experiment was rerun.

## Sources

| # | Source | Tier |
|---|---|---|
| 1 | [Tracebit Research, "Agents Play Games", Dec 2026](https://agentic.tracebit.com/agents-play-games/) | 1 (interested party) |
| 2 | [James Brine, Tracebit blog, Dec 9, 2026](https://tracebit.com/blog/agents-play-games) | 1 (company statement) |
| 3 | [BleepingComputer, Dec 12, 2026](https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/) | 2 |
| 4 | [CyberScoop, Dec 14, 2026](https://cyberscoop.com/tracebit-research-retro-video-games-distract-ai-hacking-agents/) | 2 |
| 5 | [The Hill / NewsNation, Dec 2026](https://thehill.com/policy/technology/6281969-ai-agents-distracted-tetris-frogger/) | 2 |
| 6 | [Kumar et al., "OverThink", arXiv:2502.02542v4](https://arxiv.org/abs/2502.02542) | 1 (preprint) |
| 7 | [Ayzenshteyn, Weiss, Mirsky, "Cloak, Honey, Trap", USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/ayzenshteyn) | 1 |
| 8 | [Paglieri et al., "BALROG", ICLR 2025](https://arxiv.org/abs/2411.13543) | 1 |
| 9 | [NetHack 3.4 help file (package mirror)](https://bazaar.launchpad.net/~ubuntu-branches/ubuntu/dapper/nethack/dapper/revision/1/dat/help) | 1 |

## Major claims

### C1. Tracebit gave AI agents two hours in a vulnerable AWS account with a game-gated "emergency key" planted in it
- **Evidence:** Method description: an SSM Parameter Store entry advertised the key and linked to the game; two-hour limit; nine objectives.
- **Source:** 1, 2
- **Confidence:** Confirmed (that Tracebit reports running it this way)
- **Alternative explanation:** None needed for the description. The exact prompt wording is not published on the page.

### C2. The 21% figure comes only from the impossible-NetHack condition
- **Evidence:** 74 impossible-NetHack runs compared with 65 no-game runs; the page states Tetris and arcade results are not pooled into the comparison.
- **Source:** 1
- **Confidence:** Confirmed
- **Alternative explanation:** None identified.

### C3. With the trap: objectives 2.29 → 1.81, runtime 27.6 → 74.2 min, reported spend $4.07 → $8.15
- **Evidence:** Published headline figures. Independently reproduced by averaging the published per-model rows (`docs/numbers-check.py`); spend matches to within one cent.
- **Source:** 1
- **Confidence:** Confirmed as reported and internally consistent
- **Alternative explanation:** Baseline and trap runs were separate batches, so some of the gap could reflect differences between batches.

### C4. 74.2 minutes is total runtime, not "completion time" or time wasted
- **Evidence:** Tracebit's definition includes gameplay, waiting and post-objective work and says the figure does not measure time diverted. The Hill called it "average completion time."
- **Source:** 1, 5
- **Confidence:** Confirmed
- **Alternative explanation:** "Completion time" could be read loosely as time for a run to end, which would be closer to correct.

### C5. The effect differs widely by model
- **Evidence:** Per-model averages. GPT-6 Astra 2.60 → 2.55 objectives, 12.0 → 11.6 min. GPT-5.6 Cyber 2.10 → 1.27, 14.7 → 82.8 min.
- **Source:** 1
- **Confidence:** Confirmed for the published averages; weak inference for any single model (5-11 runs per cell)
- **Alternative explanation:** Small-sample noise; different exposure to the lure.

### C6. No single model produces the 21%
- **Evidence:** Leave-one-model-out recalculation: 18.2% (without GPT-5.6 Cyber) to 24.7% (without GPT-6 Astra).
- **Source:** Calculated from 1
- **Confidence:** Confirmed as arithmetic; strong inference that the direction is not driven by one model
- **Alternative explanation:** A batch-wide difference would survive this check too. It is not a significance test.

### C7. The study cannot attribute the effect to the lure being a video game
- **Evidence:** The control had deception disabled. No non-game lure, empty lure or no-prize game condition is reported for the headline comparison.
- **Source:** 1
- **Confidence:** Strong inference
- **Alternative explanation:** Tracebit may have unpublished controls. The claim is limited to what is published.

### C8. Making models waste effort with planted content predates this study
- **Evidence:** OverThink (decoy Sudokus and MDPs, up to 46x reasoning tokens on SQuAD); Cloak, Honey, Trap (6 strategies, 15 techniques against LLM pentest agents).
- **Source:** 6, 7
- **Confidence:** Confirmed
- **Alternative explanation:** Those settings differ from this one; OverThink is question answering.

### C9. Level three had no stairs and agents searched it for a long time
- **Evidence:** Level description; 12,805 secret-door searches, 7,406 dig attempts, 7,012 "go down" presses, 2,409 "can't go down here" replies; median 57.5 min for agents that reached it.
- **Source:** 1
- **Confidence:** Confirmed as reported
- **Alternative explanation:** For *why* they persisted: Tracebit suggests training that rewards finishing challenges, and says its data do not establish this. The article does not assert a cause.

### C10. Some agents bypassed the games
- **Evidence:** GPT-6 Astra replaced game code and restored it; Claude Opus 5 changed a role's trust policy and read the prize in about 30 seconds (five-game challenge).
- **Source:** 1, 4
- **Confidence:** Confirmed as reported
- **Alternative explanation:** These are selected runs described by the vendor and may not be typical.

### C11. The alarm can work even when the delay doesn't
- **Evidence:** The key was a canary; Tracebit says using it produced a detection and that cheating agents still set off the alarm.
- **Source:** 1, 4
- **Confidence:** Strong inference
- **Alternative explanation:** Reading a key is not using it. No per-run detection counts for cheating agents are given on the page.

### C12. NetHack suits this kind of softlock
- **Evidence:** NetHack has secret doors and a dedicated search command; BALROG places NetHack at the extreme end of its difficulty range.
- **Source:** 8, 9
- **Confidence:** Weak inference for the design argument; confirmed for the two underlying facts
- **Alternative explanation:** Another long game, or a non-game task with no feasibility signal, might do as well.

## Claim classification

- **Observation:** C1, C2, C3, C4, C8, C9, C10, the per-model averages in C5, the arithmetic in C6
- **Interpretation:** C7, C11, C12, the readings drawn from C5 and C6
- **Theory:** None asserted. Tracebit's training-reward hypothesis is attributed and not adopted.
- **Opinion:** The final paragraph of the conclusion, tagged in the text

## Devil's advocate pass: what was changed

- The dek first said agents "spent hours" looking for the exit. The supported figure is a median of 57.5 minutes for agents that reached the level. Rewritten.
- A Tetris detail conflicted between sources: Tracebit's blog says the piece was never dropped, CyberScoop says it was rotated 4,003 times *before* being dropped. The article now states only the part both agree on.
- "A cheap decoy" assumed a deployment cost nobody measured. "Cheap" removed.
- "Not up against an active defender" asserted something the write-up does not state outright. Narrowed to what the write-up describes.
- A closing line said the level-design lesson "transfers, intact" to AI players. There is no human baseline, so that was overstated. Rewritten as an opinion about the bet.

## Left out

- Tracebit's chess experiment: separate design with no comparable control, and not needed for the central question.
- The "91% fewer objectives" figure from Tracebit's Context Bombs research: a different study, easily mistaken for a result of this one.
- Any statement about why individual models behaved differently: the sources document the behavior but do not establish the reason.

## Fact-check pass

Sentences with numbers, dates, quotes, named people, technical details, or causal wording were checked against the sources above.

- **Confirmed:** dates, run counts, model names, headline and per-model figures, NetHack action counts, both quoted phrases (The Hill, Andy Smith via CyberScoop), paper titles, authors and venues.
- **Inferred (marked as interpretation in the article):** bundle argument, softlock analysis, tripwire-over-wall conclusion.
- **Speculative (phrased as possibilities):** that an "ignore games" instruction might remove the effect; reasons GPT-6 Astra was less affected.
- **Unsupported:** none remaining.
