# Privacy Policy

This connector follows the canonical wolfgang_rush privacy policy.

**Full text:** <https://wolfgangrush.github.io/privacy/>

## Summary

- **Data collected:** none
- **Server operated by Publisher:** none
- **Telemetry / analytics:** none
- **Third-party sharing:** none
- **Data retention:** none

The local MCP server runs on the user's machine and the Publisher (`wolfgang_rush`) never receives any user data. **However, the case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.**

## Claude memory · chat history · uploaded files

This connector does **not** read, query, or extract data from Claude memory, chat history, conversation summaries, or user-uploaded files outside the case folder. It operates **only** on files in the validated case-folder path passed to its tools (`read_case_folder(path)` and equivalents).

## What the AI model sees (no automatic pseudonymisation)

This connector does **not** pseudonymise documents automatically, does **not** run a privacy firewall, and does **not** re-substitute placeholders locally:

- Any case documents you load are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures.
- Any `[Placeholder]` labels in `case-facts.md` are a drafting aid only, **NOT** a privacy control.
- If confidentiality requires masking client identifiers, remove or mask them before loading documents. You may use the separate [`pseudonymisation-gateway`](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository by hand as an optional manual step.

## Contact

wolfgangrush@gmail.com
