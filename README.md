# 🌐 Unlimited Bubbles

### Knowledge has no boundaries. Contributions have no limits.

**Unlimited Bubbles** is a community-driven, open-source knowledge ecosystem built on GitHub. Its goal is to collect, organize, and share accurate, beginner-friendly technical knowledge contributed by developers, students, researchers, and open-source enthusiasts.

---

## Why Unlimited Bubbles Exists

Technical knowledge is often scattered across fragmented blog posts, outdated tutorials, and disconnected repositories. Developers and students frequently struggle to find:

- Clear, beginner-friendly explanations of core concepts
- Practical, working code examples
- Structured learning paths across domains
- Verified open-source tools and frameworks with honest licensing context
- Reliable references and real-world implementation examples

**Unlimited Bubbles** brings these resources together into one structured, searchable, community-maintained repository.

## Who Can Contribute?

Everyone is welcome—from first-time open-source contributors and B.Tech students to experienced engineers and technical writers.

### Contributor Pathways

| Pathway | Best For | Example Contributions |
| :--- | :--- | :--- |
| **Beginner** | First-time contributors & students | Concept explainers, fundamentals, small code examples, typo/link fixes, translations |
| **Intermediate** | Practicing developers | Step-by-step tutorials, framework guides, tool evaluations, comparisons |
| **Advanced** | Senior engineers & researchers | System architecture, AI agents & MCP deep dives, security reviews, automation |

Difficulty labels are guidance to help you pick a task—never a barrier to participating.

---

## Supported Knowledge Categories

All knowledge lives inside [`/knowledge`](knowledge/README.md) under eight core categories:

| Category | Directory | Example Topics |
| :--- | :--- | :--- |
| **Programming** | [`knowledge/programming/`](knowledge/programming/README.md) | Java, Python, C, C++, JavaScript, TypeScript |
| **Web Development** | [`knowledge/web-development/`](knowledge/web-development/README.md) | React, Node.js, Express, Spring Boot, Angular |
| **Artificial Intelligence** | [`knowledge/artificial-intelligence/`](knowledge/artificial-intelligence/README.md) | LLMs, RAG, AI Agents, MCP Servers, AI Tools |
| **Cloud & DevOps** | [`knowledge/cloud-devops/`](knowledge/cloud-devops/README.md) | AWS, Azure, Docker, Kubernetes, CI/CD |
| **Cybersecurity** | [`knowledge/cybersecurity/`](knowledge/cybersecurity/README.md) | Defensive security, OWASP, cryptography, network security |
| **Computer Science** | [`knowledge/computer-science/`](knowledge/computer-science/README.md) | Data Structures, Algorithms, OS, Databases, System Design |
| **Open Source** | [`knowledge/open-source/`](knowledge/open-source/README.md) | Developer tools, open-source projects, contribution guides |
| **Emerging Technologies** | [`knowledge/emerging-technologies/`](knowledge/emerging-technologies/README.md) | WebAssembly, Edge AI, Quantum Computing, new standards |

---

## Getting Started

1. **Explore existing knowledge:** Browse [`/knowledge`](knowledge/README.md) to see what topics are already covered.
2. **Pick an issue or propose a topic:** Visit [GitHub Issues](https://github.com/abhiram274/Unlimited-Bubbles/issues) and look for `good-first-issue`, `beginner`, or `knowledge-request`—or open a new issue using our issue forms.
3. **Read the guide:** Follow our step-by-step walkthrough in [CONTRIBUTING.md](CONTRIBUTING.md) and pick a template from [`/templates`](templates/).
4. **Fork, branch, and write:** Fork the repo, create a feature branch, add your Markdown file under the matching `/knowledge/<category>/` folder, and run local validation.
5. **Submit a Pull Request:** Open a PR referencing your issue (`Closes #<issue-number>`). Automated checks will verify formatting and metadata, and a maintainer will review your work before merging.

> **Note:** Passing automated CI checks is required, but human maintainer review is always required before a Pull Request is merged.

---

## Repository Map

- [`/knowledge`](knowledge/README.md) — Community-contributed technical knowledge organized by domain.
- [`/templates`](templates/) — Markdown templates for concepts, tutorials, tools, technologies, and projects.
- [`/schemas`](schemas/) — JSON schemas used to validate optional YAML metadata entries.
- [`/.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE/) — Structured issue forms for knowledge requests, tools, technologies, categories, and bugs.
- [`/.github/workflows`](.github/workflows/) — GitHub Actions workflows for Markdown linting, content validation, and link checking.
- [`/scripts`](scripts/) — Python validation utilities (`validate_content.py`).
- [`/docs`](docs/) — Governance, content model, review guidelines, licensing, and issue/label documentation.

---

## Ground Rules & Quality Standards

- **Original & attributed:** Write in your own words. Never copy copyrighted articles without permission.
- **Verified sources:** Cite official documentation, standards, papers, or upstream repositories. Never fabricate links.
- **Honest context:** Include version and `Last checked` dates for fast-changing tools and frameworks. Never claim a tool is free, open source, or production-ready without evidence.
- **Safety first:** Never include secrets, personal data, malicious code, or unsafe instructions.
- **Respectful community:** Follow our [Code of Conduct](CODE_OF_CONDUCT.md).

---

## Licensing

- **Code & Infrastructure:** Licensed under the [Apache License 2.0](LICENSE).
- **Community Knowledge & Documentation:** Licensed under [CC BY 4.0](CONTENT-LICENSE).
- Third-party materials retain their original licenses. See [docs/LICENSING.md](docs/LICENSING.md) for details.

---

## Helpful Links

- [Step-by-Step Contribution Guide](CONTRIBUTING.md)
- [Content Model](docs/CONTENT_MODEL.md)
- [Review Guidelines](docs/REVIEW_GUIDELINES.md)
- [Issue & Label Setup](docs/ISSUE_AND_LABEL_SETUP.md)
- [Security Policy](SECURITY.md)

**One issue. One contribution. One step toward unlimited knowledge.**
