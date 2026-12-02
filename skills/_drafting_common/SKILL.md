---
name: _drafting_common
description: Shared reference for all 10 Indian company-law tribunal and IBC (Sections 9, 10, and 61) drafting skills in this connector. Holds the privacy disclosure (no automatic pseudonymisation — loaded documents are sent to the AI model), AI-style-marker blacklist, citation discipline, statutory currency rules (Companies Act 1956 -> 2013, Company Law Board -> NCLT, CrPC 1973 -> BNSS 2023, IEA 1872 -> BSA 2023), company-law / IBC limitation map, and mandatory 6-agent MCPB render/output-pairing discipline. NOT invoked directly — returned via get_pleading_base().
allowed-tools: read_case_folder, save_artifact, save_draft_as_docx
---

# `_drafting_common` — shared company-law drafting discipline

## Confidentiality & AI model data handling

This connector does **not** pseudonymise documents automatically, does **not** run a privacy firewall, and does **not** perform local-only re-substitution:

1. **Case documents you load are sent to the AI model you use (Claude or Gemini)**, and the model sees the real names, CIN/DIN/PAN numbers, addresses, and financial figures contained in those files.
2. Any `[Placeholder]` labels used in `case-facts.md` (such as `[Party-A]`, `[CIN-Placeholder]`, `[Amount-Placeholder]`) are a **drafting aid only, NOT a privacy control**.
3. If client confidentiality requires masking identifiers, **remove or mask client identifiers before loading documents** into the connector. As an optional manual step, you may use the separate `pseudonymisation-gateway` repository by hand before loading files.
4. `.gitignore` excludes `case-facts.md`, `case-config.md`, and generated draft artifacts so working files are not committed accidentally.

## AI-style-marker blacklist

Stripped by the Refiner before output:

- Em-dash (`—`) used as sentence-internal pause (replaced with semicolon or comma-bounded clause)
- Sentence-final *thereby* / *hereby* / *whereby* without an attached verb
- *Moreover*, *furthermore*, *additionally*, *in addition* as sentence-openers — replaced with *"The Petitioner submits that"* / *"The Applicant submits that"* / *"The Appellant submits that"*
- *Navigate*, *delve*, *foster*, *robust*, *seamless* (metaphorical uses)
- *It is important to note that*, *it should be noted that*, *worthy of note* — replaced with direct prose
- Bullet-list-style structure in operative paragraphs (operative paragraphs are numbered, not bulleted)

## Citation discipline

The Drafter does **not** generate case names or citations from training memory. Every case citation in any pleading or explanatory note must trace to a user-supplied source or a case-type skill authority verified by the advocate. Untraceable citations become `[CITATION NEEDED]` placeholders.

Core company-law and IBC authorities referenced across the skills (to be verified by the advocate before filing):

- *Mobilox Innovations Pvt. Ltd. v. Kirusa Software Pvt. Ltd.* (2018) 1 SCC 353 — pre-existing-dispute test under Section 8(2)(a) and Section 9 IBC
- *Innoventive Industries Ltd. v. ICICI Bank* (2018) 1 SCC 407 — IBC admission framework (default, completeness, IRP eligibility) and moratorium under Section 14
- *Vidya Drolia v. Durga Trading Corporation* (2021) 2 SCC 1 — non-arbitrability of oppression/mismanagement (Sections 241–242) and insolvency matters
- *Tata Consultancy Services Ltd. v. Cyrus Investments Pvt. Ltd.* (2021) 9 SCC 449 — scope of Section 241–242 oppression and mismanagement reliefs
- *K. Sashidhar v. Indian Overseas Bank* (2019) 12 SCC 150 and *Committee of Creditors of Essar Steel India Ltd. v. Satish Kumar Gupta* (2020) 8 SCC 531 — non-justiciability of CoC commercial wisdom under Section 61(3) IBC
- *V. Nagarajan v. SKS Ispat & Power Ltd.* (2022) 2 SCC 244 — hard-stop 30 + 15 day limitation under Section 61(2) IBC from date of order

## Statutory currency rules

Every pleading filed today should cite the operative statute:

- **Companies Act 1956 → Companies Act 2013** (e.g., §§ 397/398 → §§ 241/242; § 399 → § 244; §§ 391–394 → §§ 230–232; §§ 100/102 → § 66; §§ 235/237 → § 213; § 560 → §§ 248–252; § 433 → §§ 271–272 read with IBC 2016)
- **Company Law Board → National Company Law Tribunal (NCLT)**
- **Companies (Court) Rules 1959 → NCLT Rules 2016 / NCLAT Rules 2016** and subject-specific 2014/2016 Rules
- **Section 200 CrPC 1973 → Section 223 BNSS 2023** (where Magistrate complaints arise under Companies Act offences)
- **Section 482 CrPC 1973 → Section 528 BNSS 2023**
- **Section 65B Indian Evidence Act 1872 → Section 63 Bharatiya Sakshya Adhiniyam 2023** (electronic records / MCA-21 printouts / DEMAT statements)
- **Section 126 IEA 1872 → Section 132 BSA 2023** (advocate-client privilege)

## Limitation Act 1963 & statutory limitation map (Company Law & IBC)

| Case-type | Provision / Article | Period |
|---|---|---|
| NCLT Section 241–242 oppression & mismanagement | Section 433 Companies Act 2013 read with Article 137 Limitation Act 1963 | 3 years from accrual (continuing oppression keeps cause alive) |
| NCLT Section 245 class action | Article 137 Limitation Act 1963 | 3 years from accrual |
| NCLT Section 213 investigation | Article 137 Limitation Act 1963 | 3 years from accrual |
| NCLT Section 252(1) revival appeal (company) | Section 252(1) Companies Act 2013 | 3 years from date of ROC strike-off order |
| NCLT Section 252(3) revival application | Section 252(3) Companies Act 2013 | 20 years from Official Gazette publication |
| IBC Section 9 operational creditor application | Article 137 Limitation Act 1963 + Section 18 acknowledgement | 3 years from date of default |
| NCLAT Section 421 Companies Act appeal | Section 421(3) Companies Act 2013 | 45 days from receipt of NCLT order (+ up to 45 days on sufficient cause) |
| NCLAT Section 61 IBC appeal | Section 61(2) IBC 2016 | 30 days from date of NCLT order (+ up to 15 days on sufficient cause; 45-day hard stop) |

## Render & mandatory six-agent pipeline discipline

- **Strict six-agent pipeline:** Every drafting session follows all six stages in order: **Reader → Format → Drafter → Verifier → Refiner → Overseer**. Do NOT skip the Verifier or the Overseer.
- **Formatting & `.docx` generation:** Save every markdown artifact via `save_artifact(case_folder, relative_path, content)` and generate `.docx` outputs via `save_draft_as_docx(markdown_text, f"{case_folder}/<name>.docx")`. `save_draft_as_docx` automatically runs `pandoc` with `--from=markdown+pipe_tables+raw_tex` and the bundled `reference.docx` (A4, TNR 14pt, 1.5 line spacing, top-center page numbers, no footer), then runs `fix_docx_tables.py` to enforce fixed table column widths.
- **Output pairing map:**
  - Reader: `case-facts.md`
  - Format: `format-shell.md`
  - Drafter: `draft-v1.md` + `draft-v1.docx`
  - Verifier: `verification-report.md`
  - Refiner: `draft-v2.md` + `draft-v2.docx`
  - Overseer: `opposing-notes.md` + `final-draft.md` + `final-draft.docx`
