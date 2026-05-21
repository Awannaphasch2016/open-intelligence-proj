# Project 6: Public Records Web Scraper

## Objective

Build a CLI tool that crawls a target website and extracts emails, phone numbers, social media links, and names from HTML pages.

## What You'll Learn

- HTML parsing and DOM traversal
- Regular expressions for pattern extraction
- Web crawling (following links, respecting robots.txt)
- Breadth-first vs depth-first crawling strategies
- Data deduplication and normalization

## Tech Stack

- Python 3.10+
- `requests` or `httpx` — HTTP requests
- `BeautifulSoup4` — HTML parsing
- `re` — regex for pattern extraction
- `urllib.parse` — URL handling
- `rich` — terminal output

## How It Works

1. Accept a target URL and crawl depth as input
2. Fetch the page HTML
3. Extract data using regex and HTML parsing:
   - Email addresses (mailto: links + regex patterns)
   - Phone numbers (various formats)
   - Social media profile links (LinkedIn, Twitter, GitHub, etc.)
   - Names (from structured data, meta tags, about pages)
4. Follow internal links up to the specified depth
5. Deduplicate and normalize results
6. Output structured results

## Acceptance Criteria

- [ ] Crawls to a configurable depth (default: 2)
- [ ] Extracts emails, phone numbers, social links
- [ ] Respects robots.txt
- [ ] Deduplicates extracted data
- [ ] Handles relative and absolute URLs correctly
- [ ] Supports `--output json` and `--output csv`
- [ ] Shows crawl progress in terminal

## Reference Tools to Study

- [laramies/theHarvester](https://github.com/laramies/theHarvester) (15.8K+ stars) — email/subdomain harvesting
- [s0md3v/Photon](https://github.com/s0md3v/Photon) — fast web crawler extracting URLs, emails, files
