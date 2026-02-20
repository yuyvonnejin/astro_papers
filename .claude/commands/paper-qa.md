---
name: paper-qa
description: Answer questions about a specific paper using its summary and targeted page reads from the PDF.
argument-hint: "<filename.pdf> <question>"
---

Answer a question about a specific paper using its summary and targeted page reads.

Input: $ARGUMENTS
Format: "<filename> <question>" -- e.g. "Juliet_RV_2019.pdf How does juliet handle correlated noise in RV data?"

Follow this process:

## Step 1 - Parse Input

Extract the filename (first argument, ends in .pdf) and the question (everything after).

## Step 2 - Check for Existing Summary

Look for a summary file at `papers/summaries/<name>.md` (filename without .pdf extension).

- If the summary exists, read it first. This gives you context about the paper's structure and content.
- If no summary exists, tell the user: "No summary found for this paper. Run `/project:read-paper <filename>` first for best results. I will try to answer from the raw PDF."

## Step 3 - Targeted Reading

Based on the question and summary content, identify which pages of the PDF are most likely to contain the answer. Read only those pages (up to 15 pages max) from `papers/<filename>`.

If no summary exists, read pages 1-3 for orientation, then read the section most likely to be relevant based on the table of contents.

## Step 4 - Answer

Provide a clear, concise answer that:
- Directly addresses the question
- Cites specific sections/pages (e.g. "Section 3.2, p.12")
- Quotes key passages when helpful
- Notes any caveats or nuance
- Suggests follow-up questions if the topic goes deeper

Keep the answer focused -- this is meant for mobile reading. Use bullet points over long paragraphs.
