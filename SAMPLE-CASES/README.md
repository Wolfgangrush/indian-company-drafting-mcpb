# Sample Cases — Reviewer Examples

Three anonymised fact patterns. All party names are placeholders.

## Example 1 — nclt-section-241-242-petition

> *"Use the connector to draft a nclt section 241 242 petition (NCLT oppression and mismanagement petition under Sections 241-242 Companies Act 2013). Use anonymised placeholders for party names and figures."*

Tool sequence: `get_agent_instructions()` → `create_case_folder("nclt-section-241-242-petition")` → `list_case_types` → `get_case_type_format("nclt-section-241-242-petition")` → `get_pleading_base` → Reader (`case-facts.md`) → Format (`format-shell.md`) → Drafter (`draft-v1.md` + `draft-v1.docx`) → Verifier (`verification-report.md`) → Refiner (`draft-v2.md` + `draft-v2.docx`) → Overseer (`opposing-notes.md` + `final-draft.md` + `final-draft.docx`)

## Example 2 — nclt-scheme-of-arrangement

> *"Use the connector to draft a nclt scheme of arrangement (NCLT scheme of arrangement / amalgamation under Sections 230-232). Use anonymised placeholders for party names and figures."*

Tool sequence: `get_agent_instructions()` → `create_case_folder("nclt-scheme-of-arrangement")` → `list_case_types` → `get_case_type_format("nclt-scheme-of-arrangement")` → `get_pleading_base` → Reader (`case-facts.md`) → Format (`format-shell.md`) → Drafter (`draft-v1.md` + `draft-v1.docx`) → Verifier (`verification-report.md`) → Refiner (`draft-v2.md` + `draft-v2.docx`) → Overseer (`opposing-notes.md` + `final-draft.md` + `final-draft.docx`)

## Example 3 — nclt-section-66-reduction-of-capital

> *"Use the connector to draft a nclt section 66 reduction of capital (NCLT capital reduction petition under Section 66). Use anonymised placeholders for party names and figures."*

Tool sequence: `get_agent_instructions()` → `create_case_folder("nclt-section-66-reduction-of-capital")` → `list_case_types` → `get_case_type_format("nclt-section-66-reduction-of-capital")` → `get_pleading_base` → Reader (`case-facts.md`) → Format (`format-shell.md`) → Drafter (`draft-v1.md` + `draft-v1.docx`) → Verifier (`verification-report.md`) → Refiner (`draft-v2.md` + `draft-v2.docx`) → Overseer (`opposing-notes.md` + `final-draft.md` + `final-draft.docx`)

## Notes for the reviewer

- All examples use placeholders as a drafting aid (NOT a privacy control).
- No external API keys / accounts required.
- `save_draft_as_docx` requires `pandoc`.
- Case documents loaded are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures; mask identifiers beforehand (e.g. manually using the separate `pseudonymisation-gateway` repository) if confidentiality requires it.

---

## Synthetic case folder for Anthropic reviewer

A fully-fictional, placeholder-substituted case folder is bundled at:

`SAMPLE-CASES/synthetic-nclt-oppression-section-241-242/`

It contains 3 source documents (.docx) plus a `case-facts-background.md` narrative.

**To exercise the pipeline end-to-end**, point `read_case_folder(path)` at this folder and follow the orchestration script returned by `get_agent_instructions()`. The Reader stage will extract facts, the Format stage will load the case-type SKILL.md template, and the remaining four agents (Drafter → Verifier → Refiner → Overseer) will produce `final-draft.docx`.

All identifiers in the bundled documents are structural `[Placeholder]` labels used as a drafting aid (NOT a privacy control — there is no automatic pseudonymisation gateway in this connector, and the AI model sees whatever text is in loaded documents). Reviewers needing pseudonymisation for real client files should mask identifiers before loading, optionally using the separate `pseudonymisation-gateway` repository by hand.

