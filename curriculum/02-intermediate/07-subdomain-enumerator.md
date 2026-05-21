# Project 7: Subdomain Enumerator

## Objective

Build a tool that discovers subdomains of a target domain using multiple passive sources and optional DNS brute-forcing.

## What You'll Learn

- Certificate Transparency logs and how to query them
- Passive subdomain discovery via multiple APIs
- DNS brute-forcing with wordlists
- Concurrency and async patterns for speed
- Data deduplication and source attribution
- API key management

## Tech Stack

- Python 3.10+
- `aiohttp` — async HTTP requests
- `dnspython` — DNS resolution and brute-forcing
- `asyncio` — concurrency
- `rich` — progress bars and output

## Data Sources

- **crt.sh** — Certificate Transparency log search (free, no API key)
- **VirusTotal API** — passive DNS (free tier available)
- **SecurityTrails API** — subdomain data (free tier)
- **Wayback Machine** — historical URLs containing subdomains
- **DNS brute-force** — wordlist-based enumeration

## How It Works

1. Accept a target domain
2. Query each passive source concurrently
3. Optionally run DNS brute-force with a wordlist
4. Merge and deduplicate results
5. Resolve each subdomain to verify it's live (A record exists)
6. Display results with IP addresses and source attribution

## Acceptance Criteria

- [ ] Queries at least 3 passive sources
- [ ] Supports DNS brute-force with custom wordlist
- [ ] Resolves discovered subdomains to verify they're live
- [ ] Shows which source discovered each subdomain
- [ ] Async for speed (not sequential)
- [ ] Supports `--output json` and `--output csv`
- [ ] Manages API keys via config file or env vars

## Reference Tools to Study

- [projectdiscovery/subfinder](https://github.com/projectdiscovery/subfinder) (13.2K+ stars, Go)
- [aboul3la/Sublist3r](https://github.com/aboul3la/Sublist3r) (Python)
- [owasp-amass/amass](https://github.com/owasp-amass/amass) (14.2K+ stars, Go)
