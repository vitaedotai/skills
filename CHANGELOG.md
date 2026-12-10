# Changelog

## 0.3.1

- Updated the tool references in `job-intake`, `job-ad-anonymity`, `sourcing-strategy`, `candidate-screening` and `interview-invitation` to the hosted connector's current catalog, where each task tool takes an `action` and its `input` (for example `get_jobs` with `action` `get_job`, `get_crm` with `action` `get_client`).
- Aligned the catalog, the plugin manifests, the Claude marketplace file and every skill at 0.3.1.

## 0.3.0

This repository is again the source of the recruiter skills and the guide to using them with Vitae; `vitaedotai/agent` is only the marketplace listing package.

- Added `job-ad-anonymity` and refreshed all ten skills from the unified plugin's 0.3.0 content, including the corrected invitation guidance that inspects live send and booking tools.
- Aligned the catalog, all three plugin manifests, the Claude marketplace file and every skill at 0.3.0.
- Rewrote the README, AGENTS.md, CONTRIBUTING.md and authoring guide for the new role, and removed `CLAUDE.md` in favour of `AGENTS.md`.

## 0.1.0

First installable release. See README for available capabilities and validation boundaries.

Added the separate Vitae Recruiter plugin package for Claude Code, Cursor, and Codex, with all nine existing workflows. Includes repository marketplace sources and an OpenAI upload ZIP builder. Public directory approval and client acceptance remain separate checks.
