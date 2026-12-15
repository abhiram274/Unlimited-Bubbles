# Contributing to Unlimited Bubbles

Thank you for helping grow Unlimited Bubbles. Contributions can be knowledge, tools, tutorials, code, tests, accessibility improvements, translations, or project infrastructure.

## 1. Find or propose a contribution

1. Search existing issues and pull requests before opening a new issue.
2. Choose an issue that matches your interest and experience.
3. Comment that you would like to work on it. Wait for maintainer acknowledgement if the issue is likely to attract multiple contributors.
4. If the topic is missing, open the appropriate issue form.

An issue describes a knowledge gap or a bounded task. It is not permission to add unrelated material.

## 2. Prepare your contribution

- Fork the repository and create a descriptive branch.
- Use the appropriate template in `/templates`.
- Add content only to the relevant `/knowledge` category.
- Keep one concept, tool, or closely related set of changes per pull request.
- Prefer original explanations written in your own words.
- Link authoritative sources, preferably official documentation, standards, papers, or upstream repositories.
- State relevant product, framework, and version information.
- For tools and projects, include the official URL, license evidence, maintenance/activity context, platform support, and pricing/free-tier caveats where relevant.
- Mark unknown details as unknown. Never guess.

## 3. Knowledge quality requirements

A useful contribution should:

- Explain what the subject is and why it matters.
- Be understandable to its intended audience.
- Include practical examples when they improve understanding.
- Separate prerequisites, steps, limitations, and troubleshooting where relevant.
- Cite sources for claims that are not common knowledge.
- Avoid promotional language and unsupported superlatives.
- Avoid duplicate content; improve or extend an existing page where possible.
- Respect copyright, trademarks, privacy, and third-party licenses.

For rapidly changing topics such as AI tools, include an `Last checked` date and explain that availability, pricing, features, and licenses can change.

## 4. Pull request process

1. Make sure the PR addresses an existing issue or explains why a new issue was not needed.
2. Complete the pull request template.
3. Run relevant checks locally when practical.
4. Ensure automated checks pass.
5. Respond constructively to review feedback.
6. Wait for explicit maintainer approval and merge.

**Do not merge your own PR unless you have explicit repository permission and the applicable branch protection policy allows it.** Passing CI is necessary but not sufficient.

## 5. Suggested content locations

- Programming concepts: `knowledge/programming/<language-or-topic>/`
- AI concepts and tools: `knowledge/artificial-intelligence/<topic>/`
- Cloud and DevOps: `knowledge/cloud-devops/<topic>/`
- Web development: `knowledge/web-development/<technology>/`
- Cybersecurity: `knowledge/cybersecurity/<topic>/`
- Open-source projects and tools: `knowledge/open-source/<topic>/`
- Computer science: `knowledge/computer-science/<topic>/`
- Emerging technologies: `knowledge/emerging-technologies/<topic>/`

If no category fits, propose one rather than creating a new top-level folder without discussion.

## 6. Local validation

The repository's GitHub Actions workflows run the available automated checks. To run the basic content validator locally:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_content.py
```

Run Markdown linting if Node.js is available:

```bash
npx markdownlint-cli2 "**/*.md"
```

## 7. Commit and PR conventions

Suggested commit prefixes:

- `docs:` knowledge or documentation
- `content:` new or updated knowledge entry
- `feat:` new functionality
- `fix:` bug fix
- `test:` tests
- `ci:` automation
- `chore:` maintenance

Use a clear PR title and include `Closes #<issue-number>` when applicable.

## 8. Respectful collaboration

Follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Be patient with beginners, explain requested changes, and critique ideas rather than people.

Thank you for contributing!
