<p align="center"><a href="https://vitae.ai"><img src="assets/logo.png" width="96" height="96" alt="Vitae.ai" /></a></p>

# Vitae recruiting skills

Ten free, open recruiter skills for any AI assistant, plus a short guide to using them with [Vitae](https://vitae.ai). They cover the recruiting work from the first conversation with a hiring manager to the candidate shortlist. Use them on their own with the context you supply, or connect your assistant to Vitae to work with real records.

## Install

Every skill is a portable `SKILL.md` folder that installs on its own.

```bash
bunx skills add vitaedotai/skills --list
bunx skills add vitaedotai/skills --skill job-intake
bunx skills add vitaedotai/skills
```

Claude Code can add the whole set as one plugin:

```text
/plugin marketplace add vitaedotai/skills
/plugin install vitae-recruiting-skills@vitae-recruiting-skills
```

Codex and Cursor read the native manifests in `.codex-plugin/` and `.cursor-plugin/`. Skill installs provide instructions only. They send nothing and never book, save or approve anything on their own.

## Skills

| Skill | Use it to |
| --- | --- |
| [job-intake](job-intake/SKILL.md) | Turn a recruiting vacancy or hiring-manager conversation into an agreed job brief, with requirements, constraints, and open questions. |
| [job-ad-anonymity](job-ad-anonymity/SKILL.md) | Check a job advert before it is published or sent to job boards for client names, people, contact details and internal notes, then suggest anonymised wording. |
| [hiring-scorecard](hiring-scorecard/SKILL.md) | Build a job-related evaluation scorecard with evidence criteria and anchored ratings before screening or interviews. |
| [sourcing-strategy](sourcing-strategy/SKILL.md) | Translate an agreed hiring brief into candidate search hypotheses, search queries, channels, and a measurable sourcing plan. |
| [candidate-screening](candidate-screening/SKILL.md) | Compare candidate evidence with an agreed role scorecard, identify missing information, and prepare a recruiter review without making automatic hiring decisions. |
| [candidate-outreach](candidate-outreach/SKILL.md) | Write personalized initial recruiting invitations and follow-ups using verified role and candidate facts, with clear calls to action and respectful stop conditions. |
| [interview-invitation](interview-invitation/SKILL.md) | Draft a clear interview invitation or rescheduling message with confirmed stage, time zone, duration, format, participants, and preparation. |
| [interview-kit](interview-kit/SKILL.md) | Prepare a structured interview plan with job-related questions, follow-up probes, evidence notes, and calibrated assessment guidance. |
| [candidate-presentation](candidate-presentation/SKILL.md) | Create a factual candidate shortlist or client presentation from authorized candidate records, role criteria, and screening or interview evidence. |
| [recruitment-workflow](recruitment-workflow/SKILL.md) | Coordinate a recruitment assignment from intake to candidate presentation, select the appropriate recruiter skill, and track evidence, owners, approvals, and next actions. |

## Using them with Vitae

1. Start with the skills alone. Paste the role, the candidate facts or the advert, and ask for the output: "Turn this role brief into a hiring scorecard", "Check this advert before we send it to the boards".
2. To work on your real jobs, candidates and pipelines, connect your assistant to the hosted Vitae connector and finish OAuth. Setup for Claude, Codex, Cursor, Gemini and others is in [vitaedotai/agent](https://github.com/vitaedotai/agent#install), which also carries the `vitae` operating skill that teaches an assistant how to use the connector.
3. Inspect the live tool list before a send or a booking, and tell drafts, pending approvals and completed actions apart. Changes to business data can return a pending approval in Vitae that a person resolves there.
4. The assessments support a human recruiter's review. The skills never make an automatic hiring decision.

## Contribute

Add or improve a skill here. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [authoring guide](docs/authoring.md). Examples are fictional; keep candidate information, customer data and credentials out of this repository.

[Vitae.ai](https://vitae.ai) · [Documentation](https://docs.vitae.ai/reference/mcp) · [Support](https://github.com/vitaedotai/skills/issues)
