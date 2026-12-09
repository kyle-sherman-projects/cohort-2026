# Meta-Analysis Automation

**ISEA Hackweek 2026 — Team Project**

Automating the meta-analysis of distributed research reports, with a focus on ESSA-aligned K-12 edtech efficacy studies. Stakeholder: Instructure / LearnPlatform.

## Team

- **Amanda Cadran** — Project management, corpus curation
- **Annia Yoshizumi** — Data analysis, integration
- **Oluwaseun Farotimi** — Methods, extraction schema, synthesis
- **Kyle Sherman** — Engineering, pipeline architecture

## Project goal

Build an LLM-based extraction pipeline that pulls structured study characteristics from ESSA-aligned efficacy reports, then validate extraction accuracy against a hand-coded gold standard. See `docs/hackweek_preread.md` for full context (link forthcoming).

## Quickstart

```powershell
# Clone (if you haven't already)
git clone https://github.com/ISEA-Repositories/cohort-2026.git
cd cohort-2026

# Navigate to project
cd projects\meta-analysis-automation

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Set up API key (copy template and fill in)
copy .env.example .env
# Edit .env to add your ANTHROPIC_API_KEY

# Verify setup
python -c "from src import extraction; print('Setup OK')"
```

On macOS/Linux, swap the activation line for `source .venv/bin/activate` and `copy` for `cp`.

## Directory structure

```
meta-analysis-automation/
├── README.md              # You are here
├── .gitignore
├── .env.example           # Template for API keys (real .env is gitignored)
├── requirements.txt
├── data/
│   ├── raw/              # Source PDFs — GITIGNORED, share via Drive
│   ├── processed/        # Extracted text from PDFs — gitignored
│   └── gold/             # Hand-coded gold standard CSV — committed
├── notebooks/
│   ├── 01_corpus_exploration.ipynb
│   ├── 02_extraction_pipeline.ipynb
│   └── 03_validation.ipynb
├── src/
│   ├── __init__.py
│   ├── extraction.py     # LLM extraction logic
│   ├── validation.py     # Accuracy metrics vs gold standard
│   └── synthesis.py      # Forest plot, pooled effect size
├── prompts/
│   └── extraction_v1.txt # Versioned prompts as plain text
└── tests/
    ├── __init__.py
    └── test_extraction.py
```

## Workflow conventions

- **Branches.** Work on feature branches off `meta-analysis-automation`, not on `main`. Name them `team-name/short-description` (e.g., `oluwaseun/extraction-schema`).
- **Prompts.** Store prompts as plain text files in `prompts/`, versioned by filename (`extraction_v1.txt`, `extraction_v2.txt`). Don't bury them in Python strings.
- **Data.** Raw PDFs do not get committed. Gold-standard hand-coded CSVs do. If unsure, ask before `git add`.
- **Notebooks.** Clear all outputs before committing (`Cell → All Output → Clear` in Jupyter, or use `nbstripout`). Notebook diffs are unreadable otherwise.
- **Commits.** Imperative mood, concise: "Add extraction prompt v1" not "Added the first extraction prompt that I wrote."

## For Oluwaseun (git crash course)

If you're using GitHub Desktop:
1. Pull from the remote before starting work each session
2. Make changes
3. Write a commit message describing what you did
4. Commit to your branch
5. Push to origin

If anything looks unfamiliar or you get a merge conflict, ping Kyle on Slack rather than guessing — merge conflicts are easier to fix together than to undo alone.

## Stakeholder context

Instructure's 2026 Evidence Report found that only 40% of edtech tools have identifiable ESSA-aligned evidence, and LearnPlatform synthesizes that evidence manually. Our pipeline targets that synthesis workflow.

Day-one questions for the stakeholders (do not assume answers):
1. Which reports do they want us to work with? Public LearnPlatform library, or a private corpus?
2. What extraction schema do they use internally? Can they share it?
3. What does success look like — tool, paper, demo, or all three?
4. Any privacy/IP constraints on the corpus?
5. Has anyone at LearnPlatform already attempted this internally?
