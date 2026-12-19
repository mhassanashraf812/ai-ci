"""AI step 1: explain why the tests failed."""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ai_helper import ask_llm  # noqa: E402

SYSTEM = (
    "You are a CI assistant helping a software engineering student. "
    "Read the pytest output and reply in Markdown with exactly four parts: "
    "1. Failed test(s) 2. Root cause (file and line) "
    "3. Suggested fix (code) 4. Confidence (High/Medium/Low). "
    "Use at most 150 words. Do not invent files or functions that are not in the log."
)


def failure_section(log: str) -> str:
    """Keep only the useful part of the log."""
    start = log.find("= FAILURES =")
    return log[start:] if start != -1 else log[-4000:]


def offline_summary(log: str) -> str:
    failed = [line for line in log.splitlines() if line.startswith(("FAILED", "ERROR"))]
    errors = [line for line in log.splitlines() if line.startswith("E ")][:6]
    if not failed:
        return "No failed tests found in the log."
    return (
        "**Failed test(s):**\n"
        + "\n".join(f"- `{item}`" for item in failed)
        + "\n\n**Error lines:**\n```\n"
        + "\n".join(errors)
        + "\n```"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log")
    parser.add_argument("--out", default="reports/ai_failure_report.md")
    args = parser.parse_args()

    if not os.path.exists(args.log):
        text = (
            "No test log found. The pipeline failed **before** the tests ran: "
            "check the Setup or Lint stage output."
        )
    else:
        with open(args.log, encoding="utf-8", errors="replace") as log_file:
            log = log_file.read()
        answer = ask_llm(SYSTEM, failure_section(log))
        text = answer if answer else "*(offline mode)*\n\n" + offline_summary(log)

    report = "## AI Failure Explanation\n\n" + text + "\n"
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as report_file:
        report_file.write(report)
    print(report)


if __name__ == "__main__":
    main()
