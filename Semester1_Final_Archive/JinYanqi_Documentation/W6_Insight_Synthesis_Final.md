# W6 Insight Synthesis

**Record owner:** Yanqi Jin (Documentation & Evidence)  
**Revision:** 2026-12-17 · consolidated from the submitted DOCX and A2 evidence available through 2026-12-15.  
**Status:** Revised archival copy; team confirmation of newly added or corrected entries is not implied.

**Historical scope:** This is a retrospective consolidation. W5-P-01–P-04 are historical interview references retained from the original W6 document; precise interview dates, original recording availability and verbatim accuracy are not established here. The English descriptions below are summaries, not verified direct quotations. R1-P01–P05 are the separate five-person late W5 study dated 18–22 Nov (E01–E16); R2 comprises four original R1 players retested 14–15 Dec. The relationship between historical interview IDs and R1 participants has not been independently established, so do not combine counts. W9 T1–T3 is a technical evidence set, not additional users.

## Updated persona

| Field | Content | Evidence |
| --- | --- | --- |
| Name | Casual idle players in fragmented time | W5_Persona_Before |
| Age/Identity | Initial target hypothesis: students or office workers aged 18–35. A2 initial focus: university students. | A2_Market_Sizing Page P2 clearly states that “ages 18–35 and single 15-minute sessions are not measured as conclusive results”; R1 demographic information was not collected |
| Usage scenario | Hypothesized short breaks, before bed or commuting | W5-P-01; R1 unrecorded scenario |
| Single session duration | Target session ≤15 minutes (unverified) | R1 time column all “not recorded” |
| Core requirements | Distinctive postcards, independent bird habits and low-pressure companionship | W6 I-01/I-04; R1-P03 E04-05 like the postcard interface |
| Pain spot | Harvest difficulty, unclear planting/navigation and unclear waiting/return state; R2 still reports navigation and first-load friction. | R1-P01/P02/P03; P01 “I don’t know when the little bird will travel back”; R2-E01/04/05 |
| First-time user | Initial recruitment target: university students across XJTLU Suzhou and Taicang campuses. | A2_Market_Sizing Page P2 “First-time users” row |

## Journey map

| Stage | Player behavior | Task number | Design correspondence | Evidence | Implementation status |
| --- | --- | --- | --- | --- | --- |
| Enter | Open the browser, no login required | --- | Non-mandatory login | W6 I-03 (Historical Interview) | Implemented (R1 not tested separately) |
| Interact | Click on birds | T1 | Low-frequency standby | W6 I-01; R1-P05 report click marks through the mold/transparency/square | Partially implemented; U08 not confirmed fixed |
| Planting and Cooking | Find a vegetable plot, plant, harvest, and make food | T2/T3 | Light planting cooking | R1-P01/P03/P04 reports were blocked; R1-P05 reported success; R2-P04 and R2-P05 report success (R2-E04/05); R2-P01/P02 harvest outcomes incomplete. | B02 local CSS fix passed browser tests. Paired improvement reported by P04; P05 success in both rounds. No universal device pass or observed completion rate. |
| Dispatch | Pack-〉Travel | T4 | Travel Cycle | R1-P05 “Complete (Explanation of Travel Status)”; R2-E02 reports departure on 14 Dec; R2-E04/05 report understanding conditions/status. | Partial self-reported validation; U03 fix and full task completion unverified. |
| Await | Temporarily stop operation | --- | Offline no penalty | W6 I-03; P02 “Don’t know what to do” | Implemented (R1 not directly tested offline) |
| Return and collect | Claim rewards + collect postcards | T5 | Postcard differentiation | R1-P03 E04-E05; pickup action not recorded; R2-E04/05 report finding cards/rewards; R2-E01/04/05 like card-back stories. | Positive self-reported feedback; actual first-card save rate and natural repeat use unmeasured. |
| Set out again | The second trip | T6 | Memory Loop | R1-P05 “Understand preparation steps; set off again without verification” | Local technical T3 reached second departure; independent player completion/organic return unmeasured. |

## Historical insight synthesis

| Insight ID | Core insight | Historical interview summary (not verified verbatim) | Evidence type / confidence | Design response |
| --- | --- | --- | --- | --- |
| I-01 | The autonomous flying animation can enhance the “liveliness” of the birds, but it cannot replace the core gameplay | W5-P-01: natural small movements are welcome, but new travel rewards matter more. W5-P-03: repetitive animation may feel mechanical. | Interview finding + interpretation; limited historical evidence | Use low-frequency, varied standby actions; ensure interaction priority. R2-E01 also requested more autonomous activities. |
| I-02 | Combining the mobile animations with travel souvenirs can make the collection more meaningful (but it depends on the actual effect) | W5-P-02: animated souvenirs sound interesting, but preference depends on implementation and needs testing. | Interview finding + low-confidence hypothesis | As a potential future feature, prototype testing is required. |
| I-03 | The autonomous activities must be conducted with minimal interference, with priority given to the operation, and must not create “fear of missed opportunities”. | W5-P-01: waiting without activity may lead to closing the game. W5-P-04: intrusive movement and missed-reward warnings cause stress. | Interview finding + design inference | Maintain offline-without-penalty design; prioritize unobstructed interaction and optional sound. Actual reduction in pressure has not been measured. |
| I-04 | The differentiation of reward content is the key to maintaining the interest in collection. | W5-P-02: postcards should vary in more than background; repeated similar rewards could reduce interest. | Interview finding + design hypothesis | Develop differentiated postcard content. R2-E01/04/05 independently recorded as three self-reported positive responses to story text; no retention claim. |

## December evidence update (not backdated to W6)

- R2-P04 reported successful harvesting after November blockage; R2-P05 reported success in both rounds. R2-P01/P02 outcomes remain incomplete.
- R2-E01/04/05 report liking the postcard stories (three of four retested players; fourth did not comment). This is preference evidence, not observed retention.
- R2-E04/05 report slow first loading; R2-E01 reports difficulty distinguishing entry points, planting areas and food differences. Prioritize these before scaling.
- R2-M records researcher's confirmation of the same version and anonymous course use. Exact build, device, starting save and recording permission not recorded. R2-E02 evidence dated 14 Dec; register dated 15 Dec; R2-E04 supplied via researcher without original image. No independent observed task-completion rate.

## Direction decision

**Persevere with the low-pressure travel-story and postcard-memory direction; optimize rather than pivot.** This reflects the W6 decision record and W7 option comparison. Preserve optional, low-burden care and the autonomous journey loop. Improve navigation and load performance; validate story-driven repeat use and meal-linked postcard text before expansion. This is a retrospective interpretation of the recorded decision and December evidence, not a claim that later findings informed W6 contemporaneously.

## Source navigation

- [W12 user validation workbook](../LiWenbo_Research_QA/A2_Update_2026-12-15/A2_W12_User_Validation_Final.xlsx): `P7 Traction`, `W12登记`, `W12证据`.
- [A2 slide content handoff (15 Dec)](../LiWenbo_Research_QA/A2_Update_2026-12-15/A2_Slide_Content_Handoff_20261215.md).
- [Technical verification](../HeWei_Technical/Technical_Verification_Final.md).
- [Shared assumptions](../LiWenbo_Research_QA/A2_Update_2026-12-15/A2_Shared_Assumptions_Register.xlsx).
