# Automation Plan

The launch policy is **automated checks + mandatory human approval**. No workflow in this starter repository automatically merges pull requests.

## Stage 1 — Safe baseline (launch)

- Validate changed Markdown files with markdownlint.
- Validate structured knowledge metadata against JSON Schemas.
- Check that knowledge files use expected templates and required metadata.
- Run basic duplicate-path / duplicate-ID checks.
- Run link checks on a scheduled or manually triggered basis to avoid flaky PR blocking.
- Run secret scanning and dependency/security alerts using GitHub's native security features where available.
- Run workflows with read-only permissions by default.
- Never execute untrusted PR code with secrets or write permissions.

## Stage 2 — Better content quality

- Add spelling and terminology checks.
- Validate code snippets in isolated, language-specific test jobs.
- Add optional AI-assisted editorial suggestions, clearly marked as non-authoritative.
- Add stale-link reporting and last-checked reminders for time-sensitive tool entries.

AI must not be the final factual reviewer and must not approve or merge PRs.

## Stage 3 — Contributor workflow

- Use GitHub issue forms to capture category, scope, audience, and difficulty.
- Require PRs to reference an issue for substantial knowledge additions.
- Use CODEOWNERS to request relevant reviewers.
- Protect the default branch: require pull requests, passing checks, and at least one maintainer approval.
- Consider a second approval for sensitive/security-related or high-impact content.

## Stage 4 — Optional trusted automation

Only after the project has stable policies and a proven contributor trust model:
- Consider auto-labeling and reviewer assignment.
- Consider auto-merge only for narrowly scoped, low-risk changes from trusted contributors.
- Never auto-merge arbitrary external contributions or AI-generated content solely because CI is green.

## Recommended GitHub settings

1. Set the default branch to `main`.
2. Protect `main` with a pull request requirement.
3. Require status checks from the workflows in `.github/workflows`.
4. Require at least one approving review from a maintainer.
5. Dismiss stale approvals when new commits are pushed.
6. Require conversation resolution.
7. Restrict direct pushes and force pushes.
8. Enable Dependabot alerts and secret scanning where available.
9. Use a `CODEOWNERS` file to route review requests.

## Workflow files

- `validate-content.yml`: schema and content structure checks.
- `markdown-check.yml`: Markdown linting.
- `link-check.yml`: scheduled/manual link checking.

Branch protection and repository labels are configured in GitHub Settings / Issues; workflow files alone cannot enable those settings.
