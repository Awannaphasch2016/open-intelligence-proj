# Project 4: Email OSINT Checker

## Objective

Build a CLI tool that checks if an email address is registered on various websites using password-reset and signup flows.

## What You'll Learn

- Web form interaction and POST request crafting
- HTTP header analysis and response fingerprinting
- Detecting account existence from subtle response differences
- Ethical boundaries of email enumeration
- Anti-bot evasion (headers, cookies, timing)

## Tech Stack

- Python 3.10+
- `requests` or `httpx` — HTTP requests
- `BeautifulSoup4` — HTML parsing (for CSRF tokens)
- `rich` — terminal output

## How It Works

1. Accept an email address as input
2. For each target site, simulate a password-reset or signup request
3. Analyze the response to determine if the email is registered:
   - Different response messages ("email sent" vs "email not found")
   - Different status codes
   - Different redirect URLs
   - Response timing differences
4. Compile and display results

## Acceptance Criteria

- [ ] Checks at least 30 websites
- [ ] Uses modular site definitions (easy to add new sites)
- [ ] Handles CSRF tokens where needed
- [ ] Respects rate limits with configurable delays
- [ ] Distinguishes between "registered", "not registered", and "unknown"
- [ ] Supports `--output json` flag

## Reference Tools to Study

- [megadose/holehe](https://github.com/megadose/holehe) — checks 120+ sites for email registration
- [sham00n/buster](https://github.com/sham00n/buster) — advanced email recon
