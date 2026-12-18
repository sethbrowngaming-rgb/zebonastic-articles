# Claim ledger: Does Unity 7 Break Anything? The First Beta Against Unity's Own Promise

Article file: `unity-7-promise-vs-beta-notes.html`
Research date: December 18, 2026 (beta 7000.0.0b1 opened December 14; b2 also published by this date)
Central question: How does Unity's July 2026 promise that Unity 7 needs no rebuilding and breaks nothing compare with what the first public beta's own release notes list as removed or changed?

Source numbers match the article's source list.

How the evidence was read: the Unity release-notes pages (unity.com/releases/editor/...) draw their notes with JavaScript, so a plain page fetch returned an empty shell. The notes were read as excerpts shown by a search engine. Each entry marked "excerpt" below is therefore a verified line, but the surrounding notes were not read in full. Documentation pages were read the same way where noted.

Tiers: 1 = developer or official documentation; 2 = industry journalism; 3 = community research; 4 = forums and social.

---

### C1. Unity's July 2026 press release says Unity 7 will not need a traditional upgrade: no rebuilding, no new language, nothing broken in the transition; its "no breaking changes" pillar says the upgrade path requires zero rebuilding.
- Classification: OBSERVATION
- Evidence: Press release text, Seoul dateline July 21, 2026. Game Developer reports the same "zero rebuilding" wording.
- Source: [1] Tier 1; [4] Tier 2
- Confidence: Confirmed
- Alternative explanation: none needed; this is the text.

### C2. On December 18 the Unity 7 landing page heading read "No Major Breaking Changes", its FAQ asks what that means, and no answer text could be retrieved. The page also describes the upgrade as designed to feel like the 6.x upgrades developers have already done.
- Classification: OBSERVATION
- Evidence: A page fetch on December 18 returned the heading and the FAQ question without answer text. A search-engine excerpt of the same address showed the heading without the word "Major", so the page text may have changed; the "6.x upgrades" sentence was read in an excerpt of the /vn/ copy, which carries the same English text.
- Source: [2] Tier 1
- Confidence: Confirmed (wording); the exact heading may vary by day
- Alternative explanation: the answer text is loaded by script and was not captured.

### C3. Unity's senior vice president of product said foundational pieces such as CoreCLR and Surface Cache GI are "shipped and production-verified" inside Unity 6 before reaching Unity 7.
- Classification: OBSERVATION
- Evidence: Game Developer reports an email exchange with Adam Smith. The article does not define "breaking" or list exceptions.
- Source: [4] Tier 2
- Confidence: Confirmed (as reported)
- Alternative explanation: the statement is about the process for new features, not a guarantee about every existing behavior.

### C4. In Unity 6.7 the CoreCLR players were a public experimental release that Unity said was not supported, limited to the .NET Standard 2.1 API and C# 9.
- Classification: OBSERVATION
- Evidence: June 2026 staff update: "experimental releases are not supported"; constrained to .NET Standard 2.1 and C# 9. The same post calls 6.7 LTS the final release built on Mono.
- Source: [7] Tier 1
- Confidence: Confirmed
- Alternative explanation: none.

### C5. The Unity 7 notes list the removal of support for Mono desktop players (listed in alpha 7), removal of the Mono-based Editor, and removal of macOS x64 (Intel) Editor and Player support (listed under b2).
- Classification: OBSERVATION
- Evidence: a7 notes: "Editor: Remove support for mono desktop players" (read verbatim in two excerpts). The Mono Editor and macOS x64 lines are from the a23/b2 changes listing, read as excerpts.
- Source: [10], [11] Tier 1
- Confidence: Confirmed (excerpt)
- Alternative explanation: none.

### C6. In the beta notes, the Managed Stripping level "Low" is removed from the Player setting; projects using it are upgraded to Minimal when opened, which might increase build size.
- Classification: OBSERVATION
- Evidence: b1 Changes entry, read as an excerpt.
- Source: [11] Tier 1
- Confidence: Confirmed (excerpt)
- Alternative explanation: none about the text. Reason for the change: see C20.

### C7. The Progressive CPU Lightmapper is removed; the lightmapper in use follows the Default Light Baker setting; LightingSettings.lightmapper is deprecated.
- Classification: OBSERVATION
- Evidence: The a7 line on LightingSettings.lightmapper was read verbatim. The removal line was read as a truncated excerpt: whether existing baked data is rebaked automatically was not readable.
- Source: [10], [11] Tier 1
- Confidence: Confirmed (excerpt); effect on existing scenes not established
- Alternative explanation: none.

### C8. The Entities Journaling window and EntitiesJournaling API are removed; the notes say they were deprecated in Unity 6.5.
- Classification: OBSERVATION
- Evidence: a7 notes, read verbatim.
- Source: [10] Tier 1
- Confidence: Confirmed
- Alternative explanation: none.

### C9. Several of these items were announced earlier: Intel Mac support deprecated in 6.6 and 6.7 and unavailable from 6.8 (6.7 LTS keeps it for two years after release); 6.7 LTS named the final Mono release; the 6.0 manual marks Managed Stripping Low "for future deprecation"; the 6.7 beta manual says the Progressive CPU Lightmapper is deprecated and will be removed in a future release.
- Classification: OBSERVATION
- Evidence: Staff post (Intel); staff update (Mono); manual page text; manual note.
- Source: [9], [7], [12], [13] Tier 1
- Confidence: Confirmed. Caveat: documentation pages can be edited after the fact, so the first date of the stripping and lightmapper notes was not established.
- Alternative explanation: none.

### C10. In March 2026 a staff update placed a CoreCLR Editor without Mono, a non-experimental desktop player and IL2CPP with .NET and C# 14 in a "Unity 6.8 Alpha" slot; by July Unity described CoreCLR as arriving in Unity 7.
- Classification: OBSERVATION
- Evidence: March staff update; keynote recap excerpt.
- Source: [8], [3] Tier 1
- Confidence: Confirmed for both documents. That Unity 7 took the 6.8 slot is a weak inference; the sources do not state it or give a reason.
- Alternative explanation: the roadmap changed for unrelated reasons; the 6.8 milestone was dropped.

### C11. Unity's 6.7 LTS announcement (Dec 9) says Project Auditor now has a view that identifies parts of a project relying on Mono-specific behavior and flags what to resolve before moving to Unity 7's CoreCLR foundation.
- Classification: OBSERVATION
- Evidence: Unity blog text; 80.lv and GamesBeat report the same.
- Source: [5] Tier 1; [21] Tier 2
- Confidence: Confirmed
- Alternative explanation: none.

### C12. Unity's 6.6 announcement tells developers planning to migrate to Unity 7 that making "minor code changes" so scripts work without domain reloads is the best preparation.
- Classification: OBSERVATION
- Evidence: Announcement text, read in an excerpt.
- Source: [6] Tier 1
- Confidence: Confirmed
- Alternative explanation: none.

### C13. Unity's 6.7 manual page on the CoreCLR scripting back end points to the upgrade guide for "a comprehensive summary of breaking changes" that might affect code running under CoreCLR.
- Classification: OBSERVATION
- Evidence: Manual excerpt (English text, read through the ja-jp copy).
- Source: [15] Tier 1
- Confidence: Confirmed
- Alternative explanation: "breaking changes" here refers to the Mono-to-CoreCLR runtime change, which the press release may not mean by the same phrase.

### C14. Static state is handled differently under code reload than under the Mono domain reload, and the upgrade guide discusses an [AutoStaticsCleanup] attribute; the upgrade guide also lists floating-point differences between Mono and CoreCLR.
- Classification: INTERPRETATION
- Evidence: Excerpts from the upgrade-guide thread and staff replies mentioning AutoStaticsCleanup; the guide's main post was read through a summarizing tool, not verbatim.
- Source: [16] Tier 1 (read in part)
- Confidence: Strong inference
- Alternative explanation: the guide's items may apply mainly to the Player runtime, not equally to every project.

### C15. The alpha 7 notes list that IL2CPP Math.Pow and MathF.Pow were updated to match .NET behavior.
- Classification: OBSERVATION
- Evidence: Line read in an excerpt of the a7 notes. The notes do not say which inputs give different results.
- Source: [10] Tier 1
- Confidence: Confirmed (line); effect not established
- Alternative explanation: the change may affect only rare edge cases.

### C16. Removals and default changes also occur inside Unity 6: PVRTC compressor removed in 6.3 beta (projects use ETC2); obsolete audio APIs removed in 6.6 alpha; UnityWebRequest.enableProfilerBodyCapture removed and uGUI canvas scaler default resolution changed from 800x600 to 1920x1080 and PhysicsDistanceDefinitionJoint.autoDistance enabled by default in 6.7 notes.
- Classification: OBSERVATION
- Evidence: Release-note excerpts.
- Source: [18], [25], [17], [19] Tier 1
- Confidence: Confirmed (excerpts)
- Alternative explanation: none.

### C17. Alpha 8's known issues list a crash with "BadImageFormatException: Bad IL format" when upgrading a project from Unity 6 to 7000.0.0a5 or later (UUM-156142). Whether it is fixed in the beta was not established.
- Classification: OBSERVATION
- Evidence: Known-issues excerpt.
- Source: [14] Tier 1
- Confidence: Confirmed (listing); status in beta unknown
- Alternative explanation: none.

### C18. The 7000.0 manual says information on how to upgrade existing projects will be published when Unity 7.0 exits beta.
- Classification: OBSERVATION
- Evidence: Manual front page excerpt (the version read was still titled an alpha manual).
- Source: [23] Tier 1
- Confidence: Confirmed
- Alternative explanation: the page text may be stale relative to the beta.

### C19. Dates: Unity 6.7 LTS was announced December 9; the Unity 7 public beta opened December 14; the full release is planned for Q1 2027; 6.7 LTS carries two years of support.
- Classification: OBSERVATION
- Evidence: Unity blog; 80.lv; GamesBeat; press release.
- Source: [5], [20], [21], [1] Tier 1 and 2
- Confidence: Confirmed
- Alternative explanation: none.

### C20. An issue-tracker entry reports errors (MissingMethodException, InvalidOperationException) when building with CoreCLR at Managed Stripping Low or higher, reproducible with 6000.7.0a2, but not at Disabled or Minimal. No source says this is why Low was removed.
- Classification: OBSERVATION (entry); the link to the removal is SPECULATION
- Evidence: Issue-tracker excerpt.
- Source: [22] Tier 1
- Confidence: Confirmed (entry); Speculation (causal link)
- Alternative explanation: Low was already marked for future deprecation in the 6.0 manual, so the removal may be unrelated to this bug.

### C21. The narrow reading of the promise (projects carry forward, C# stays the language, nothing has to be rebuilt from scratch) is consistent with every entry above; a broad reading (nothing to change anywhere) is not. Whether a project opens cleanly in the beta was not tested, and an alpha's known issues list a crash on upgrade (C17).
- Classification: INTERPRETATION
- Evidence: C1 to C20.
- Source: article synthesis
- Confidence: Strong inference
- Alternative explanation: Unity may define "breaking" so that platform removals and pre-announced deprecations do not count; the FAQ that would say so was not retrievable (C2).

### C22. The July press release is more absolute than Unity's later technical pages (landing page, 6.6 and 6.7 posts, manual).
- Classification: INTERPRETATION
- Evidence: C1, C2, C11, C12, C13.
- Source: article synthesis
- Confidence: Strong inference
- Alternative explanation: different audiences (investors and press versus developers); different purposes.

### C23. The July keynote recap says Unity had already published an upgrade guide, integrated Project Auditor into Unity 6 to let developers find compatibility issues, and tested compatibility with 68 of the most popular Asset Store packages.
- Classification: OBSERVATION
- Evidence: Recap text as shown in machine-translated copies (Chinese and Russian pages); the English sentence was not retrieved verbatim.
- Source: [3] Tier 1
- Confidence: Strong inference (translation)
- Alternative explanation: the translated copies may differ in detail from the English original.

### C24. Unity's beta page asks developers to back up a project before running it in a Unity Beta.
- Classification: OBSERVATION
- Evidence: Page note read on December 18 ("Unity Beta Program" heading); the sentence is a note on the page.
- Source: [26] Tier 1 (https://unity.com/releases/editor/beta)
- Confidence: Confirmed
- Alternative explanation: none needed; the page is generic to all betas, not specific to Unity 7.

---

## Removed from the article (not enough evidence)

- "Mono-based Android players are removed": single secondary source, no primary line read.
- "Unity 7 is not an LTS release; the next LTS comes toward the end of 2027": single secondary source; not found in Unity's own posts.
- Cloud Diagnostics package removed on upgrade: reported by secondary outlets; the primary release-note line was not read. (The package's deprecation was announced by Unity in 2025; the removal in the beta is left out.)
- URP Lit lighting normalization and "Off-by-Pi" converters: two sources describe the visual effect differently; the primary line was not read.
- Default-on diagnostics for cloud-linked projects: Unity documents this as starting in 6.7, so it is not specific to Unity 7.
- Forum reports of Visual Scripting compile errors, SDK mismatches and IDE nullable issues: Tier 4, unverified.
- "Weekly builds are promised": the Unity post said it is aiming for weekly builds and does not guarantee them.
- "Unity 6.8 became Unity 7": not stated by any source read.
