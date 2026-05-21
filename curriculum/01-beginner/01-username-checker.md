# Project 1: Username Checker

## Objective

Build a CLI tool that takes a username and checks if it exists across 400+ social platforms.

## What You'll Learn

- Making HTTP requests and handling status codes
- Async I/O for parallel requests (speed)
- Rate limiting and retry logic
- Error handling (timeouts, connection errors, false positives)
- CLI argument parsing
- JSON data files for site definitions

## Tech Stack

- Python 3.10+
- `aiohttp` — async HTTP requests
- `argparse` or `click` — CLI interface
- `colorama` or `rich` — colored terminal output

## How It Works

1. Maintain a JSON/YAML file of sites, each with:
   - Site name, URL pattern (e.g., `https://github.com/{username}`)
   - Detection method (status code, response body text, redirect)
2. For a given username, generate URLs for all sites
3. Send async HTTP requests to all URLs
4. Determine existence based on each site's detection method
5. Display results with color coding (found / not found / error)

## Acceptance Criteria

- [ ] Checks at least 50 platforms
- [ ] Uses async requests (not sequential)
- [ ] Handles timeouts and connection errors gracefully
- [ ] Detects false positives (some sites return 200 for nonexistent users)
- [ ] Outputs results in terminal with color coding
- [ ] Supports `--output json` flag for machine-readable output
- [ ] Supports `--timeout` flag to configure request timeout

## Reference Tools to Study

- [sherlock-project/sherlock](https://github.com/sherlock-project/sherlock) (74K+ stars) — the gold standard
- [soxoj/maigret](https://github.com/soxoj/maigret) (19K+ stars) — checks 3,000+ sites with profile parsing
