"""
enrich_journals.py — Auto-fill Unknown journal fields using Finnhub + yfinance.

Fields auto-filled (only where currently 'Unknown'):
  - Float              (Finnhub profile2 -> shareOutstanding)
  - Catalyst           (Finnhub company-news -> best headline)
  - Gain vs Prior Close (yfinance daily: open vs prev close)
  - Gain vs Open       (yfinance daily: entry price vs trade-day open)
  - RVOL               (yfinance daily: trade-day vol vs 30-day avg)
  - Market Condition   (yfinance SPY daily % change)

Fields NOT touched (require human judgment):
  - Setup Type, Stop Price, Target, MACD, EMA Resistance,
    Halt Count, Emotional State, Screenshot, Notes, Rules Violated

Usage:
  cd Trading/tools
  python enrich_journals.py              # enrich all journal files
  python enrich_journals.py --dry-run    # preview only, no writes
  python enrich_journals.py 2026-03-10  # single date
"""

import re
import sys
import os
from pathlib import Path
from collections import defaultdict

# Allow running from any directory
_tools_dir = Path(__file__).parent
_journal_base = _tools_dir.parent / 'Journal'
sys.path.insert(0, str(_tools_dir))

from market_data import enrich_trade, get_gain_vs_open

# ── Constants ──────────────────────────────────────────────────────────────────

# Fields we will auto-fill (only when value is exactly 'Unknown')
AUTO_FILL_FIELDS = ['Float', 'Catalyst', 'Gain vs Prior Close', 'Gain vs Open', 'RVOL', 'Market Condition']

# Regex to match a single table row: | FieldName | Value |
_ROW_RE = re.compile(r'(\| (%s) \| )([^\|]+)( \|)' % '|'.join(re.escape(f) for f in AUTO_FILL_FIELDS))

# Regex to extract the ticker from a trade block header line
# Supports both '--' (generated files) and '\u2014' em-dash (manually written files)
_HEADER_RE = re.compile(r'^## Trade: ([A-Z0-9]+) (?:--|—)', re.MULTILINE)

# Regex to extract date from the Date row
_DATE_RE = re.compile(r'\| Date \| (\d{4}-\d{2}-\d{2}) \|')

# Regex to extract entry price from a trade block
_ENTRY_PRICE_RE = re.compile(r'\| Entry Price \| \$?([\d.]+)')

# ── Core logic ─────────────────────────────────────────────────────────────────

def split_into_blocks(content: str) -> list[str]:
    """
    Split a journal file into a list of chunks:
      [preamble, trade_block_1, trade_block_2, ..., footer]
    Trade blocks start at '## Trade:' and end just before the next '## Trade:'
    or '---' separator or end of file.
    """
    # Split on '## Trade:' lines, keeping the delimiter
    parts = re.split(r'(?=^## Trade:)', content, flags=re.MULTILINE)
    return parts


def get_block_symbol(block: str) -> str | None:
    m = _HEADER_RE.search(block)
    return m.group(1) if m else None


def get_block_date(block: str) -> str | None:
    m = _DATE_RE.search(block)
    return m.group(1) if m else None


def update_block(block: str, data: dict) -> tuple[str, list[str]]:
    """
    Replace 'Unknown' values in the block with fetched data.
    Returns (updated_block, list_of_changes).
    Only replaces fields where current value is exactly 'Unknown'.
    """
    changes = []

    def replacer(m):
        prefix = m.group(1)    # '| FieldName | '
        field = m.group(2)     # 'Float'
        value = m.group(3).strip()  # current value
        suffix = m.group(4)    # ' |'

        if value != 'Unknown':
            return m.group(0)  # don't touch non-Unknown values

        new_value = data.get(field)
        if not new_value or new_value == 'Unknown':
            return m.group(0)  # nothing to fill

        changes.append('%s: Unknown -> %s' % (field, new_value))
        return '%s%s %s' % (prefix, new_value, suffix)

    updated = _ROW_RE.sub(replacer, block)
    return updated, changes


def enrich_file(filepath: Path, dry_run: bool = False) -> int:
    """
    Enrich all trade blocks in a single journal file.
    Returns count of fields updated.
    """
    content = filepath.read_text(encoding='utf-8')
    blocks = split_into_blocks(content)

    # For each block, get symbol, date, and entry price
    block_data = []
    for block in blocks:
        sym = get_block_symbol(block)
        dt = get_block_date(block)
        entry_price = 0.0
        if sym and dt:
            m = _ENTRY_PRICE_RE.search(block)
            if m:
                try:
                    entry_price = float(m.group(1))
                except ValueError:
                    pass
        block_data.append((sym, dt, entry_price))

    # Collect unique (symbol, date) pairs to fetch base data for
    sym_date_pairs = set(
        (sym, dt) for sym, dt, _ in block_data if sym and dt
    )

    if not sym_date_pairs:
        return 0

    # Fetch base enrichment data (cached per symbol+date, without entry price)
    base_enrichment = {}
    for sym, dt in sorted(sym_date_pairs):
        key = (sym, dt)
        if key not in base_enrichment:
            base_enrichment[key] = enrich_trade(sym, dt)

    # Update each block — override Gain vs Open with entry-price-specific value
    updated_blocks = []
    total_changes = 0
    for block, (sym, dt, entry_price) in zip(blocks, block_data):
        if sym and dt and (sym, dt) in base_enrichment:
            data = dict(base_enrichment[(sym, dt)])
            # Compute Gain vs Open using this block's specific entry price
            if entry_price > 0:
                data['Gain vs Open'] = get_gain_vs_open(sym, dt, entry_price)
            updated_block, changes = update_block(block, data)
            if changes:
                for c in changes:
                    print('    %s [%s]' % (c, sym))
                total_changes += len(changes)
            updated_blocks.append(updated_block)
        else:
            updated_blocks.append(block)

    if total_changes > 0 and not dry_run:
        filepath.write_text(''.join(updated_blocks), encoding='utf-8')

    return total_changes


def find_journal_files(base: Path, target_date: str = None) -> list[Path]:
    """Find all journal .md files, optionally filtered to a single date."""
    files = sorted(base.rglob('[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md'))
    if target_date:
        files = [f for f in files if f.stem == target_date]
    return files


# ── Entry point ────────────────────────────────────────────────────────────────

def main():
    dry_run = '--dry-run' in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    target_date = args[0] if args else None

    if dry_run:
        print('DRY RUN — no files will be written.\n')

    files = find_journal_files(_journal_base, target_date)
    if not files:
        print('No journal files found%s.' % (' for ' + target_date if target_date else ''))
        return

    print('Found %d journal file(s) to process.\n' % len(files))

    grand_total = 0
    for f in files:
        print('[%s]' % f.stem)
        n = enrich_file(f, dry_run=dry_run)
        if n == 0:
            print('  No Unknown fields to update.')
        else:
            print('  Updated %d field(s)%s.' % (n, ' (dry run)' if dry_run else ''))
        grand_total += n

    print('\n--- Done. %d field(s) updated across %d file(s). ---' % (grand_total, len(files)))


if __name__ == '__main__':
    main()
