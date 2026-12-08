# Maintaining the Vitae recruiting skills

This public repository is the source of the ten recruiter skills and the guide to using them with Vitae. `vitaedotai/agent` is only the listing package for Claude, OpenAI and the other supported clients: the hosted connector, one `vitae` operating skill and client manifests. Make recruiting workflow changes here, never in the agent repository.

Keep each skill folder readable and self-contained, with local resources inside it so individual installation works. Changes must preserve catalog and manifest parity, fictional examples, user authorization, live-tool checks and human hiring decisions. Keep customer data, credentials and product implementation out of this repository.

- `catalog.json` is the version authority. The three plugin manifests, the marketplace file, every skill's `metadata.version` and `CHANGELOG.md` move together.
- Add a skill as `<name>/SKILL.md` with the frontmatter in `docs/authoring.md`, then add it to `catalog.json`, every manifest `skills` list, the README table and the changelog.
- Run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p 'test_*.py'` before a PR. Required current-head CI governs merge. Separate model reviewers require an explicit user request.
- Open a pull request for every change; do not push to `main`.
- Do not add a connector, hooks or apps to the plugin manifests here. The hosted connector lives in `vitaedotai/agent`.

## Claude model routing

- Standard implementation: Claude Sonnet 5.5.
- Big implementation (large or cross-cutting changes) and planning: Claude Opus 5.5 or newer.
- Audits, major or minor: the latest Claude Fable (5.2 today). Fable never implements or edits code.
