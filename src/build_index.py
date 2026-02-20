"""
Build index.md from chapter markdown files.

Scans each chapter file for all-caps section headers and produces
a structured index with chapter and subsection titles, along with
line numbers for easy navigation.
"""

import logging
import os
import re
import sys

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(BASE_DIR, "chapters")
INDEX_PATH = os.path.join(CHAPTERS_DIR, "index.md")
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Part titles that repeat as page headers -- these are not section headings
PAGE_HEADERS = {
    "BACKGROUND MATERIAL",
    "STATISTICAL ARBITRAGE PAIRS",
    "RISK ARBITRAGE PAIRS",
}

# Patterns to skip
SKIP_PATTERNS = [
    re.compile(r"^CHAPTER\s*\d+$"),       # e.g. CHAPTER1, CHAPTER 5
    re.compile(r"^FIGURE\s+\d+"),          # e.g. FIGURE 1.1
    re.compile(r"^TABLE\s+\d+"),           # e.g. TABLE 3.1
    re.compile(r"^EQUATION\s+\d+"),        # e.g. EQUATION 2.1
    re.compile(r"^CONTENTS$"),
    re.compile(r"^[A-Z]{1,4}$"),           # very short abbreviations (CAPM, APT)
    re.compile(r"^INDEX$"),
    re.compile(r".*\d+$"),                 # lines ending in numbers (page refs, equations)
    re.compile(r"^[A-Z\s=\-\+\(\)]{1,10}$"),  # short formula fragments (KH P, HP H, etc.)
]

# Chapter metadata from CLAUDE.md structure
CHAPTER_META = {
    1:  ("Introduction", 1),
    2:  ("Time Series", 1),
    3:  ("Factor Models", 1),
    4:  ("Kalman Filtering", 1),
    5:  ("Overview", 2),
    6:  ("Pairs Selection in Equity Markets", 2),
    7:  ("Testing for Tradability", 2),
    8:  ("Trading Design", 2),
    9:  ("Risk Arbitrage Mechanics", 3),
    10: ("Trade Execution", 3),
    11: ("The Market Implied Merger Probability", 3),
    12: ("Filtering Techniques for Risk Arbitrage", 3),
}

PART_TITLES = {
    1: "Background Material",
    2: "Statistical Arbitrage Pairs",
    3: "Risk Arbitrage Pairs",
}

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

os.makedirs(LOG_DIR, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(LOG_DIR, "build_index.log"), encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)


def is_section_header(line: str) -> bool:
    """Return True if the line looks like an all-caps section header."""
    s = line.rstrip()
    if not s or len(s) < 4:
        return False
    # Must be all uppercase (allowing spaces, colons, hyphens, ampersands, commas)
    if s != s.upper():
        return False
    # Must have at least 3 alpha chars
    if sum(1 for c in s if c.isalpha()) < 3:
        return False
    # Must contain only letters, spaces, and common punctuation (no =, digits, parens)
    if not re.match(r"^[A-Z][A-Za-z \-:&,'/]+$", s):
        return False
    # Must have at least 2 words or be a known single-word section
    words = [w for w in s.split() if w.isalpha()]
    if len(words) < 1:
        return False
    # Skip page headers
    if s in PAGE_HEADERS:
        return False
    # Skip known noise patterns
    for pat in SKIP_PATTERNS:
        if pat.match(s):
            return False
    return True


def extract_sections(filepath: str) -> list:
    """Extract section headers from a chapter markdown file.

    Merges consecutive all-caps lines into a single section title
    (handles titles that span two lines in the PDF extraction).

    Returns list of (line_number, title) tuples.
    """
    sections = []
    with open(filepath, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if is_section_header(line.rstrip()):
                # Check if this continues the previous header (consecutive line)
                if sections and sections[-1][0] + sections[-1][2] == i:
                    # Merge with previous: extend title, increase span
                    prev_line, prev_title, prev_span = sections[-1]
                    sections[-1] = (prev_line, prev_title + " " + line.rstrip(), prev_span + 1)
                else:
                    sections.append((i, line.rstrip(), 1))
    # Strip span count from output
    return [(line_num, title) for line_num, title, _ in sections]


def title_case(s: str) -> str:
    """Convert ALL CAPS to Title Case for readability."""
    # Handle special words that should stay uppercase
    special = {"CAPM", "APT", "SML", "AR", "MA", "ARMA", "ARIMA", "S&P"}
    words = s.split()
    result = []
    for w in words:
        if w in special:
            result.append(w)
        else:
            result.append(w.capitalize())
    return " ".join(result)


def main():
    lines = []
    lines.append("# Book Index: Pairs Trading - Quantitative Methods and Analysis")
    lines.append("")
    lines.append("Each entry shows `filename:line_number` for quick navigation.")
    lines.append("")

    current_part = None

    for ch_num in sorted(CHAPTER_META.keys()):
        ch_title, part_num = CHAPTER_META[ch_num]
        part_title = PART_TITLES[part_num]

        # Emit part header if new part
        if part_num != current_part:
            current_part = part_num
            lines.append(f"## Part {part_num}: {part_title}")
            lines.append("")

        # Find the chapter file
        prefix = f"ch{ch_num:02d}_"
        chapter_file = None
        for fname in sorted(os.listdir(CHAPTERS_DIR)):
            if fname.startswith(prefix) and fname.endswith(".md"):
                chapter_file = fname
                break

        if not chapter_file:
            logger.warning("No file found for chapter %d", ch_num)
            continue

        filepath = os.path.join(CHAPTERS_DIR, chapter_file)
        sections = extract_sections(filepath)

        lines.append(f"### Chapter {ch_num}: {ch_title}")
        lines.append(f"File: `{chapter_file}`")
        lines.append("")

        if sections:
            for line_num, raw_title in sections:
                display = title_case(raw_title)
                lines.append(f"- {display} (`{chapter_file}:{line_num}`)")
            lines.append("")
        else:
            lines.append("- *(no subsections detected)*")
            lines.append("")

        logger.info("Chapter %d: %d sections found", ch_num, len(sections))

    content = "\n".join(lines)
    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(content + "\n")
    logger.info("Wrote index to %s", INDEX_PATH)


if __name__ == "__main__":
    main()
