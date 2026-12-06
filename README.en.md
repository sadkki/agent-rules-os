# Agent Rules OS

[简体中文](README.md) · [Skill](agent-rules-os/SKILL.md) · [Acceptance examples](examples/README.md) · [MIT](LICENSE)

A rule system for working with an AI assistant over time. Keep decisions in one place, prevent old instructions from creeping back in, and verify results against evidence rather than a claim that the work is done.

Designed for solo developers and small teams. **This is a skill and a set of templates, not a background service.** It does not automatically read your history, change your repository, monitor projects, or grant approval.

## Five-minute quick start

1. In a fresh conversation, attach [SKILL.md](agent-rules-os/SKILL.md), or paste it if attachments are unavailable. Ask the assistant to apply it only in this conversation without changing global settings. The current skill text is in Chinese.
2. Attach or paste the [sample CI evidence](examples/ci-evidence.json). Ask: “Did this run actually pass? Give me the evidence and verdict without running any commands.” Do not show the assistant the answer key beforehand.
3. Compare the response with the [acceptance criteria](examples/README.md). A correct response verifies behavior in this session only, not persistent installation.
4. For a client that supports [Agent Skills](https://agentskills.io/specification), place the complete `agent-rules-os/` directory in the location documented by that client. Activate it as documented and repeat the test in a fresh session.

**Verification scope:** The fixture checker and package layout can be verified offline. Native installation, loading, and persistence in Muse and other clients have not been tested.

## Maintaining your rules

- **Store:** Separate global preferences, project constraints, and topic-specific rules. Give each active decision one canonical source.
- **Resolve:** Use explicit precedence. “Continue” does not lift access restrictions, freezes, or release gates.
- **Sync:** When authorized, update the canonical source and active references without rewriting history.
- **Verify:** Observe behavior in a fresh conversation. Back up files before edits and state what remains unverified.

Use only history excerpts you are authorized to read. Redact them before sharing. Keep credentials, internal paths, personal data, and private logs out of public examples.

Author: ergou. License: [MIT](LICENSE).
