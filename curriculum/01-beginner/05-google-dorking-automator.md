# Project 5: Google Dorking Automator

## Objective

Build a CLI tool that takes a target domain and runs a series of Google dork queries to discover exposed files, login pages, and sensitive directories.

## What You'll Learn

- Google search operators (site:, filetype:, inurl:, intitle:, intext:)
- Passive reconnaissance techniques
- Web scraping search engine results
- Rate limiting to avoid bans
- Categorizing findings by risk level

## Tech Stack

- Python 3.10+
- `requests` — HTTP requests
- `BeautifulSoup4` — parsing search results
- `googlesearch-python` — Google search wrapper (alternative)
- `rich` — formatted output

## How It Works

1. Accept a target domain as input
2. Generate dork queries from a template library:
   - `site:target.com filetype:pdf`
   - `site:target.com filetype:sql`
   - `site:target.com inurl:admin`
   - `site:target.com intitle:"index of"`
   - `site:target.com ext:env | ext:yml | ext:config`
3. Execute each query against Google (with delays to avoid rate limiting)
4. Parse and collect result URLs
5. Categorize findings (exposed docs, admin panels, config files, etc.)
6. Generate a report

## Acceptance Criteria

- [ ] Includes at least 30 pre-built dork templates
- [ ] Supports custom dork queries via config file
- [ ] Implements rate limiting (configurable delay between queries)
- [ ] Categorizes results by type and risk level
- [ ] Generates HTML or markdown report
- [ ] Supports `--output json` flag

## Reference Tools to Study

- [m3n0sd0n4ld/GooFuzz](https://github.com/m3n0sd0n4ld/GooFuzz) (1.5K+ stars) — Google dorking tool
- [opsdisk/pagodo](https://github.com/opsdisk/pagodo) — automates Google Hacking Database queries
