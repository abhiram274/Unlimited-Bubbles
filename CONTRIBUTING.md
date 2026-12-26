# Contributing to Unlimited Bubbles

Thank you for helping grow **Unlimited Bubbles**! Whether you are making your very first open-source contribution or sharing deep technical expertise, this guide walks you through the entire process from start to finish.

---

## Step 1: Prerequisites

Before you begin, make sure you have:

- **A GitHub account** ([github.com](https://github.com/))
- **Git installed** on your computer ([git-scm.com](https://git-scm.com/downloads))
- **Basic Markdown knowledge** (headings, lists, code blocks, links)
- **A code editor**, such as [VS Code](https://code.visualstudio.com/)
- *(Optional, for local validation)* **Python 3.10+** and/or **Node.js 18+**

---

## Step 2: Find or Propose a Contribution

1. Browse [open GitHub Issues](https://github.com/abhiram274/Unlimited-Bubbles/issues) and search existing files in [`/knowledge`](knowledge/README.md) to avoid duplicates.
2. Pick an **open, unassigned** issue that matches your interests (look for `good-first-issue`, `beginner`, or `knowledge-request`).
3. Leave a brief comment on the issue saying you would like to work on it, and wait for maintainer acknowledgment if needed.
4. **Want to propose a new topic?** Open **Issues → New issue** and choose the matching form (`Knowledge request`, `Tool or open-source project submission`, `New technology proposal`, or `Category proposal`). See [docs/ISSUE_AND_LABEL_SETUP.md](docs/ISSUE_AND_LABEL_SETUP.md) for details on every field.

> An issue defines a specific knowledge gap or bounded task. Keep one concept, tool, or closely related topic per Pull Request.

---

## Step 3: Fork the Repository

1. Open [abhiram274/Unlimited-Bubbles](https://github.com/abhiram274/Unlimited-Bubbles) on GitHub.
2. Click the **Fork** button in the top-right corner.
3. Keep the default repository name (`Unlimited-Bubbles`) and click **Create fork**.

---

## Step 4: Clone Your Fork

Open your terminal (Git Bash, PowerShell, or VS Code Terminal) in the folder where you keep your projects and run:

```bash
git clone https://github.com/<YOUR-GITHUB-USERNAME>/Unlimited-Bubbles.git
cd Unlimited-Bubbles
```

Replace `<YOUR-GITHUB-USERNAME>` with your actual GitHub username.

---

## Step 5: Configure Git (If Needed)

If this is your first time using Git on your machine, set your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

---

## Step 6: Create a New Branch

Never commit directly to `main`. Create a descriptive branch for your contribution:

```bash
git checkout -b docs/java-classes
```

Use clear prefixes such as `docs/`, `content/`, `feat/`, or `fix/`.

---

## Step 7: Create the Required Folders

Place your contribution inside the matching category under `knowledge/`. Use **lowercase** folder names with **hyphens** between words—never spaces or underscores.

For example, for a Java concept:

```bash
mkdir -p knowledge/programming/java
```

*(On Windows PowerShell: `New-Item -ItemType Directory -Force -Path knowledge/programming/java`)*

Your path should look like:

```text
knowledge/
  programming/
    java/
      classes-and-objects.md
```

### Category Paths Reference

- `knowledge/programming/<language-or-topic>/`
- `knowledge/web-development/<technology>/`
- `knowledge/artificial-intelligence/<topic>/`
- `knowledge/cloud-devops/<topic>/`
- `knowledge/cybersecurity/<topic>/`
- `knowledge/computer-science/<topic>/`
- `knowledge/open-source/<topic>/`
- `knowledge/emerging-technologies/<topic>/`

If no category fits, open a **Category proposal** issue before creating a new top-level folder.

---

## Step 8: Create Your Markdown File

Save your article inside the topic folder using a descriptive, hyphenated lowercase filename:

Example: `knowledge/programming/java/classes-and-objects.md`

If you are creating a multi-file entry with metadata (see [docs/CONTENT_MODEL.md](docs/CONTENT_MODEL.md)), place `README.md` and `metadata.yml` inside a dedicated subfolder (e.g., `knowledge/programming/java/classes-and-objects/README.md`).

---

## Step 9: Follow a Knowledge Template

Copy the most relevant template from [`/templates`](templates/) and fill it in with original, accurate content:

- [`templates/concept-template.md`](templates/concept-template.md) — Core programming or CS concepts
- [`templates/tutorial-template.md`](templates/tutorial-template.md) — Step-by-step practical guides
- [`templates/tool-template.md`](templates/tool-template.md) — AI tools & developer utilities
- [`templates/technology-template.md`](templates/technology-template.md) — Frameworks, platforms, & emerging tech
- [`templates/project-template.md`](templates/project-template.md) — Open-source project profiles

A strong knowledge entry includes:

- **Title & concise summary**
- **Prerequisites** (what the reader should know first)
- **Core concepts & clear explanation** in your own words
- **Working, tested code examples** (where applicable)
- **Practical use cases, common mistakes, and best practices**
- **Verified references** (official docs, standards, or upstream repos)
- **Metadata** (`Audience`, `Version/context`, and `Last checked: YYYY-MM-DD`)

---

## Step 10: Validate Your Contribution Locally

Before committing, run the repository's actual validation checks so your PR passes CI cleanly:

### 1. Content & Schema Validation (Python)

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_content.py
```

### 2. Markdown Linting (Node.js)

```bash
npx markdownlint-cli2 "**/*.md"
```

Fix any formatting or schema errors reported before pushing.

---

## Step 11: Commit and Push

Stage your changes, commit with a clear message, and push your branch to your fork:

```bash
git add .
git commit -m "docs: add Java classes and objects"
git push origin docs/java-classes
```

### Suggested Commit Prefixes

- `docs:` knowledge articles or documentation
- `content:` new or updated knowledge entry
- `feat:` new repository feature or script
- `fix:` bug or typo fix
- `test:` tests or validation updates
- `ci:` GitHub Actions or automation
- `chore:` maintenance

---

## Step 12: Open a Pull Request

1. Go to your fork on GitHub—you will see a **Compare & pull request** banner. Click it.
2. Confirm the **base repository** is `abhiram274/Unlimited-Bubbles` (`main` branch) and the **head repository** is your fork (`docs/java-classes`).
3. Fill out the Pull Request template clearly, describing what you added.
4. Link the issue in the description using:

   ```markdown
   Closes #123
   ```

5. Click **Create pull request**.

---

## Step 13: Review and Merge

1. **Automated checks:** GitHub Actions automatically run Markdown lint (`markdown-check.yml`) and content validation (`validate-content.yml`).
2. **Maintainer review:** A maintainer reviews your entry for accuracy, clarity, originality, and sourcing.
3. **Revisions:** If changes are requested, push new commits to the same branch—your PR updates automatically.
4. **Approval & merge:** Once approved and all checks pass, a maintainer will merge your PR.

---

## Complete End-to-End Example

Suppose you claim **Issue #12: Add Java Classes and Objects**:

```bash
# 1. Clone your fork and enter the repo
git clone https://github.com/YOUR_USERNAME/Unlimited-Bubbles.git
cd Unlimited-Bubbles

# 2. Create a branch
git checkout -b docs/java-classes

# 3. Create the folder (if it doesn't exist) and copy the concept template
mkdir -p knowledge/programming/java
cp templates/concept-template.md knowledge/programming/java/classes-and-objects.md

# 4. Edit knowledge/programming/java/classes-and-objects.md in VS Code
#    (Write clear explanations, working Java examples, and official Oracle/Java doc links)

# 5. Run local checks
python -m pip install -r requirements-dev.txt
python scripts/validate_content.py
npx markdownlint-cli2 "**/*.md"

# 6. Commit and push
git add knowledge/programming/java/classes-and-objects.md
git commit -m "docs: add Java classes and objects"
git push origin docs/java-classes
```

Then open a Pull Request on GitHub with `Closes #12` in the description!

---

## Quality & Community Rules

- **Original work:** Write explanations in your own words. Do not copy copyrighted articles.
- **No fabricated references:** Only link real, accessible, authoritative sources.
- **Tested examples:** Ensure code snippets are accurate and runnable.
- **No spam or promotion:** Avoid advertising, affiliate links, or unsupported superlatives.
- **Respectful collaboration:** Follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) at all times.

Thank you for contributing to **Unlimited Bubbles**!
