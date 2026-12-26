# GitHub Issues and Labels Guide

This document explains how issues, issue templates, and labels work in **Unlimited Bubbles**—both for contributors opening new issues and for maintainers triaging them.

---

## Available Issue Forms

Go to **Issues → New issue** and choose the form that matches your request:

1. **Knowledge request** (`knowledge_request.yml`) — Request a missing concept, tutorial, or learning resource.
2. **Category proposal** (`category_proposal.yml`) — Suggest a new top-level knowledge category or major restructure.
3. **Tool or open-source project submission** (`tool_submission.yml`) — Propose an AI tool, MCP server, developer tool, library, or open-source project.
4. **New technology proposal** (`new_technology.yml`) — Propose a framework, protocol, standard, or emerging technology.
5. **Bug report** (`bug_report.yml`) — Report an issue with repository scripts, workflows, templates, or documentation.

---

## Understanding Issue Fields

When creating an issue, fill in each field clearly so contributors and maintainers can act on it without guesswork:

- **Title:** Start with the form prefix (e.g., `[Knowledge]: Add Docker Fundamentals` or `[Tool]: Document OpenHands`).
- **Topic / Name:** The exact subject, tool, or technology name.
- **Category / Knowledge area:** Must match one of the repository's supported categories (`Programming`, `Web Development`, `Artificial Intelligence`, `Cloud and DevOps`, `Cybersecurity`, `Open Source`, `Computer Science`, `Emerging Technologies`, or `Other`).
- **Difficulty (`Suggested difficulty`):** `Beginner`, `Intermediate`, `Advanced`, or `All levels`. Helps contributors find tasks matching their experience.
- **Description (`What should be covered?`):** Specific subtopics, concepts, or questions the entry should address.
- **Acceptance criteria:** Concrete checklist of what makes a Pull Request complete (e.g., working code examples, official links, setup steps, license info).
- **Labels:** Categorize the issue by type, difficulty, area, and status.

---

## Label Groups

Labels are defined in [`config/labels.json`](../config/labels.json). Repository administrators can create them in **Issues → Labels** (or sync them via GitHub CLI/API).

- **Type:** `knowledge-request`, `tool-submission`, `new-technology`, `category-proposal`, `documentation`, `automation`, `bug`
- **Difficulty:** `good-first-issue`, `beginner`, `intermediate`, `advanced`
- **Area:** `programming`, `artificial-intelligence`, `cloud-devops`, `web-development`, `cybersecurity`, `open-source`, `computer-science`, `emerging-technologies`
- **Status:** `needs-triage`, `ready`, `in-progress`, `needs-review`, `blocked`

Apply one type label, one difficulty label where relevant, one or more area labels, and one status label.

---

## Maintainer Triage Workflow

1. Search for duplicate issues or existing content in `/knowledge`.
2. Confirm the request fits the repository scope.
3. Split overly broad requests into smaller, focused issues.
4. Apply appropriate labels and verify clear acceptance criteria.
5. Assign a contributor only after they comment and agree to work on the issue.
6. Close with a clear, polite explanation if out of scope or duplicate.
