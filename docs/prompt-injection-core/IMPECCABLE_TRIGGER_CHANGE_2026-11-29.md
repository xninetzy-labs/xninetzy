# Impeccable skill and global frontend design trigger

Owner instructions: "insttall smeua cli ku dnegan ini https://impeccable.style/ ke semua agent cli ku" and "trigger itu di global prompt ya". These authorize the skill installation and the prompt change below. They do not authorize design hooks, telemetry changes or a commit.

## Installation

Impeccable 4.12.0 (Apache-2.0, `pbakaus/impeccable`, npm `impeccable`) is installed globally in nine CLIs. The official installer ran with `--user --no-hooks`; its engine v0.1.32 sits in `~/.impeccable/bin/` and was checked against the shipped `engine-checksums.txt`. The installer's output was first generated under a scratch HOME and inspected, because each provider build differs (the skill text carries provider-specific paths), so the single-canonical-copy-plus-symlink pattern used for other skills does not fit.

| CLI | Location | Method |
|---|---|---|
| Claude Code | `~/.claude/skills/impeccable`, `~/.claude/agents/impeccable-*.md` | installer |
| Codex | `~/.agents/skills/impeccable`, symlink `~/.codex/skills/impeccable` | installer, symlink |
| `~/.agents` | `~/.agents/skills/impeccable` | installer (same build as Codex) |
| Gemini CLI | `~/.gemini/skills/impeccable` | installer |
| Kiro | `~/.kiro/skills/impeccable` | installer |
| Cursor | `~/.cursor/skills/impeccable`, `~/.cursor/agents/impeccable-*.md` | installer |
| OpenCode | `~/.config/opencode/skills/impeccable`, `~/.config/opencode/commands/impeccable.md` | installer |
| Copilot CLI | `~/.copilot/skills/impeccable`, `~/.copilot/agents/impeccable-*.agent.md` | copilot build from the same engine copied by hand, because the installer's global copilot scope would write `~/.github/skills` |
| Qwen Code | symlink `~/.qwen/skills/impeccable` to the Claude build | the installer has no qwen provider |

Not installed: the design hooks. They run outside model approval and edit each CLI's settings, which the owner did not ask for. `~/.claude/settings.json` is unchanged. Hooks can be added later with `npx impeccable install --user` and answering yes, after review. Telemetry is untouched: the skill still fetches visual directions from impeccable.style, and `npx impeccable telemetry off` stops the anonymous record of which direction was picked.

## Prompt change

CORE_PROMPT routing rule 7 loads skill `impeccable` for frontend design, redesign, critique, audit, polish and animation work before generic skill selection. The owner's FigCraft file stays the design source and `DESIGN.md` never overrides it, so `figcraft-ui-sync` loads beside it. Live mode, URL scans and screenshots drive a browser, so the agent asks first under CORE_RULES. Documents, decks and PDFs stay with `document-studio`. `references/artifacts-and-design.md` names `impeccable` beside `figcraft-ui-sync`. The manifest version stays 2.4.0 (the validator accepts only 2.2.0, 2.3.0 and 2.4.0); the revision is `2026-11-29-impeccable-design-trigger`.

Delivery: Claude Code and Codex read the shared files directly. Gemini, Qwen, OpenCode, `~/.agents/AGENTS.md` and Copilot carry a marked block `xn-impeccable-design` after their `xn-owner-security` block. Cursor and Kiro have no marked block: Cursor's rule file only points at CORE_PROMPT, and Kiro has no global instruction file, so both rely on the skill description alone. This proves installed configuration, not model compliance in every client.

## Verification and rollback

`scripts/validate_prompt_contract.py --installed` reports every file as a match and `tests/governance/test_prompt_contract.py` passes. The launcher in all nine skill folders runs `detect --list-rules`. Backups of the three shared files and the five embedded files, with `SHA256SUMS.txt`, are in `~/.xninetzy/backups/2026-11-29-impeccable-trigger/`. To roll back, restore those files, remove the `xn-impeccable-design` blocks, revert the three repo files with git, and delete the `impeccable` entries in each skills folder together with `~/.impeccable`. Nothing is committed.
