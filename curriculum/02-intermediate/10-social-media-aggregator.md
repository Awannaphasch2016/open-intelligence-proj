# Project 10: Social Media Profile Aggregator

## Objective

Build a tool that aggregates public profiles, posts, bios, and connections across platforms into a unified report.

## What You'll Learn

- OAuth and API authentication flows
- Rate limit handling across multiple APIs
- Data normalization (different schemas → unified format)
- Report generation (HTML/PDF)
- Handling API deprecation and scraping fallbacks

## Tech Stack

- Python 3.10+
- `tweepy` — Twitter/X API
- `praw` — Reddit API
- `requests` — GitHub API, generic APIs
- `jinja2` — HTML report templates
- `rich` — terminal output

## How It Works

1. Accept a username or name as input
2. Search across platforms:
   - GitHub: repos, bio, activity, email, organizations
   - Reddit: posts, comments, subreddits, karma
   - Twitter/X: bio, tweets, followers, following
   - LinkedIn: (scraping — more complex)
   - HackerNews, Dev.to, Medium, etc.
3. Normalize data into a unified profile format
4. Cross-reference to identify likely same-person accounts
5. Generate a consolidated report

## Acceptance Criteria

- [ ] Aggregates from at least 4 platforms
- [ ] Normalizes data into a consistent schema
- [ ] Generates HTML report with all findings
- [ ] Handles missing/private profiles gracefully
- [ ] Manages API keys via env vars or config
- [ ] Supports `--output json`
- [ ] Shows confidence level for cross-platform identity matching

## Reference Tools to Study

- [Datalux/Osintgram](https://github.com/Datalux/Osintgram) (12.4K+ stars) — Instagram OSINT
- [p1ngul1n0/blackbird](https://github.com/p1ngul1n0/blackbird) (5.8K+ stars) — cross-platform search
- [soxoj/maigret](https://github.com/soxoj/maigret) — profile parsing from found accounts
