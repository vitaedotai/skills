# Contributing

New workflows, fixes and releases for the recruiter skills belong in this repository. Read the [authoring guide](docs/authoring.md) first. The connector, the `vitae` operating skill and marketplace manifests live in [vitaedotai/agent](https://github.com/vitaedotai/agent).

Check a change before opening a pull request:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s scripts -p 'test_*.py'
```

Keep examples fictional. Never include candidate data, credentials or customer information. Add a behavioral case to `evals/cases.md` when a change fixes a new failure mode.
