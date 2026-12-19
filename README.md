# AI-Enabled CI Lab

This repository implements the Lab 9 project for GitHub Actions and Jenkins.

## Local setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ruff check .
pytest --junitxml=reports/junit.xml --cov=app --cov-fail-under=90 --cov-report=term
```

## AI scripts

```powershell
python ai/ai_explain_failure.py reports/pytest.log --out reports/ai_failure_report.md
python ai/ai_review.py --base main --out reports/ai_review.md
python ai/ai_review.py --base main --out reports/ai_review.md --fail-on-high
```

Both AI scripts use `AI_TOKEN` when available. With no token or after an API failure, they print a report in offline mode.

## Lab tasks

- Task A: `is_pass` and boundary tests are implemented.
- Task B: both CI files use `--cov-fail-under=90`.
- Task D: `--fail-on-high` is enabled in both CI review commands. Offline rules include `eval/exec` and `subprocess(..., shell=True)`.
- Task C and Task E require run evidence and screenshots from GitHub Actions and Jenkins. Use [LAB_REPORT.md](LAB_REPORT.md) to record them after the runs.
