# CM update report · 14 December 2026

**Travel Bird · ENT303TC Group 8 · Local audit / proposed repository overlay**  
**Reviewed inputs:** `TRAVEL_BIRD-main(2).zip`, `W3_Travel_Bird_20261213.zip`, `Travel_Bird_PM.zip`, and the revised `A2分工.docx`/coursework brief. This is not signed team approval or a live GitHub operation.

## 1. Baseline and integrity

- Repository ZIP: 977 entries, 881 non-directory files; 87 files under `Semester1_Final_Archive`. ZIP CRC check passed. Embedded Git archive comment: `2f44f2f6db95546eb3a15bffc37298a556f75544`. This is exactly the base declared in the W3 handoff. Remote current HEAD was not checked.
- W3 outer/inner ZIP CRC passed; all four hashes in the handoff SHA256SUMS match. Eight incoming files are six additions and two index changes; old index body is preserved.
- PM ZIP CRC passed; seven valid supplied documents: three byte-identical to the baseline, two modified DOCX files, two new documents. System/temp files excluded.
- The two original A1 decks remain unchanged, byte-identical, with SHA256 `dc6998daac32c24ccb71d0ce05546e1f27d82db48bc1adfb2cde09c523df33e7`. Actual LMO-downloaded bytes and Dream Chaser receipt are not verified.

## 2. Merge decision

**W3:** import the author's bundle on a review branch if possible, to preserve the original Git attribution (local handoff commit `8b708a112046f2787158a5724ec2fd9c9a0c4fce`); use the identical web files only as the alternative. No changes to game code. The CSV has 311 unique profile URLs: 92 Taicang entries/1,601 seats and 219 Suzhou entries/12,846 seats. Four selected entries total 136 seats. Offline count reproduced; web pages not re-fetched. SOM 0.408 is a conditional expected first-year first-postcard-album entry, not MAU, measured conversion or actual players. Six is a pilot target. Author reports 74 code tests; CM did not rerun them.

**PM:** update the delivery roadmap with the received version and add Action Tracker. Keep the older Charter at its established path: new DOCX/PDF are a dated review candidate, not a signed replacement. Revised Charter lacks the old explicit background/date/supervisor fields and simplifies governance. PM must approve an adopted version and obtain real sign-off. Three byte-identical docs are not recopied. All dates in AT01–AT13 are assignments or proposed targets, not completion evidence.

**CM:** update existing evidence register and completeness checklist, preserve old IDs, add W3-C01–03 and three CM-PM indexing IDs, and create the CM A2 tracker and A2 landing page. Original 30 Nov report/audit/manifest remain historical records. Current patch manifest is a change-only record.

## 3. Priority follow-up

See the [CM A2 Tracker](CM_A2_Tracker.xlsx) for specific owners, 13 issues and 13 AT actions.

- **Privacy (P0):** current repository snapshot still contains 16 raw R1 items and two W5 audio files. Confirm actual visibility and consent; restrict access if necessary, migrate originals to approved controlled storage, use anonymous evidence references. Do not publish the raw material again; if it was publicly accessible, review history/exposure with the team and school. No deletion/history rewrite is included in this overlay.
- **Outdated competitor claims (P0):** the latest team allocation requires removing shutdown/market-vacancy reasoning from current A2 claims. Historical documents retain old statements: `Week3.xlsx`, `Week2/Week2_Supporting_Pack.docx`, `Week 7 Evidence/Market_and_Competitor_Analysis.docx`, Huang's W2/W3 markdown, and the A1 decks. Preserve historical submissions. Owners verify latest competitor status and update new analysis and claim map; CM does not silently edit their research.
- **W7 score:** existing PM comparison explicitly identifies B=3.45 and 3.15 as an earlier erroneous summary. Retain the historical note; use the corrected value in new presentations if required.
- **Evidence integrity:** 20 old W2–W4 register entries now have their source paths located in the supplied snapshot; source validity and historical completion are not automatically established. A1 receipts, actual baseline/Route, signed charter, mentor response and weekly records remain open.
- **A2:** no final A2 PPT, financial model, funding proposal, new user-testing package, claim map, script or video was identified by filename/content inventory in the three supplied ZIPs. They may exist outside those inputs. Collect and check actual deliverables. The updated PM course delivery roadmap is not the investor-facing product roadmap.

## 4. Post-merge acceptance

Check remote main before any push, make a review branch, inspect staged diff, verify paths/links and permissions, obtain owner approvals, merge and record actual commit. Confirm final A2 claims against model and source records before submission. Keep signed/approved original files and actual receipts; do not label this local review as submitted or completed.

**Remote commit after merge:** pending.  
**PM approval / author approval / supervisor response:** pending.  
**AI-use note:** ChatGPT assisted in local file comparison, draft CM register/checklist updates and audit packaging. CM and relevant content owners must review the outputs and log actual verification before relying on them.
