# Thesis Consultation Notes and Action Plan (December 17, 2026)

**Canonical Thesis Title:** *'Receipt or Deceit?': A Cross-Architecture Analysis of Convolutional Neural Network Models in Detecting Forged Digital Transaction Receipts* (ForgeGuard System)  
**Researchers:** Daniela S. Ungab and Rogie P. Bacanto (BSCS, Notre Dame of Midsayap College)  
**Thesis Adviser:** Ms. Doris Ann Mariano  
**Consultation Date:** December 17, 2026 (1:10 PM -- 1:36 PM)

---

## 1. Sources Cross-Referenced

This document consolidates and verifies all consultation notes against the actual source files, manuscript, codebase, Google Drive dataset repository, and public Facebook recruitment post:

1. **Phone Notes Screenshot:** `1000405017.png` ("THESIS SYSTEM NOTES", 13 raw bullet items)
2. **Consultation Audio Recording (Part 1):** `20261217_131051.aac` (Dec 17, 2026, 1:10:51 PM; duration 11:52)
3. **Consultation Audio Recording (Part 2):** `20261217_132307.aac` (Dec 17, 2026, 1:23:07 PM; duration 13:21)
4. **Canonical Manuscript (Ground Truth):** `thesis-docs/THESIS1UNGAB_BACANTO.md` (Chapters 1 and 2)
5. **Current ForgeGuard Prototype:** `thesis-system/webapp/app.py`
6. **Google Drive Shared Folder (`THESIS`):** `https://drive.google.com/drive/folders/1bzRsI6Ywo2yRni5Ij7InCLh0CL0OO90_`
7. **Facebook Recruitment Post (`Philippine Research Survey Group`):** `https://www.facebook.com/groups/phresearchgroup/permalink/2463042690893666/`

> **Verification Note on Linked Google Form:** Direct automated inspection of `https://forms.gle/uecUAaAV8H89xSfM9` redirected to Google's account sign-in gate because Google Forms with file-upload fields require authentication. All dataset counts, timestamps, consent records, and field columns below were verified directly from the authorized Google Drive folder (`DATASET/` and `GCash Receipt Dataset Collection for Research (Responses)`).

---

## 2. Category A -- ForgeGuard Web System Improvements (`thesis-system/webapp/app.py`)

### A1. Add Welcome / Research Introduction, Usage Guide, and FAQ
- **Original Note:** *"Add introduction like a welcome to the research or user for improved User Experience"*
- **Audio Evidence:** Part 1 (`00:07--00:24`): Reviewer asked where the *"How to use the system"*, tutorial, or FAQ section is located. Part 1 (`10:24--10:40`): Reviewer noted the dark cybersecurity UI looks strong, but onboarding context is missing.
- **Current Baseline:** `app.py` opens directly to the `Classify a Receipt` upload form and a short readiness card, with no welcome overview, usage guide, or FAQ.
- **Required Action:**
  - Add a clean Welcome / Research Overview section introducing the study objective, the three CNN architectures (Basic CNN, MobileNetV2, ResNet50), and the ELA preprocessing pipeline.
  - Add a concise **How to Use / FAQ** section explaining supported files (downloadable GCash receipts only; screenshots and other e-wallets excluded), how to interpret confidence scores, ELA matrices, and heatmaps, and clarifying that ForgeGuard screens image artifacts rather than querying GCash servers.

### A2. Add User Agreement, Terms and Conditions, and Data Privacy Links
- **Original Note:** *"links like for agreements and things like term of conditions"*
- **Current Baseline:** `app.py` only displays a single-sentence footer disclaimer (`Forensic Delimitation`). There are no accessible links or views for Terms and Conditions, User Agreement, or Data Privacy compliance.
- **Required Action:**
  - Add clear footer/navigation links (or expandable dialogs) for:
    1. **Terms and Conditions / User Agreement** (academic research demonstration scope; not an official GCash or financial verification service).
    2. **Data Privacy Notice (RA 10173 -- Data Privacy Act of 2012)** explaining the research purpose, **1-year post-acceptance storage duration and deletion policy**, **right to withdraw**, how uploaded images are handled during session inference, and confirming that no counterparty financial records are extracted, indexed, or shared. Align the same privacy disclosures on linked recruitment and Google Form materials.

### A3. Block / Suppress Results for Non-GCash Receipt Uploads (Hard Input Rejection Gate)
- **Original Note:** *"Remove the results when user upload not gcash receipts"*
- **Audio Evidence:**
  - Part 1 (`05:08--05:59`): Reviewer tested/asked what happens when a non-receipt image is uploaded. When told the system still outputs "Forged", the reviewer firmly instructed: *"Dapat dili siya mag-produce og ingon ani... 'No results' / dili dapat siya ma-produce! Dapat muingon gyud siya nga invalid / dili siya GCash receipt!"*
  - Part 2 (`03:29--03:37`): Highlighted as a functional evaluation check (*"can determine if the receipt is not GCash"*).
  - Part 2 (`13:10--13:21`): Confirmed that screenshots are also excluded; only downloadable GCash receipts are accepted.
- **Current Baseline:** `check_out_of_domain(image)` in `app.py` (`lines 470--482`, `732--742`) only displays a soft yellow `ADVISORY` banner and **still executes all three CNNs, displays Authentic/Forged verdicts, and writes benchmark log entries**.
- **Required Action:**
  - Strengthen GCash receipt domain validation (aspect ratio, layout/color/structural cues, and screenshot/non-receipt checks).
  - When an uploaded file fails validation, **do not run or display CNN classification results, confidence scores, ELA/heatmap verdict cards, or benchmark log records**. Instead, show a clear **Invalid Input: Not a Downloadable GCash Receipt** message explaining why the file was rejected.

### A4. Add Multiple / Bulk Receipt Upload (Maximum of 10 Receipts)
- **Original Note:** *"add multiple uploads in the system in the maximum of 10 to app and for guard"*
- **Audio Evidence:** Part 1 (`09:02--10:22`): Reviewer asked for a bulk-analysis feature (e.g., uploading 10 GCash receipts at once) in **both** the ForgeGuard web system and the standalone app, with a strict upper cap of **maximum 10 files per batch** (not unlimited).
- **Current Baseline:** `st.file_uploader` in `app.py` (`line 633`) only accepts a single image at a time.
- **Required Action:**
  - Enable multi-file upload (`accept_multiple_files=True`) capped at **10 receipts maximum** per analysis batch in both ForgeGuard and the standalone app.
  - Validate each file individually (skipping/flagging any non-GCash image as Invalid rather than classifying it) and display both a batch summary table and per-receipt expandable inspection views.

### A5. Rearrange the `Model Comparison` Page Sequentially by Statement of the Problem (SOP 1 to SOP 5)
- **Original Note:** *"arrange the model comparison arrange the results based on the SOP in the document I sent"*
- **Audio Evidence:** Part 2 (`00:00--02:44`): Reviewer checked `THESIS1UNGAB_BACANTO` SOP items one by one against ForgeGuard's `Model Comparison` page and noticed reviewers had to jump up and down the page to locate answers -- and noticed **SOP 2** (Digitally Edited vs. Programmatically Generated accuracy) was missing altogether. Reviewer explicitly directed: arrange the `Model Comparison` sections strictly in the order of **SOP 1 -> SOP 2 -> SOP 3 -> SOP 4 -> SOP 5**.
- **Current Baseline (`app.py` lines 1044--1535):** Currently displays (1) Accuracy vs. Speed chart (Standard only), (2) Overall Benchmark Table, (3) Metric Interpretation Guide, (4) Confusion Matrix Selector, and (5) Dataset Composition -- **not** in SOP order, and **missing SOP 2 subtype accuracy breakdown**.
- **Required SOP-Ordered Layout for `Model Comparison`:**

| Display Order | Canonical SOP Reference (`THESIS1UNGAB_BACANTO` Sec. 1.2) | Content to Display on `Model Comparison` Page | Current UI Status |
| :--- | :--- | :--- | :--- |
| **Section 1** | **SOP 1:** Precision, Recall, and F1-Score (`1.1`, `1.2`, `1.3`) | Per-model Precision, Recall, F1-Score (mean +/- SD across 5 seeds) + Confusion Matrix Breakdown (TN, FP, FN, TP) | Present, but out of order |
| **Section 2** | **SOP 2:** Forgery Subtype Accuracy (`2.1 Digitally Edited`, `2.2 Programmatically Generated`) | Subtype-specific classification accuracy and forged-class recall for Digitally Edited vs. Programmatically Generated receipts (against the common authentic test subset per Section 2.8) | **Missing -- must be computed and added** |
| **Section 3** | **SOP 3:** Processing Efficiency (`3.1 End-to-End Processing Time`, `3.2 Memory Load`) | Mean +/- SD end-to-end latency (ms) and peak RSS memory load (MB) on fixed merchant-grade hardware + statistical comparison summary (`H03`) | Partially present (speed chart only; memory and stat summary need dedicated block) |
| **Section 4** | **SOP 4:** Image Condition Accuracy (`4.1 Original High-Resolution`, `4.2 Compressed`) | Side-by-side Original vs. Messenger-Compressed accuracy, Compression Delta, and 3x2 factorial analysis summary (`H01`, `H02`, `H04`) | Merged inside general table; needs dedicated SOP 4 comparison section |
| **Section 5** | **SOP 5:** Most Practical Balance (Accuracy-Efficiency Trade-Off) | Prespecified weighted min-max composite ranking (`0.50 Accuracy + 0.25 Latency + 0.25 Memory`), recommended architecture verdict, unseen-tool holdout performance, and dataset composition summary | Composite column exists, but lacks dedicated final SOP 5 decision panel |

### A6. Add Downloadable / Printable Reports on `Model Comparison`
- **Original Note:** *"Add downloadable report on the model comparison"*
- **Audio Evidence:** Part 1 (`10:41--11:46`): Reviewer asked where downloadable reports / PDF exports are in the system. When told results could be exported from Google Colab, reviewer emphasized: *"Dili man gud pwede Google Colab inyong ipakita sa amo kay nagbuhat man mo og system! ... Kanang ana: 'Print Report' / exportable PDF!"*
- **Current Baseline:** No PDF, Print Report, or CSV download controls exist on `Model Comparison` (or on `Classify a Receipt`).
- **Required Action:**
  - Add a **Download Report (PDF)** and/or **Print Report** export button on the `Model Comparison` page generating a clean, SOP-ordered summary report (tables, metrics, confusion matrices, and composite ranking) directly from ForgeGuard.
  - Optionally include CSV export for raw benchmark records and batch classification logs.

---

## 3. Category B -- Standalone End-User Application & System Evaluation

### B1. Build a Lightweight Standalone Mobile App (APK) Using Only the Best-Ranked Model (No Database)
- **Original Note:** *"Create an app for the best result who gave the best algorithm results bese on forgeguard no database only the algorithm"*
- **Audio Evidence:**
  - Part 1 (`00:25--02:11`, `06:05--09:02`): Reviewer suggested creating a simple standalone mobile application (APK) containing **only the single winning CNN model** determined by SOP 5 in ForgeGuard (removing the other two architectures).
  - Architecture constraints explicitly confirmed (`08:30--09:02`): **No database required** -- strictly direct inference (`Upload Receipt [single or up to 10 max] -> Validate GCash Receipt -> Analyze -> Display Authentic/Forged Result`).
- **Scope Alignment Warning (Confirm with Adviser Ms. Doris Ann Mariano):**
  - In Part 1 (`01:30--01:55`), Rogie recalled that Adviser Ms. Doris previously advised a second standalone app was unnecessary because the thesis is comparative.
  - `THESIS1UNGAB_BACANTO.md` Section 1.4 currently states: *"the development of a production verification system for merchant use is not undertaken."*
  - **Action Before Coding/Editing Manuscript:** Confirm with Ms. Doris Ann Mariano whether to adopt the lightweight standalone APK as a **research proof-of-concept deliverable** for the winning model and update Section 1.4 / Chapter 2 accordingly.

### B2. Prepare a Concise System Evaluation Instrument (~10 Questions, ISO/IEC 25010-Based)
- **Original Note:** *"System Evaluation about 10 like what's the difference between fake and forge and also like can the system determine the gcash is forge or authentic"*
- **Audio Evidence:** Part 2 (`02:46--04:01`):
  - When Daniela asked if building the standalone app adds an extra SOP item, reviewer recommended adding a short **System Evaluation** (potential **SOP 6** if the app is included) -- simpler than a full IT capstone survey, using approximately **10 targeted statements** grounded in **ISO/IEC 25010** (Functional Suitability, Usability, Reliability, Performance Efficiency).
  - Sample functional criteria dictated during the consultation (`03:08--03:38`):
    1. The application works properly without errors.
    2. The application allows users to upload GCash transaction receipts (single and batch up to 10).
    3. The application accurately determines whether an uploaded GCash receipt is authentic or forged.
    4. The application detects and rejects invalid / non-GCash receipt images instead of producing misleading results.
    5. *(Plus ~6 concise ISO/IEC 25010 items covering response speed, clarity of results, ease of navigation, consistency across repeated tests, and overall usability.)*
  - *(Note: The phrase "what's the difference between fake and forge" in the raw note came from the reviewer pausing mid-sentence at `03:21` while drafting question #3, leading to the terminology review in Section C1 below.)*

---

## 4. Category C -- Manuscript Revisions (`THESIS1UNGAB_BACANTO.md` / `.docx`)

### C1. Add an Operational Definition of "Forged" (and Standardize "Forged" vs. "Fake" / "Counterfeit")
- **Original Note:** *"add term for Forge in docu"*
- **Audio Evidence:** Part 2 (`00:40`, `03:21`, `07:08--12:58`):
  - Reviewer questioned whether *"forged"* accurately covers all non-authentic types in the study -- manually edited receipts, programmatically/template-generated receipts, and AI-generated receipts -- compared with *"fake"* or *"counterfeit"* (discussed at `10:59--11:19` as mass-produced imitation).
  - Reviewer instructed (`12:34--12:45`): Add a clear operational definition of **"Forged"** in **Definition of Terms** so that the term unambiguously covers all fabricated/altered receipt categories evaluated in the study.
- **Verified Gap in `THESIS1UNGAB_BACANTO.md` (Section 1.5, lines 123--173):**
  - Currently defines `Digitally Edited Transaction Receipt`, `Forgery Detection`, and `Programmatically Generated Fake Receipt`, **but has no standalone entry defining `Forged` / `Forged Receipt`**.
  - Additionally, both `THESIS1UNGAB_BACANTO.md` (line 77, 166) and `app.py` (confusion matrix captions) mix `"Fake"` and `"Forged"`.
- **Required Action:**
  - Add **`Forged Receipt` (or `Forged`)** to Section 1.5 (Definition of Terms) operationally defined as any non-authentic GCash downloadable transaction receipt image -- whether altered from a genuine receipt through digital image editing (splicing, copy-move, or text/amount modification) or fabricated from scratch through programmatic templates or synthetic generation -- designed to imitate legitimate proof of payment.
  - Standardize terminology across the manuscript, evaluation labels, and ForgeGuard UI to use **Authentic** vs. **Forged** consistently (noting the subtypes as *digitally edited* and *programmatically generated*).

### C2. Explicitly State Binary Classification in Scope and Delimitations
- **Original Note:** *"Add scope of delimitation whether binary"*
- **Audio Evidence:** Part 2 (`07:25--08:36`, `12:42--12:59`):
  - Rogie confirmed the models output only binary predictions (`Authentic` vs. `Forged`) without identifying whether a forged receipt was edited vs. generated.
  - Reviewer approved binary classification to avoid unnecessary complexity, and instructed (`12:42--12:59`): *"Butangi sa inyong Scope and Delimitations nga dili niya i-classify into kung AI-generated or edited -- i-consider niya as binary lang."*
- **Verified Gap in `THESIS1UNGAB_BACANTO.md` (Section 1.4, lines 114--122):**
  - Currently describes the two forgery subtypes in the dataset and states that models classify images as authentic or forged, **but does not explicitly state as a delimitation that the trained models perform strictly binary classification and do not perform multi-class forgery-method attribution**.
- **Required Action:**
  - Add an explicit delimitation sentence in **Section 1.4 (Scope and Delimitations)** clarifying that all three CNN models operate strictly as **binary classifiers (`Authentic` vs. `Forged`)** and do not categorize or distinguish the underlying fabrication method (digitally edited, programmatically generated, or AI-generated) in their output predictions. (Clarify that RQ 2 subtype accuracy is evaluated offline by testing the binary models on labeled subtype subsets.)

### C3. Document the Facebook Data-Gathering Campaign in Methodology (and Reconcile Scope & Ethics)
- **Original Note:** *"add the posting in Facebook in method"* and *"Only actually needed way do need of gathering data"*
- **Audio Evidence:** Part 2 (`04:35--04:49`): Reviewer emphasized reviewing and accurately documenting *"the way of gathering the data"* in Methodology.
- **Verified Facts from Facebook Post & Google Drive Repository:**
  - **Facebook Group:** *Philippine Research Survey Group* (`https://www.facebook.com/groups/phresearchgroup/`), public group with **57.6K members**.
  - **Post Permalink:** `https://www.facebook.com/groups/phresearchgroup/permalink/2463042690893666/`
  - **Posted By / Timestamp:** Rogie Bacanto on **Thursday, December 17, 2026 at 7:50 AM** (4 reactions, 14 comments, 1 share as of Dec 20, 2026).
  - **Campaign Format:** Public call titled *"SEND GCASH RECEIPTS, WIN GCASH! (Thesis Research)"* inviting voluntary submissions via Google Form (`https://forms.gle/uecUAaAV8H89xSfM9`, with QR code poster) until **December 31, 2026**.
  - **Incentive Structure:** Top 3 senders with the highest number of valid downloadable receipts win GCash prizes (**1st Place: PHP 300**, **2nd Place: PHP 200**, **3rd Place: PHP 100**).
  - **Posted Eligibility Rules:**
    - **Counted:** Authentic receipts from the contributor's own transactions saved via the official GCash download button.
    - **Not Counted:** Screenshots, screen recordings, duplicates, and receipts from other banks or e-wallets.
    - **Edited Receipts:** Accepted optionally for research if labeled as edited, but excluded from prize tallies.
  - **Current Google Drive Collection Progress (Verified as of Dec 18, 2026, 00:26 AM):**
    - **Google Sheet (`GCash Receipt Dataset Collection for Research (Responses)`):** **36 total form submissions** (`26` from Aug 29 -- Dec 11, 2026; `10` on Dec 17 -- 18, 2026 following the Facebook post).
    - **Informed Consent Rate:** **36 / 36 (100%)** electronically affirmed.
    - **Contributor Occupations:** Student (`28`), Small Business Owner (`5`), Student Entrepreneur (`3`).
    - **Stored Files in Drive `DATASET/`:**
      - Authentic folder (`Please upload the Downloadable GCash ...`): **226 files** (`239` links logged in sheet; **45.2%** of the 500 authentic target -- **274 valid unique receipts still needed**).
      - Forged/Fake folder (`FORGED/FAKE GCASH RECEIPT`): **1 file** (researcher-generated edited and programmatic forgeries fill the 500 forged quota per Phase 3 and Phase 6).
- **Critical Manuscript Discrepancies to Reconcile When Adding Facebook Recruitment (Consult Adviser):**
  1. **Incentive Clause (`Section 2.11 Ethical Consideration`, line 508):** Currently states *"No inducement will be offered."* This directly conflicts with the PHP 300 / PHP 200 / PHP 100 contest prizes on Facebook. Update Section 2.11 to transparently document the small contest incentive, confirm participation remains voluntary, and explain that GCash numbers collected for prize distribution are stored separately from image files and deleted after winners are awarded (RA 10173 compliance).
  2. **Geographic Locale & Exclusion Criteria (`Section 1.4`, `Section 2.2`, `Section 2.3`):** Currently restricts receipt contributors to Midsayap, Cotabato and excludes individuals outside Midsayap. Because *Philippine Research Survey Group* is a nationwide public group (and the form collects `Occupation` rather than municipality), revise `Sections 2.2--2.4` to reflect **hybrid purposive and online crowdsourced recruitment** (local Midsayap contributors supplemented by nationwide Philippine GCash users via Facebook), noting that GCash's official downloadable receipt template is standardized nationwide.

---

## 5. Category D -- Statistical Validation & Live System Testing Protocol

### D1. Consult the Statistician Early on Exact Data & Test Requirements
- **Original Note:** *"Ask statician on what we need"*
- **Audio Evidence:** Part 2 (`02:35--02:44`, `04:20--04:33`): Reviewer advised consulting the thesis statistician immediately to confirm what exact data tables, sample sizes, and outputs are required before finalizing experiments.
- **Concrete Checklist to Bring to the Statistician:**
  1. **Dataset Sample Size Justification:** Confirm adequacy of the **1,000 base images** (900 experimental: 540 train / 135 val / 225 test + 100 unseen-tool holdout, doubled to 2,000 via Messenger compression) and the 5 matched random seeds (30 total runs).
  2. **SOP 3 & SOP 4 Inferential Tests (`Section 2.10`):** Confirm whether SPSS repeated-measures 3x2 factorial ANOVA (with Mauchly's sphericity / Greenhouse-Geisser) or paired non-parametric alternatives (Friedman / Wilcoxon signed-rank with Holm-Bonferroni) should be primary given `n = 5` matched seeds, and confirm the exact spreadsheet format the statistician expects from the 30 runs and per-receipt latency/memory logs.
  3. **Validator Concordance (`Section 2.9`):** Confirm sample size of forged receipts to present to the 3 CCJE expert validators and the exact input format for **Kendall's coefficient of concordance (W)**.
  4. **System Evaluation Sample Size (if SOP 6 / Standalone App is added):** Confirm how many respondents are required for the ~10-item ISO/IEC 25010 evaluation (e.g., 30--40 users discussed briefly in Part 1 `07:20--07:44`) and confirm weighted mean / Likert-scale interpretation rules.

### D2. Define and Document a Live System Testing & Verification Protocol (Black-Box Test Matrix)
- **Original Note:** *"how many testing. We upload original receipt and we need to check it. Like when we upload in ForgeGuard we upload the receipt whether if it's correct we check it if not"*
- **Audio Evidence:**
  - Part 1 (`04:26--05:00`): During the live demo, an authentic GCash receipt was misclassified as Forged because the current prototype models were trained on incomplete data.
  - Part 2 (`04:04--04:19`, `05:04--07:07`): Reviewer asked how many test cases are run directly through the system (e.g., 50 or 100 receipts) and required an explicit **manual verification / test-error log** showing real uploads into ForgeGuard, checking whether each predicted verdict matches ground truth (Pass/Fail), and confirming **repeatability/consistency** across multiple runs of the same receipt.
- **Required Action:**
  - Retrain all three models once the full balanced dataset (`500` authentic + `500` forged + Messenger-compressed pairs) is completed so live authentic receipts classify accurately.
  - Prepare a documented **System Functional & Accuracy Verification Matrix** executed directly on ForgeGuard (and the standalone app if approved):
    - **Fixed Test Count:** Clearly state the exact number of live system test cases (e.g., **100 unseen holdout receipts** [50 authentic + 50 second-toolchain forged], plus **20 Messenger-compressed samples**, plus **20 negative/invalid inputs** [random photos, other bank receipts, GCash screenshots]).
    - **Per-Case Verification Columns:** `Test ID` | `Input Category` | `Expected Result` | `Basic CNN Output` | `MobileNetV2 Output` | `ResNet50 Output` | `Status (Correct / Error)` | `Latency (ms)` | `Memory (MB)`.
    - **Consistency / Repeatability Check:** Upload a subset of receipts multiple times (e.g., 3 trials each) and verify identical verdicts and stable confidence scores across repeated runs.

---

## 6. Prioritized Execution Roadmap

| Priority | Item | Category | Owner / Dependency | Status |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | Finish collecting remaining **~274 valid authentic downloadable GCash receipts** (screen out screenshots/duplicates from Drive + Dec 31 FB contest entries) and construct the 500 forged + compressed counterparts | Data Collection | Researchers (Rogie & Daniela) | In progress (226 / 500 authentic in Drive as of Dec 18, 2026) |
| **P0** | Meet with **Adviser (Ms. Doris Ann Mariano)** to approve: (1) standalone best-model APK + SOP 6 system evaluation, (2) Facebook contest incentive disclosure in Section 2.11, and (3) updated contributor locale scope in Sections 1.4 & 2.2 | Governance / Scope | Adviser Approval | Pending |
| **P0** | Consult the **Statistician** with Section 2.10 plan, dataset split counts, Kendall's W rubric plan, and optional ISO/IEC 25010 respondent count | Statistics | Statistician | Pending |
| **P1** | Update `THESIS1UNGAB_BACANTO.md` / `.docx`: add `Forged Receipt` to Section 1.5, add binary-only delimitation to Section 1.4, add Facebook recruitment to Section 2.4, and reconcile Sections 2.2 & 2.11 | Manuscript | Researchers (post-adviser approval) | Pending |
| **P1** | Retrain all 3 CNN models on the full finalized dataset (5 matched seeds x 3 models x 2 conditions = 30 runs) and compute **SOP 2 subtype metrics** (Edited vs. Programmatically Generated) | ML Pipeline | Researchers (Google Colab + fixed benchmark PC) | Blocked on P0 dataset completion |
| **P2** | Update ForgeGuard (`app.py`): (1) hard-reject non-GCash uploads (hide results), (2) bulk upload max 10, (3) reorder `Model Comparison` strictly by SOP 1--5 + add SOP 2 section, (4) downloadable PDF/Print report, (5) Welcome/FAQ guide + Terms/Privacy links | Web System | Developer / Researchers | Ready to design |
| **P2** | Build lightweight **Standalone Best-Model Mobile App (APK)** (winning model only, no database, single + max-10 bulk upload, invalid receipt rejection) | Mobile App | Developer / Researchers (pending adviser confirmation) | Pending P0 & P1 |
| **P3** | Execute and log the **Live System Verification Matrix** (authentic/forged/invalid uploads + repeatability check) and run the **~10-item ISO/IEC 25010 System Evaluation** | Verification | Researchers + Test Users | Pending P1 & P2 |
