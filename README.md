<div align="center">

<img src="docs/banner.png" width="820"/>

**A local-execution drafting connector for India's company-law tribunals — NCLT and NCLAT.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

</div>

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Pipeline: 6-agent](https://img.shields.io/badge/pipeline-6--agent-blue)
![Forums: NCLT · NCLAT](https://img.shields.io/badge/forums-NCLT%20%C2%B7%20NCLAT-informational)
![Type: MCPB connector](https://img.shields.io/badge/type-MCPB%20connector-blueviolet)

</div>


# wolfgang_rush — Indian Company Law Drafting

**MCPB Desktop Extension** for Indian advocates using Claude Desktop App. Local MCP server execution. Zero publisher data collection.

> *Also available as a Claude Code Plugin:* *[github.com/Wolfgangrush/indian-company-drafting](https://github.com/Wolfgangrush/indian-company-drafting)*

## What this connector does

NCLT (Sections 241-242 oppression, 230-232 schemes, 66 reduction, 252 revival, 213/214 investigation, 245 class action) + NCLAT (421 + IBC 61) + IBC Section 9/10 applications.

## Case types

- `nclt-section-241-242-petition` — NCLT oppression and mismanagement petition under Sections 241-242 Companies Act 2013
- `nclt-scheme-of-arrangement` — NCLT scheme of arrangement / amalgamation under Sections 230-232
- `nclt-section-66-reduction-of-capital` — NCLT capital reduction petition under Section 66
- `nclt-section-252-revival-struck-off-company` — NCLT revival of struck-off company under Section 252
- `nclt-section-213-investigation` — NCLT investigation petition under Section 213 / 214
- `nclt-section-245-class-action` — NCLT class action under Section 245
- `nclat-appeal-section-421` — NCLAT appeal under Section 421 Companies Act
- `nclat-appeal-section-61-ibc` — NCLAT appeal under Section 61 IBC
- `ibc-section-9-operational-creditor-application` — IBC Section 9 operational creditor application
- `ibc-section-10-corporate-applicant` — IBC Section 10 corporate applicant initiation

## Install

1. Claude Desktop App → **Settings → Extensions → Install Extension**
2. Select `wolfgang-indian-company-drafting.mcpb`
3. Enable

## System requirements

Claude Desktop App ≥ 0.10.0 · Python ≥ 3.10 · `pandoc` for .docx · `pdftotext` for PDF case-files (optional)

## Privacy

The Publisher (`wolfgang_rush`) operates no server and collects no telemetry or user data. **However, the case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.** There is no automatic pseudonymisation or privacy firewall in this connector. Canonical policy: **<https://wolfgangrush.github.io/privacy/>**


## Architecture · how the six agents work

This connector runs a strict six-agent pipeline locally on your machine:

| Agent | What it does | Output |
|---|---|---|
| **Reader** | Reads every input document. Extracts facts with per-document audit log. Any `[Placeholder]` labels in `case-facts.md` are a drafting aid only, NOT a privacy control. | `case-facts.md` |
| **Format** | Loads the case-type-specific skill + bench/forum parameters + pleading base. Maps Reader's facts into the format placeholders. | `format-shell.md` |
| **Drafter** | Writes the first complete draft — Cause Title, Statutory Opening, Synopsis, Statement of Facts, Grounds, Prayer, Verification, Counsel Block, Index, Annexure List. | `draft-v1.md` + `draft-v1.docx` |
| **Verifier** | Anti-hallucination firewall. Compares draft-v1 against case-facts.md fact-by-fact. Flags hallucinated dates, fabricated citations, unsupported assertions, orphan annexure markers, missing factual basis. | `verification-report.md` |
| **Refiner** | Applies every Verifier flag. Polishes language to formal Indian pleading register. Enforces Registry formatting. Strips AI-style markers. | `draft-v2.md` + `draft-v2.docx` |
| **Overseer** | Reads draft-v2 with opposing-counsel lens. Finds weak prayers, contradictory facts, attackable defects, missing limbs of argument. Suggests hardening. | `opposing-notes.md` + `final-draft.docx` |

The pipeline is **forced by the connector itself** — the `get_agent_instructions()` tool is the mandatory first call when you ask for a draft and returns an 11-step orchestration script that names every agent's tool call. The Drafter cannot legitimately produce final output without the Reader having saved `case-facts.md` first. The `save_artifact` tool's allow-list rejects standalone python-docx or JavaScript generator scripts.

→ **Full pipeline architecture: [wolfgangrush.github.io/mcpb/agents/](https://wolfgangrush.github.io/mcpb/agents/)**

## Privacy notice — what the AI model sees

This connector does **not** pseudonymise documents automatically, does **not** run a three-layer firewall, and does **not** perform local-only placeholder re-substitution:

- **Case documents you load are sent to the AI model you use (Claude or Gemini)**, and the model sees the real names, addresses, identifying numbers, and financial figures contained in those files.
- **Any `[Placeholder]` labels in `case-facts.md`** (such as `[Party-A]`, `[Address-Placeholder]`, `[PAN-Placeholder]`, `[Amount-Placeholder]`) are a **drafting aid only, NOT a privacy control**.
- **If confidentiality requires masking client identifiers**, remove or mask them **before** loading documents into the connector. As an optional manual step, you can use the separate [`pseudonymisation-gateway`](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository by hand before passing files to this connector.

## ⚖️ DPDP Act 2023 — what this means for you

**Publisher position.** wolfgang_rush, in its capacity as software publisher, is **neither a Data Fiduciary nor a Data Processor** under the DPDP Act 2023 in respect of this connector. The connector server runs on your machine, and there is no wolfgang_rush server, telemetry, or API endpoint that the publisher controls. Section 2(i) requires "determining purpose and means of processing" — wolfgang_rush determines neither.

**User position.** You — the advocate using this connector — are the **Data Fiduciary** for your own client's personal data. This was true before installing the connector and remains true after. Your obligations under Sections 4, 5, 6, 8, 9, 11, 13 of the DPDP Act 2023 continue independent of this connector.

**What the connector helps with.** The Reader's per-document audit log supports Section 8(8) (data accuracy). The Section 17(2)(a) exemption ("personal data processed for the purposes of any legal proceeding") substantially covers most everyday advocate processing. If you wish to avoid sending client PII to the AI model, manually mask or remove client identifiers before loading documents (for example, using the separate `pseudonymisation-gateway` repository by hand).

**What the connector does not do.** It does not pseudonymise or redact personal data before sending context to the AI model, and it does not, by itself, satisfy any DPDP notice / consent / grievance-redressal obligation. Those remain yours to operationalise. It does not cover the LLM operator's (Anthropic's or Google's) data handling — that is governed by your AI provider's own terms.

→ **Full DPDP applicability analysis: [wolfgangrush.github.io/mcpb/dpdp/](https://wolfgangrush.github.io/mcpb/dpdp/)**

## Multilingual install guides

[हिन्दी](https://wolfgangrush.github.io/mcpb/hi/) · [मराठी](https://wolfgangrush.github.io/mcpb/mr/) · [தமிழ்](https://wolfgangrush.github.io/mcpb/ta/) · [తెలుగు](https://wolfgangrush.github.io/mcpb/te/) · [বাংলা](https://wolfgangrush.github.io/mcpb/bn/) · [ગુજરાતી](https://wolfgangrush.github.io/mcpb/gu/) · [ಕನ್ನಡ](https://wolfgangrush.github.io/mcpb/kn/) · [ਪੰਜਾਬੀ](https://wolfgangrush.github.io/mcpb/pa/) · [മലയാളം](https://wolfgangrush.github.io/mcpb/ml/) · [اردو](https://wolfgangrush.github.io/mcpb/ur/)

## ⚠️ AI verification disclaimer · Confidentiality note

> **⚠️ AI can make mistakes — please verify the information before filing.**
> Every draft produced by this connector is a STARTING POINT. The Verifier
> agent runs an anti-hallucination firewall and the Overseer agent runs an
> opposing-counsel review, but neither replaces an advocate's independent
> verification of statutory references, citation accuracy, factual fidelity,
> and Registry-formatting compliance with the user's NCLT / NCLAT bench.
> The advocate filing the pleading remains responsible for the contents.
>
> **Confidentiality note.** The case documents you load are sent to the AI
> model you use (Claude or Gemini), and the model sees real names, numbers,
> and figures. Any `[Placeholder]` labels in `case-facts.md` are a drafting
> aid, NOT a privacy control. Remove or mask client identifiers before loading
> documents if confidentiality requires it (optionally using the separate
> `pseudonymisation-gateway` repository by hand).

## Examples

Three example prompts that demonstrate core functionality. Full prompt text with expected tool sequence is in `SAMPLE-CASES/README.md`.

- *"Draft an oppression and mismanagement petition under Sections 241–242 of the Companies Act 2013 before the NCLT."*
- *"Draft an application under Section 9 of the IBC 2016 by an operational creditor before the NCLT."*
- *"Draft a Section 230 scheme-of-compromise application before the NCLT."*

See `SAMPLE-CASES/README.md` for the full prompt text and the expected tool-call sequence the Anthropic reviewer can use to exercise the pipeline end-to-end.

## License

MIT.

## Publisher

**wolfgang_rush** — independent open-source legal-tech publisher. Contact: wolfgangrush@gmail.com

## Source

<https://github.com/Wolfgangrush/indian-company-drafting-mcpb>

## Sample cases

See `SAMPLE-CASES/`.
