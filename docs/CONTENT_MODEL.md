# Content Model

The initial knowledge directories are intentionally empty. This document defines the expected shape of future entries.

## Suggested directory structure

Each entry should live in a descriptive folder under the relevant category:

```text
knowledge/
  programming/
    java/
      classes-and-objects/
        README.md
        metadata.yml
```

## General entry requirements

- A clear title and concise summary.
- Category and intended audience.
- Relevant language/framework/tool and version, if applicable.
- Original explanation.
- Examples or practical steps where useful.
- Sources and references.
- Last checked date for fast-changing topics.

Use the specific template in `/templates`. Avoid creating large catch-all files.

## Tool entry requirements

Tool pages should distinguish:
- Open source (with a verifiable license)
- Source-available
- Free-to-use proprietary
- Freemium
- Paid

Include official project URL, repository URL if applicable, license name and link, platform support, maintenance evidence, pricing caveat, and last checked date. Never label a tool "open source" merely because its source code is visible.
