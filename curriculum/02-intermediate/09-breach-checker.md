# Project 9: Breach / Leak Checker

## Objective

Build a tool that checks if an email or password has appeared in known data breaches using public APIs and privacy-preserving techniques.

## What You'll Learn

- Hashing algorithms (SHA-1, SHA-256) and their role in breach databases
- k-Anonymity model (HIBP's approach — send only hash prefix)
- API integration with authentication
- Database management for local breach data
- Privacy-preserving query design

## Tech Stack

- Python 3.10+
- `hashlib` — hashing
- `requests` — API calls
- `sqlite3` or `PostgreSQL` — local database
- `rich` — formatted output

## How It Works

1. Accept an email or password as input
2. For email: query HaveIBeenPwned API for breach appearances
3. For password: use HIBP Passwords API with k-anonymity:
   - Hash the password with SHA-1
   - Send only the first 5 characters of the hash
   - Receive all matching hashes and check locally
4. Display which breaches the email appeared in (date, data types exposed)
5. For password: display how many times it appeared in breaches

## Acceptance Criteria

- [ ] Checks email against HIBP breach database
- [ ] Checks password using k-anonymity (never sends full password/hash)
- [ ] Displays breach details (name, date, compromised data types)
- [ ] Shows password exposure count
- [ ] Handles API rate limits gracefully
- [ ] Supports `--output json`
- [ ] Optional: local caching of results

## Reference Tools to Study

- [khast3x/h8mail](https://github.com/khast3x/h8mail) (4.9K+ stars) — email breach hunting
- [HaveIBeenPwned API docs](https://haveibeenpwned.com/API/v3) — the primary data source
