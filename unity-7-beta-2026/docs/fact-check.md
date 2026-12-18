# Fact-check pass and devil's advocate review

Every sentence with a number, date, quote, named person, technical specification, historical claim, or one of the words because / caused / designed / solved / proved / first / largest / always / never was classified. Classification: CONFIRMED (a source read says it), INFERRED (follows from sources, not stated), SPECULATIVE (labeled as a hypothesis in the article), UNSUPPORTED (removed or rewritten).

| # | Statement in the article | Class | Basis |
|---|---|---|---|
| 1 | July 21, 2026 press release; no rebuilding, no new language, “nothing broken in the transition” | CONFIRMED | [1] |
| 2 | Game Developer reported the promise as an update path that would not break builds | CONFIRMED | [4] headline |
| 3 | Beta 7000.0.0b1 opened Dec 14; b2 published by Dec 18 | CONFIRMED | [20], [21], [11] |
| 4 | Adam Smith, SVP Product – Engine; “shipped and production-verified” | CONFIRMED | [3] byline, [4] |
| 5 | 6.7 CoreCLR players experimental; “experimental releases are not supported”; .NET Standard 2.1 and C# 9 | CONFIRMED | [7] |
| 6 | The 6.7 Editor still ran scripts on Mono | CONFIRMED | [15] |
| 7 | March update placed a CoreCLR Editor and non-experimental desktop player in a 6.8 alpha | CONFIRMED | [8] |
| 8 | By July Unity described CoreCLR as arriving in Unity 7 | CONFIRMED | [3] |
| 9 | Landing page heading adds “major”; FAQ answer text not retrieved; “designed to feel like the 6.x upgrades you’ve already done” | CONFIRMED | [2]; the heading differs between a fetch and an excerpt (stated in the article) |
| 10 | Press release lists five pillars, one of them no breaking changes | CONFIRMED | [1] |
| 11 | Recap: upgrade guide, Project Auditor in Unity 6, 68 popular Asset Store packages tested | INFERRED | [3], read in translated copies (stated in Limitations) |
| 12 | “Remove support for mono desktop players” in alpha 7 | CONFIRMED | [10] |
| 13 | Mono Editor and macOS Intel support removed (b2) | CONFIRMED | [11] excerpt |
| 14 | Progressive CPU Lightmapper removed; follows Default Light Baker; LightingSettings.lightmapper deprecated | CONFIRMED | [10] (verbatim deprecation line), [11] excerpt |
| 15 | Managed Stripping Low removed; projects open on Minimal; may increase build size | CONFIRMED | [11] excerpt |
| 16 | Entities Journaling removed; deprecated in 6.5 | CONFIRMED | [10] |
| 17 | IL2CPP Math.Pow and MathF.Pow updated to match .NET | CONFIRMED | [10]; effect not stated, article says so |
| 18 | Intel Macs deprecated 6.6 and 6.7, unavailable from 6.8; 6.7 LTS two years | CONFIRMED | [9] |
| 19 | June update: 6.7 LTS is the last release built on Mono | CONFIRMED | [7] |
| 20 | 6.0 manual flags Low for future deprecation; 6.7 beta manual says CPU lightmapper deprecated and to be removed | CONFIRMED | [12], [13]; first dates unchecked (stated) |
| 21 | Six of seven table rows have an earlier notice | CONFIRMED | numbers-check.py |
| 22 | “Notice answers a fairness question, not a compatibility one” | INFERRED | labeled INTERPRETATION |
| 23 | 6.6 post: “minor code changes” best preparation | CONFIRMED | [6] |
| 24 | 6.7 LTS blog: Project Auditor flags Mono-specific behavior | CONFIRMED | [5], [21] |
| 25 | Manual points to a summary of “breaking changes” | CONFIRMED | [15] |
| 26 | Upgrade guide discusses statics and floating point | INFERRED | [16], read in part (stated) |
| 27 | Table 3 examples from 6.3, 6.6, 6.7 notes | CONFIRMED | [18], [25], [17], [19] excerpts |
| 28 | Alpha 8 known issue: BadImageFormatException on upgrade (UUM-156142) | CONFIRMED | [14]; fix status unknown (stated) |
| 29 | 7000.0 manual: upgrade info to be published when 7.0 exits beta | CONFIRMED | [23] |
| 30 | Issue-tracker entry on CoreCLR with Low or higher; no source ties it to the removal | CONFIRMED (entry), SPECULATIVE (link) | [22]; article says no source ties them |
| 31 | 6.7 LTS carries two years of support | CONFIRMED | [21], [9] |
| 31b | Beta page asks to back up before running a beta | CONFIRMED | [26], re-fetched Dec 18 |
| 32 | Unity 6.8 plan became Unity 7 | UNSUPPORTED | Not stated; article says the sources do not establish why |
| 33 | “The promise holds in a narrow sense: a project opens” | UNSUPPORTED | Rewritten: “consistent with a narrow reading”; opening was not tested and a crash is listed |
| 34 | “The largest technical change is the script runtime” | UNSUPPORTED | Rewritten as “a central technical change” |
| 35 | Technical pages “reflect what Unity learned later” | UNSUPPORTED | Rewritten: the sources do not show whether wording changed |
| 36 | Press release written “more loosely” for investors | SPECULATIVE | Rewritten as a labeled hypothesis |

## Devil's advocate: attacks and rewrites

1. "You never ran the beta." Kept as the first limitation and in the scope paragraph; conclusions were weakened to "consistent with a narrow reading".
2. "The release-notes lines are excerpts." Stated in Table 2's note, in Limitations and in the sources list.
3. "Six of seven had notice, so Unity kept its word." Addressed in section 3.2: notice is a fairness question, not a compatibility one.
4. "Unity 6 also removes things, so this is normal." Included as Table 3 and as Unity's strongest defense, with the point that the press release does not say it.
5. "The landing page heading changed." Stated; the article does not rest on the exact heading.
6. "Evidence for why Low was removed?" None. Two competing explanations are given and the evidence-gap sentence is used.
7. Rewrote an overreaching sentence in Case A ("does not fail to open") and the 6.8 to Unity 7 reasoning.
