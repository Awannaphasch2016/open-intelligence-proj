# Project 13: Wayback Machine / Web Archive Analyzer

## Objective

Build a tool that retrieves historical snapshots of a website, compares versions, and detects changes in content, exposed files, or removed pages.

## What You'll Learn

- Wayback Machine CDX API for querying web archives
- Diff algorithms for comparing page versions
- Temporal analysis — tracking changes over time
- Discovering removed or hidden content
- URL pattern analysis from historical data

## Tech Stack

- Python 3.10+
- `requests` — CDX API and snapshot retrieval
- `difflib` — text comparison
- `BeautifulSoup4` — HTML parsing
- `rich` — formatted output and diff display

## How It Works

1. Accept a target URL or domain
2. Query Wayback Machine CDX API for available snapshots
3. Features:
   - List all snapshots with timestamps and status codes
   - Retrieve and display a specific snapshot
   - Diff two snapshots to show what changed
   - Find URLs that existed historically but are now gone (404)
   - Extract all unique URLs ever seen for the domain
   - Detect exposed files in historical snapshots (config files, backups)
4. Generate timeline report

## Acceptance Criteria

- [ ] Lists available snapshots for a URL
- [ ] Retrieves and displays historical page content
- [ ] Diffs two snapshots and highlights changes
- [ ] Discovers removed pages (historical 200 → current 404)
- [ ] Extracts all historical URLs for a domain
- [ ] Supports `--output json`
- [ ] Handles large result sets with pagination

## Reference Tools to Study

- [Wayback Machine CDX API docs](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server)
- [tomnomnom/waybackurls](https://github.com/tomnomnom/waybackurls) — fetch URLs from Wayback Machine
