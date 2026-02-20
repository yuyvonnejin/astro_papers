---
name: read-paper
description: Read and summarize an academic paper PDF using chunked reading with incremental notes. Produces a structured summary in papers/summaries/.
argument-hint: "<filename.pdf>"
---

Read and summarize an academic paper using chunked reading with incremental notes.

Paper: $ARGUMENTS (filename in the papers/ directory, e.g. "Juliet_RV_2019.pdf")

Follow this process exactly:

## Phase 1 - Orientation

1. Read the PDF at `papers/$ARGUMENTS` pages 1-3 to get abstract, intro, and section structure.
2. Determine total page count and plan chunks of up to 15 pages each.
3. Create the summary file at `papers/summaries/<name>.md` (strip .pdf, keep rest of filename) with a header and metadata placeholder.

## Phase 2 - Chunked Deep Read

For each chunk (pages 4-18, 19-33, etc. up to the end):

1. Read the chunk using the Read tool with the `pages` parameter.
2. After reading each chunk, APPEND incremental notes to the summary file. Write concise bullet-point notes covering:
   - Key concepts and definitions introduced
   - Methods and techniques described
   - Results and data presented
   - Notable equations (describe in words)
   - Figures and tables (describe what they show based on captions and surrounding text)

Important: Write notes to the file AFTER EACH CHUNK before reading the next one. This is the "external memory" strategy -- do not try to hold everything in context.

## Phase 3 - Synthesis

After all chunks are processed:

1. Read back the incremental notes from the summary file.
2. Rewrite the summary file with this final structure:

```markdown
# <Paper Title>

**Authors**: ...
**Year**: ...
**Journal/Source**: ...
**Pages**: (total page count)
**PDF**: papers/<filename>

## What This Paper Does

(2-3 sentence core contribution)

## Key Methods and Techniques

(Bulleted list of methods, with brief explanation of each)

## Main Results

(Bulleted list of key findings)

## Key Equations and Formulas

(Describe the most important equations in plain language)

## Limitations and Caveats

(What the paper acknowledges or what you notice)

## Connections to Other Work

(References to other papers in our collection, if relevant)

## Open Questions / Future Work

(What remains unresolved)

## Relevance to RV/Transit Research

(How this paper connects to radial velocity and transit methods)

## Detailed Section Notes

(Keep the chunked notes here as an appendix for later Q&A reference)
```

3. After writing the summary, report: paper title, page count, number of chunks processed, and a 2-sentence takeaway.
