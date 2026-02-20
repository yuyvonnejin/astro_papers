# Paper Co-Reading System Design

## Goal

Streamline the process of reading, summarizing, and discussing academic papers
(focused on Radial Velocity and Transit exoplanet research) through Claude Code
custom commands. Works from both CLI and Claude mobile app.

## Architecture

### Directory Structure

```
papers/
  *.pdf                  # Raw paper PDFs
  summaries/
    <paper_name>.md      # Per-paper structured summaries
  index.md               # Master index of all papers + status
```

### Custom Commands (`.claude/commands/`)

| Command | Slash Usage | Purpose |
|---------|------------|---------|
| `read-paper.md` | `/project:read-paper <filename>` | Ingest a PDF, produce structured summary |
| `paper-qa.md` | `/project:paper-qa <filename> <question>` | Q&A targeting specific paper sections |
| `lit-review.md` | `/project:lit-review <topic>` | Cross-paper thematic literature review |
| `compare-papers.md` | `/project:compare-papers <file1> <file2>` | Side-by-side comparison of methods/findings |
| `paper-index.md` | `/project:paper-index` | Show all papers, summaries, reading status |

### Token Management Strategy

**Problem**: Academic PDFs are 10-60+ pages. Claude's context window cannot hold
an entire large paper at once, and reading all pages in one shot risks losing
detail in the middle.

**Solution -- Chunked reading with incremental notes**:

1. **Phase 1 - Orientation (pages 1-3)**: Read abstract, introduction, and
   table of contents/section headers. Identify paper structure and plan chunks.

2. **Phase 2 - Chunked deep read (15-page blocks)**: Read remaining sections
   in 15-page chunks. After each chunk, write incremental bullet-point notes
   to the summary file. This means each chunk is processed with full attention
   before moving to the next.

3. **Phase 3 - Synthesis**: After all chunks are processed, read back the
   incremental notes and write the final consolidated summary with:
   - Paper metadata (authors, year, journal)
   - Core contribution / what this paper does
   - Key methods and techniques
   - Main results and findings
   - Limitations and caveats
   - Key equations or formulas (described, not just cited)
   - Connections to other papers in our collection
   - Open questions / future work
   - Relevance to RV and Transit research

**Why this works**: Each chunk gets full attention. The incremental notes file
acts as "external memory" between chunks, so nothing is lost to context
compression. The final synthesis reads only the notes, not the raw PDF again.

### For Q&A (paper-qa)

1. First check if summary exists in `papers/summaries/`
2. If yes, read the summary to identify which pages are relevant
3. Read only the targeted pages (5-10 pages max) from the PDF
4. Answer with citations to specific sections/pages

This avoids re-reading the entire paper for each question.

### For Literature Review (lit-review)

1. Read all existing summaries in `papers/summaries/`
2. Filter to papers relevant to the requested topic
3. Synthesize across papers: agreements, disagreements, evolution of methods
4. Identify gaps in the collection

## Additional Features

- **Method catalog**: Each summary includes a "Methods" section that can be
  cross-referenced across papers
- **Reading progress**: The index tracks which papers have full summaries,
  partial notes, or are unread
- **Key terms glossary**: As domain terms come up repeatedly, they accumulate
  in summaries for reference

## Limitations and Mitigations

| Limitation | Mitigation |
|-----------|-----------|
| Figures/plots in PDFs are not extractable as text | Note figure descriptions from captions; user can reference specific figures by number |
| Very long papers (60+ pages) need many chunks | Chunk size is configurable; notes file prevents information loss |
| Mathematical notation may garble in PDF extraction | Describe equations in words alongside any extracted notation |
| Mobile app has smaller screen | Summaries use concise bullet format, not long prose |
