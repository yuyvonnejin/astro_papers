---
name: lit-review
description: Generate a thematic literature review synthesizing findings across multiple papers in the collection.
argument-hint: "<topic>"
---

Generate a thematic literature review across papers in the collection.

Topic: $ARGUMENTS (e.g. "radial velocity noise models", "transit detection pipelines", "Gaussian processes in exoplanet detection")

Follow this process:

## Step 1 - Inventory

List all summary files in `papers/summaries/`. Also list all PDFs in `papers/` that do NOT have summaries yet.

## Step 2 - Relevance Filtering

From the existing summaries, read each one and assess relevance to the topic "$ARGUMENTS". Score as:
- **High**: Directly addresses the topic
- **Medium**: Covers related methods or adjacent findings
- **Low**: Not relevant

For unprocessed PDFs, read pages 1-2 (abstract) to assess relevance.

## Step 3 - Synthesis

Write a literature review to `papers/summaries/lit_review_<topic_slug>.md` with this structure:

```markdown
# Literature Review: <Topic>

**Generated**: <date>
**Papers reviewed**: (count)

## Overview

(1 paragraph framing the topic and why it matters)

## Key Themes

### Theme 1: ...
(Which papers address this, what they find, how they agree/disagree)

### Theme 2: ...
(Continue for each major theme)

## Evolution of Methods

(How techniques have progressed across papers, chronologically if possible)

## Current State of the Art

(What the most recent papers say the best approach is)

## Gaps and Open Questions

(What is NOT covered by papers in our collection; what conflicts remain unresolved)

## Recommended Reading Order

(For someone new to this topic, which papers to read in what order and why)

## Papers Reviewed

(Table: filename | title | year | relevance)

## Papers Not Yet Processed

(List of PDFs that may be relevant but have no summary yet)
```

Keep each section concise. Prioritize actionable insight over exhaustive coverage.
