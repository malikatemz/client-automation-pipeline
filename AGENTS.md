# AGENTS.md

## What this repository is

A template collection of small, standalone Python automation scripts for client
deliverables. It is **not** a package or a library: nothing is installed, there is
no shared module, and scripts do not import each other. Each pipeline is a single
self-contained file under `pipelines/` that is run directly with `python`.

## Layout

```
pipelines/       one script per automation (currently only email_report.py)
requirements.txt third-party deps (requests, pyyaml)
.env.example     SMTP settings template
README.md        pipeline table, setup, usage
LICENSE          MIT
```

## Current state of the repo

- `pipelines/email_report.py` is the only pipeline that exists. It generates a
  weekly report body and sends it over SMTP.
- The README pipeline table and Usage section describe `pipelines/data_sync.py`
  and `pipelines/slack_alerts.py`. **Those files do not exist yet.** Treat the
  README as a target, not a description of the code.
- The README's `python pipelines/email_report.py --config client_a.yaml` is stale.
  The real flags are `--to` (required), `--client`, `--subject`; there is no
  `--config` and no YAML input.

## Setup and run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # then fill in SMTP_* values
python pipelines/email_report.py --to client@example.com --client "Acme" --subject "Weekly Report"
```

Python 3 only (verified on 3.13). There is no version pin, no packaging config, and
no entry point — run the scripts by path.

## Tests, lint, formatting

None are configured: no test suite, no `pytest`/`unittest` files, no linter or
formatter config (`pyproject.toml`, `setup.cfg`, `.flake8`, `.pre-commit-config.yaml`
are all absent), and no CI workflows. Do not invent commands; if you add tooling,
say so in the README.

## Conventions in the existing code

- Standard library first. `email_report.py` uses only `argparse`, `smtplib`, `os`,
  `email.mime`, `datetime`.
- Module docstring with a one-line summary and a `Usage:` line.
- A `generate_*` function that returns a string, and a `send_*` function that
  performs the side effect; wired together under `if __name__ == "__main__":`.
- `argparse` for CLI options; type hints on function parameters and returns.
- Output is plain `print()`; there is no logging setup.
- Credentials and hosts come from `os.environ` only. Never hardcode or commit them.

## Gotchas

- **`.env` is not loaded automatically.** Nothing imports `python-dotenv` and no
  script calls `load_dotenv()`. `cp .env.example .env` only creates a file; the
  variables must be exported into the shell or the process environment.
- `SMTP_USER` and `SMTP_PASS` are required — the script indexes `os.environ[...]`
  and raises `KeyError` when they are missing. `SMTP_HOST` defaults to
  `smtp.gmail.com` and `SMTP_PORT` to `587`.
- `requests` and `pyyaml` are in `requirements.txt` but are not used by
  `email_report.py`. They are presumably intended for the pipelines not yet written;
  don't assume an installed dep is imported anywhere.
- `.env`, `output/`, `chroma_db/` and `__pycache__/` are gitignored. Keep secrets
  out of tracked files.

## Adding a pipeline

Create a new self-contained script in `pipelines/`, follow the structure above, add
its dependencies to `requirements.txt` only if it needs them, and add a row to the
README pipeline table. Update the README Usage section if the CLI differs from what
is documented there.
