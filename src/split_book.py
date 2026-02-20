"""
Split QuantMethodsAnalysis.pdf into per-chapter markdown files.

Each chapter is extracted as text from the PDF and saved to chapters/.
Chapters are identified by known page boundaries from the table of contents.
"""

import logging
import os
import sys

import fitz  # PyMuPDF

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_PATH = os.path.join(BASE_DIR, "QuantMethodsAnalysis.pdf")
CHAPTERS_DIR = os.path.join(BASE_DIR, "chapters")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Chapter definitions: (chapter_number, title, start_page, end_page)
# end_page is inclusive. Page numbers are 1-indexed (matching the PDF viewer).
PARTS = [
    {
        "part": 1,
        "title": "Background Material",
        "part_page": 14,
        "chapters": [
            (1, "Introduction", 16, 26),
            (2, "Time Series", 27, 49),
            (3, "Factor Models", 50, 64),
            (4, "Kalman Filtering", 65, 83),
        ],
    },
    {
        "part": 2,
        "title": "Statistical Arbitrage Pairs",
        "part_page": 84,
        "chapters": [
            (5, "Overview", 86, 97),
            (6, "Pairs Selection in Equity Markets", 98, 116),
            (7, "Testing for Tradability", 117, 130),
            (8, "Trading Design", 131, 149),
        ],
    },
    {
        "part": 3,
        "title": "Risk Arbitrage Pairs",
        "part_page": 150,
        "chapters": [
            (9, "Risk Arbitrage Mechanics", 152, 163),
            (10, "Trade Execution", 164, 183),
            (11, "The Market Implied Merger Probability", 184, 201),
            (12, "Filtering Techniques for Risk Arbitrage", 202, 223),
        ],
    },
]

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

os.makedirs(LOG_DIR, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(LOG_DIR, "split_book.log"), encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)


def extract_pages(doc, start_page: int, end_page: int) -> str:
    """Extract text from a range of pages (1-indexed, inclusive)."""
    text_parts = []
    for page_num in range(start_page - 1, end_page):  # convert to 0-indexed
        page = doc[page_num]
        text_parts.append(page.get_text())
    return "\n".join(text_parts)


def clean_text(text: str) -> str:
    """Basic cleanup of extracted PDF text."""
    lines = text.split("\n")
    cleaned = []
    for line in lines:
        stripped = line.rstrip()
        cleaned.append(stripped)
    # Remove excessive blank lines (keep max 2 consecutive)
    result = []
    blank_count = 0
    for line in cleaned:
        if not line.strip():
            blank_count += 1
            if blank_count <= 2:
                result.append("")
        else:
            blank_count = 0
            result.append(line)
    return "\n".join(result).strip()


def main():
    os.makedirs(CHAPTERS_DIR, exist_ok=True)

    if not os.path.exists(PDF_PATH):
        logger.error("PDF not found at %s", PDF_PATH)
        sys.exit(1)

    logger.info("Opening PDF: %s", PDF_PATH)
    doc = fitz.open(PDF_PATH)
    logger.info("Total pages: %d", doc.page_count)

    for part in PARTS:
        part_num = part["part"]
        part_title = part["title"]
        logger.info("Processing Part %d: %s", part_num, part_title)

        for ch_num, ch_title, start, end in part["chapters"]:
            logger.info(
                "  Chapter %d: %s (pages %d-%d)", ch_num, ch_title, start, end
            )
            raw_text = extract_pages(doc, start, end)
            text = clean_text(raw_text)

            # Build markdown
            md_content = (
                f"# Chapter {ch_num}: {ch_title}\n\n"
                f"**Part {part_num}: {part_title}**\n\n"
                f"*Pages {start}-{end}*\n\n"
                f"---\n\n"
                f"{text}\n"
            )

            filename = f"ch{ch_num:02d}_{ch_title.lower().replace(' ', '_').replace(',', '')}.md"
            filepath = os.path.join(CHAPTERS_DIR, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(md_content)
            logger.info("    Wrote %s (%d chars)", filename, len(md_content))

    doc.close()
    logger.info("Done. All chapters extracted to %s", CHAPTERS_DIR)


if __name__ == "__main__":
    main()
