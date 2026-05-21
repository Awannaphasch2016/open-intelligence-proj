# Project 19: Dark Web Monitor / Tor Crawler

## Objective

Build a tool that crawls .onion sites, indexes content, monitors for keyword mentions (brand names, emails, leaked credentials), and alerts on findings.

## What You'll Learn

- Tor network architecture and SOCKS proxies
- Web crawling at scale over Tor
- Content indexing with full-text search
- Alerting and monitoring systems
- Legal and ethical considerations of dark web research

## Tech Stack

- Python 3.10+
- `stem` — Tor controller library
- `requests` with SOCKS proxy — Tor-routed HTTP
- `Scrapy` — web crawling framework
- `Elasticsearch` — content indexing and search
- `celery` or `apscheduler` — scheduled monitoring

## How It Works

1. Configure Tor connection (SOCKS proxy)
2. Seed with known .onion URLs (from public directories)
3. Crawl and index:
   - Follow links between .onion sites
   - Extract and store page content
   - Index in Elasticsearch for full-text search
4. Monitor mode:
   - Define keywords/patterns to watch for
   - Periodically re-crawl indexed sites
   - Alert when new matches found (email, webhook, Slack)
5. Dashboard showing:
   - Crawl statistics
   - Recent alerts
   - Search interface

## Acceptance Criteria

- [ ] Connects and routes traffic through Tor
- [ ] Crawls .onion sites and follows links
- [ ] Indexes content in searchable store
- [ ] Keyword monitoring with alerts
- [ ] Configurable crawl depth and frequency
- [ ] Handles Tor circuit failures gracefully
- [ ] Dashboard with search and alert management

## Reference Tools to Study

- [DedSecInside/TorBot](https://github.com/DedSecInside/TorBot) (3.9K+ stars) — dark web OSINT
- [s-rah/onionscan](https://github.com/s-rah/onionscan) — dark web investigation tool
