# Workspace Code Agent with M365 Copilot

A comprehensive guide to implementing workspace code agents using M365 Copilot with manual orchestration workflows.

## Table of Contents
- [Overview](#overview)
- [Manual Orchestration Workflow](#manual-orchestration-workflow)
- [Project Plan Template](#project-plan-template)
- [Delta Refactoring Approach](#delta-refactoring-approach)
- [VS Code Copilot Techniques](#vs-code-copilot-techniques)
- [Repo API Map](#repo-api-map)
- [Best Practices](#best-practices)

---

## Overview

### The Core Concept

When working with **M365 Copilot** (without a full repo-aware coding agent), use **manual orchestration**:

**You provide:** Structure + Context + Checkpoints
**Copilot provides:** Draft outputs in small, verifiable chunks

### Key Constraint

Copilot won't reliably maintain a multi-file mental model unless you **feed it back** the right slices each turn.

### Solution

Convert the missing "agent memory + repo traversal" into a **human-controlled context window**.

---

## Manual Orchestration Workflow

### The Tightened Workflow

| Step | Your Action | Copilot's Role | Verification |
|------|-------------|----------------|--------------|
| **1. Project Plan** | Write Project Plan in Markdown | - | Single source of truth |
| **2. Execution Plan** | Request detailed plan | Generate milestones → tasks → files | Review and approve |
| **3. Paced Development** | Work one module at a time | Output full file contents + commands | Verify each piece |
| **4. Local Execution** | Run tests / lint / demo | - | Paste back errors/diffs |
| **5. Delta Refactoring** | Request specific changes | Provide patch-style diffs | Review changes |

### Step 1: Write Project Plan (Markdown)

Your plan should include:
- Scope and objectives
- Folder tree structure
- Interfaces and contracts
- Coding standards
- Test plan
- Definition of done

**Contract-first approach:**
- CLI arguments
- Input/output schemas
- File responsibilities

### Step 2: Copilot Generates Execution Plan

Force structure:
- Milestones
- Tasks
- Files touched
- Acceptance checks

### Step 3: Pace Section-by-Section

**For each module, request:**
- Files list + **full file contents** (not fragments)
- How to run (commands)
- Expected output (golden examples)

### Step 4: You Execute Locally

**You are the "runner":**
- Run tests
- Run linters
- Execute minimal demo
- Paste back errors or diffs

### Step 5: Delta Refactoring

**"No big bang" approach:**
- Each change preserves behavior OR explicitly updates golden outputs
- Require patch-style diffs or "rewrite full file" outputs

---

## Project Plan Template

### Making Copilot Operate Like a Compiler

Your Markdown plan should include **machine-like contracts**:

#### A. File Manifest (Authoritative)

```markdown
## Files
- src/config.py: loads env + CLI defaults
- src/io.py: read/write jsonl, csv
- src/analyze.py: core logic
- src/cli.py: argparse entry
- tests/test_smoke.py: smoke tests
```

#### B. Interfaces (Function Signatures + I/O Schema)

```markdown
## Core Interfaces
analyze(transcript_text: str) -> dict  # must match analysis_template.json
```

#### C. Golden Run Specification

```markdown
## Golden Run
Command:
python -m src.cli --input data/sample.txt --out out/sample.json

Expected:
- exit code 0
- out/sample.json conforms to schema
```

### Complete Project Plan Template

```markdown
# Project: [Name]

## Goal
Build a small CLI tool that [does X]. Primary objective: correctness + reproducibility.

## Non-goals
- No UI
- No cloud dependencies
- No auto-execution of commands by Copilot

## Environment
- OS: Windows 11
- Python: 3.11+
- Execution: local terminal only

## Folder Structure (Authoritative)
- src/
- data/
- out/
- tests/
- docs/

## Files (Authoritative Manifest)
- src/cli.py: argparse entrypoint
- src/analyze.py: core logic
- src/io.py: file read/write utilities
- src/schema.py: output schema (Pydantic or JSON schema)
- tests/test_smoke.py: smoke test for CLI
- requirements.txt

## CLI Contract
Command:
python -m src.cli --input <path> --out <path> [--format json|jsonl] [--verbose]

Arguments:
- --input: required, txt file
- --out: required, output file
- --format: default json
- --verbose: default false

Exit codes:
- 0 success
- 2 invalid args
- 3 runtime failure

## Output Contract
Output must conform to this schema:
[Paste analysis_template.json or schema here]

## Logging & Errors
- Use standard logging module
- Errors must be actionable (file path, reason)

## Milestones
1) Bootstrap scaffolding + hello CLI
2) Implement analyze() with stub output
3) Implement schema validation
4) Add tests + golden run
5) Refactor pass (delta-based)

## Golden Run
Command:
python -m src.cli --input data/sample.txt --out out/sample.json

Expected:
- Creates out/sample.json
- Valid schema
- Test `pytest -q` passes

## Coding Conventions
- Type hints on public functions
- No global state except constants
- Keep functions small (<= ~40 lines)

## Change Control (Delta Method)
Every change must specify:
- Files touched
- Behavior preserved vs behavior changed
- How to verify
```

### Copilot Prompt Templates

**Prompt 1 (Planning):**
```
Read PROJECT_PLAN.md. Produce:
(1) Step-by-step execution plan with checkpoints
(2) Exact file creation order
(3) Initial Windows command sequence to scaffold the repo
```

**Prompt 2 (Module Coding):**
```
Implement Milestone 1 only. Output full contents for each file you create/update.
Do not include any other milestones. Include commands to run and expected console output.
```

**Prompt 3 (Delta Refactor):**
```
Refactor goal: [X]. Provide patch-style diffs for each file.
Confirm golden run unchanged. If changed, update golden run spec.
```

### Bootstrap Scripts

Ask Copilot to emit Windows commands:
```bash
# Scaffolding
mkdir src data out tests docs

# Virtual environment
python -m venv .venv
.venv\Scripts\activate

# Dependencies
pip install -r requirements.txt

# Testing
pytest -q
```

**Your role:** Run them, paste back console output.

---

## Delta Refactoring Approach

### Why Delta-Driven Refactoring?

Copilot won't track the whole repo → refactoring must be **diff-driven**.

### Three Core Rules

**Rule 1: One Refactor Goal Per Iteration**

Examples:
- "Extract parsing into io.py"
- "Replace ad-hoc dict with Pydantic model"
- "Add logging + structured errors"

**Rule 2: Every Refactor Iteration Includes**

- Updated file manifest (if changed)
- Updated golden run (if changed)
- "What stayed the same" checklist

**Rule 3: Ask for Patch Format**

Even if you can't apply patches automatically, it forces discipline:
- "Before/After"
- Exact lines changed
- No accidental rewrites

### Strengths & Weaknesses

**Good at:**
- Deterministic pipelines (ETL, transcript analysis, dashboards)
- Small modular repos
- "Your-run / copilot-draft" loops
- Compliance-friendly separation (Copilot never executes)

**Weak at:**
- Large-scale repo migrations
- Cross-file reasoning without you feeding context
- Debugging without logs/tests (add them early)

---

## VS Code Copilot Techniques

### Forcing Delta-Style Changes

Copilot tends to rewrite whole files. You must **force the interaction shape**.

### Technique 1: Use Inline Copilot Edits

**For small deltas:**
- Highlight exact block or function
- Trigger Copilot inline ("Edit/Rewrite" on selection)
- Prompt: **"Modify only this function. Keep signature and behavior. Minimal diff."**

**Why it works:** Context is constrained to selection.

### Technique 2: Demand Unified Diff in Chat

**Prompt template:**
```
Produce a **unified diff patch** only (git-style).
Constraints: change **only** `[file path]`. Keep everything else identical.
Goal: `[one specific change]`.
After the diff, list: (1) why each hunk is needed, (2) how to test.
```

**If it outputs full file anyway:**
```
Stop. Re-emit as unified diff patch only. No full file.
```

### Technique 3: Surgical Context

Copilot rewrites when request is broad. **Make it narrow:**
- One file
- One function
- One objective
- One acceptance test

**Bad:** "Refactor this module."
**Good:** "In `src/io.py`, extract `parse_date()` helper; no other behavioral changes; tests must pass."

### Practical Workflow (Delta-First)

#### Step A: Generate Real Diff Locally

```bash
# If using git
git diff

# Or use VS Code built-in diff view
```

Then paste diff + instruction:
```
Here is the current diff I'm aiming for. Improve it, but keep the diff minimal.
```

#### Step B: Force "Scope Lock"

Always include:
- **Files allowed to change:** (list them)
- **Forbidden edits:** "do not rename variables / reformat / reorder imports"
- **Success criteria:** "pytest -q passes", "CLI output unchanged"

### Best Prompt Patterns

| Pattern | Prompt | Effect |
|---------|--------|--------|
| **Patch Only** | "Output **only** a unified diff. No explanations unless I ask." | Minimal changes |
| **Edit Budget** | "You may change at most **20 lines**. If you need more, explain why." | Prevents bloat |
| **No Formatting Drift** | "Do not change whitespace, formatting, import order, or comments unless required." | Clean diffs |
| **Keep API Stable** | "Do not change public function signatures. Keep output schema identical." | Backwards compatible |

### VS Code Tips

**1. Use Git Locally**

Even without remote:
- `git diff` for delta review
- Easy revert
- Clean patch application

**2. Source Control Panel as Delta Dashboard**

1. Make one change request with Copilot
2. Inspect exact diff in Source Control
3. If diff too big, undo and re-prompt with stricter constraints

**3. Use VS Code Built-in Features**

Let Copilot handle logic changes; let VS Code handle mechanical changes:
- Search + replace
- Rename symbol

This keeps diffs clean.

---

## Repo API Map

### The Concept

A **manually maintained repo memory**: compact, structured "header file" for the whole project.

### Why It Works

Copilot struggles when it doesn't know:
- What functions exist
- Where they live
- What the I/O contracts are
- What depends on what

**Repo API Map provides:**
- Interfaces (signatures + types + invariants)
- File responsibilities
- Dependency graph
- Examples / golden runs

### When It Helps Most

**Best for:**
- Design and refactor planning
- API consistency
- Writing new modules that integrate cleanly

**Not a substitute for:**
- Debugging subtle behavior (still need actual code/error logs)

### Format: Structured, Not Prose

Create `REPO_API_MAP.md` or `interfaces.md` and keep it brutally consistent.

#### 1) File Index

```markdown
# Repo API Map

## File Index
- src/cli.py — CLI entry, arg parsing, calls pipeline.run()
- src/pipeline.py — orchestration; no business logic
- src/io.py — read/write, path validation
- src/analyze.py — core transcript analysis → JSON output
- src/schema.py — Pydantic models / schema validation
- src/logging_.py — logging config
```

#### 2) Function Inventory Per File

**The money section** - use a table for parsing:

```markdown
## src/analyze.py
| Function | Signature | Input | Output | Purpose | Side Effects | Raises | Called By |
|----------|-----------|-------|--------|---------|--------------|--------|-----------|
| analyze_transcript | (text: str, meta: Meta) -> AnalysisResult | raw transcript | structured result | main extraction logic | none | ValueError | pipeline.run |
| score_intensity | (signals: dict[str,str]) -> int | tags | 0-3 | intensity score | none | - | analyze_transcript |
```

#### 3) Data Contracts / Schemas

```markdown
## Data Contracts

### AnalysisResult (JSON)
- meta: {company: str, ticker: str, quarter: str, date: str, call_quality: "normal"|"abnormal"}
- earnings_results: {...}
- guidance: {...}

Invariants:
- evidence fields must quote exact phrases from transcript
- enum fields must be one of the allowed values
```

#### 4) Dependency Edges

```markdown
## Dependency Graph (Allowed Imports)
cli -> pipeline -> (io, analyze, schema, logging_)
analyze must not import cli
io must not import analyze
```

#### 5) Golden Runs

```markdown
## Golden Runs
python -m src.cli --input data/sample.txt --out out/sample.json
Expect: schema valid, exit code 0
```

### How to Use with Copilot Chat

**A) Adding New Feature Across Files**
```
Using REPO_API_MAP.md only, propose the minimal changes needed to add `[feature]`.
Output: (1) files to change, (2) new/changed function signatures, (3) call flow, (4) acceptance tests.
```

**B) Request Delta Plan Without Code**
```
Based on the current interfaces, give a step-by-step refactor plan to achieve `[goal]` with **no behavior change**.
For each step: "change summary", "functions affected", "risk", "how to verify".
```

**C) Request Code (Constrained)**
```
Implement only `src/pipeline.py:run()` according to the interfaces.
Output full file content for pipeline.py only. Do not modify any other signatures.
```

### Make It Resilient

**At the top:**
```markdown
Last updated: 2025-12-22
Source of truth: actual code; this map must match code or be updated immediately.
```

**Rule for yourself:**
- Any time you change a function signature, update the map in the same commit/change

### Generation Workflow

**Can Copilot generate this?** Yes!

1. Paste a single file (or a few) into Copilot Chat
2. Ask it to extract signatures + responsibilities into the map format
3. You maintain it going forward

If compliance prevents pasting code, author the map manually and let Copilot help refine consistency.

### Split Into Two Files (Recommended)

- `REPO_API_MAP.md` — Stable interfaces/contracts (rarely change)
- `WORK_LOG.md` — Active tasks, deltas, TODOs (changes daily)

This prevents Copilot from mixing "plans" with "truth."

---

## Best Practices

### Development Workflow

```bash
# 1. Create project plan
# Write PROJECT_PLAN.md with all contracts

# 2. Generate execution plan with Copilot
# Request step-by-step plan

# 3. Bootstrap project
mkdir src data out tests
python -m venv .venv
.venv\Scripts\activate

# 4. Implement milestone by milestone
# Work one module at a time
# Verify each piece before moving on

# 5. Maintain Repo API Map
# Update after any interface changes

# 6. Use delta refactoring
# Make small, focused changes
# Verify golden runs still pass
```

### Copilot Constraints

**Reality check:**
- It won't reliably understand repo-wide consequences unless you provide context
- It may over-edit unless you constrain scope
- Unified diff prompting is the most reliable lever

### When to Use This Approach

**Ideal scenarios:**
- Small to medium projects (< 50 files)
- Deterministic pipelines
- Compliance requirements (Copilot can't execute code)
- Teams without full coding agents

**Not ideal for:**
- Large monolithic codebases
- Projects requiring extensive cross-file reasoning
- Rapid prototyping where precision matters less

### Key Success Factors

1. **Maintain discipline:** Keep PROJECT_PLAN.md and REPO_API_MAP.md updated
2. **Work incrementally:** One module, one function, one change at a time
3. **Verify constantly:** Run tests after every change
4. **Use version control:** Even locally, git is invaluable
5. **Constrain scope:** Force Copilot into narrow, specific tasks

---

## Quick Reference

### Essential Templates

**PROJECT_PLAN.md sections:**
- Goal and non-goals
- Environment
- File manifest
- CLI contract
- Golden run
- Coding conventions
- Milestones

**REPO_API_MAP.md sections:**
- File index
- Function inventory
- Data contracts
- Dependency graph
- Golden runs

### Key Copilot Prompts

```
# Planning
Read PROJECT_PLAN.md. Produce step-by-step plan with checkpoints.

# Implementation
Implement [milestone] only. Output full file contents. Include commands and expected output.

# Delta refactoring
Refactor: [goal]. Provide patch-style diffs. Confirm golden run unchanged.

# Unified diff
Produce unified diff patch only (git-style). Change only [file]. Keep everything else identical.

# Constrained implementation
Implement only [function] according to interfaces. Do not modify other signatures.
```

### Command Sequences

```bash
# Bootstrap
mkdir src data out tests docs
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Verify
pytest -q
python -m src.cli --help

# Golden run
python -m src.cli --input data/sample.txt --out out/sample.json

# Delta review
git diff
```

---

## Summary

Manual orchestration with M365 Copilot works by:
1. **You maintain** structure (PROJECT_PLAN, REPO_API_MAP)
2. **Copilot generates** code in small, verifiable chunks
3. **You verify** each piece before moving forward
4. **Delta approach** keeps changes minimal and reviewable

This approach trades agent autonomy for human control, making it ideal for compliance-sensitive environments while still benefiting from AI assistance.
