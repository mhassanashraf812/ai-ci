# Lab 9 Report

## Task 6 - GitHub Actions vs Jenkins

| Criterion | GitHub Actions | Jenkins |
|---|---|---|
| Setup effort | One YAML file; no server to install | Install Docker, Jenkins, plugins and maintain the server |
| Where it runs | GitHub-hosted virtual machines | Jenkins server or agents |
| Pipeline file | `.github/workflows/ci.yml` | `Jenkinsfile` |
| Secrets | `GITHUB_TOKEN` plus repository secrets | Jenkins Credentials store |
| Triggers from GitHub | Push, pull request, schedule, manual | Webhooks or SCM polling |
| Cost | Free public repository usage; private minutes included | Free software; server and maintenance cost |
| Best for | GitHub projects needing fast setup | Controlled/private environments and custom hardware |

## Task C - AI evaluation

| Bug | Failed test(s) | AI root cause | Correct? | Fix worked? |
|---|---|---|---|---|
| 1 | _Record after run_ | _Record after run_ | _Yes/Partly/No_ | _Yes/No_ |
| 2 | _Record after run_ | _Record after run_ | _Yes/Partly/No_ | _Yes/No_ |
| 3 | _Record after run_ | _Record after run_ | _Yes/Partly/No_ | _Yes/No_ |

Write 5-6 lines summarising how often the AI was correct and what evidence or review is needed before trusting it.

## Task E - Recommendation

For a five-person student startup, use GitHub Actions unless the team needs private infrastructure or systems outside GitHub. It is quicker to set up, provides hosted runners, and keeps pipeline configuration with the repository.
