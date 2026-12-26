# Claim ledger: Who Was Driving?

Article: `who-was-driving.html`. Research date: December 26, 2026. Source numbers match the article.
How read: the Censys report [1], owner's notice [2], moderator's posts [3], WP Rocket pages [8], Patchstack [9], CVE record [10], arXiv abstract [11], Anthropic [12], fractureiser timeline [13] and HeyDay report [5] were read as page text on this PC. Kotaku [4], HeyDay [6] and Bitdefender [14] were read through a retrieval tool, with key lines of [6] and [14] checked again in the page text.
All facts about what the attacker's files contain rest on one company's reading of them. The raw files are not public, as far as I found.

| # | Claim | Class | Source | Confidence | Alternative explanation |
|---|---|---|---|---|---|
| C1 | Downloads on Vimm's Lair were swapped for Windows malware on Dec 21, 2026 | Observation | [1], [2], [3] | Confirmed (researchers and owner agree) | none |
| C2 | Five sites had downloads swapped; account data was copied from two more | Observation | [1] | Confirmed as reported by one firm | Other sites may be missing from the files |
| C3 | The attacks were run through PentestCode, an open-source AI agent, steered with short Russian instructions | Observation | [1], [3] | Strong inference: one firm read the logs; [3] repeats [1] | none found |
| C4 | At least two public projects are called PentestCode; Censys does not say which | Observation | [1], GitHub search, [7] | Confirmed | Censys may consider it obvious |
| C5 | Censys names no AI model | Observation | [1] | Confirmed (full text searched) | It may be known but unpublished |
| C6 | Agent credited with finding a way into each site, placing scripts, changing downloads; operator credited with goal, added targets, instructions | Observation | [1] | Confirmed as the report's wording | The wording may be loose |
| C7 | The report credits later steps on Vimm's Lair to "the operator", a word it also uses for work done through the agent | Observation | [1] | Confirmed | Loose wording, not a finding about who did it |
| C8 | The five published instructions state aims, not technical steps | Interpretation | [1] | Weak to strong inference | Censys chose five examples; others may be technical |
| C9 | Vimm's Lair: 56 minutes from database control to swapped files; Ziperto 16 minutes; MyRealGames 14 h 10 min | Observation, own subtraction | [1] | Confirmed arithmetic | Entries may mark the start or the end of a step |
| C10 | Overlapping work on two sites is consistent with an agent working in parallel | Interpretation | [1] | Weak inference | Ordinary scripts, or more than one person |
| C11 | MemuPlay flaw public since Mar 7, 2022; 1,749 days before use | Observation, own count | [1], [10] | Confirmed | none |
| C12 | Ziperto flaw fixed Nov 19, 2026; 32 days before use | Observation, own count | [1], [8] | Confirmed | none |
| C13 | First recorded attempt on that flaw Nov 25, by hand; automated campaigns within a day | Observation | [9] | Confirmed as Patchstack's own data | Other firms may have seen earlier attempts |
| C14 | Upload feature removed 2 h 26 min after the swap; script on all pages 3 h 9 min after that; repair program failing by 08:51 UTC | Observation | [1] | Confirmed as reported | none |
| C15 | Second wave fits a cleanup that closed one route while another stayed open | Interpretation | [1], [2] | Strong inference | The attacker may have found a new route |
| C16 | Attacker reached the database and could have accessed hashed passwords; files back online | Observation (owner's words) | [2], [5] | Confirmed as stated; not checked independently | none |
| C17 | Number of people infected is unknown; 525 submissions from 453 sources are not infections | Observation | [1], [5] | Confirmed | none |
| C18 | One agent placed second against ten professionals; agents had more false positives | Observation | [11] | Confirmed from the abstract | University network, authorized test |
| C19 | AI did 80 to 90% of a 2025 spying campaign, 4 to 6 human decision points, some invented results | Observation (company's account) | [12] | Strong inference; self-reported by the AI's maker | The share is an estimate |
| C20 | Fractureiser turned Minecraft mods into malware in 2023; no AI is mentioned | Observation | [13], [14] | Confirmed that neither source mentions AI | Absence of a mention is not proof |
| C21 | The build time on the analyzed file is 31 minutes after the first swap on Vimm's Lair | Observation, own comparison | [1] | Confirmed arithmetic | Altered stamp, or an earlier build |
| C22 | The agent's likely contribution was range and pace | Interpretation | [1], [11] | Weak to strong inference | The agent may have been decisive; the split is not published |
| C23 | Site counts differ: seven targets (Censys), Vimm's Lair plus at least six (owner), six in all (moderator) | Observation | [1], [2], [3] | Confirmed | Different counting rules |

Removed for lack of support: any success rate; any count of victims; any claim about which AI model was used; any nationality or government link; "first AI attack on a game site"; "the AI attacked on its own".
