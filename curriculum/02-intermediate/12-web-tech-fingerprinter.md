# Project 12: Web Technology Fingerprinter

## Objective

Build a tool that identifies the technology stack of a website — CMS, frameworks, JS libraries, server software, CDN, analytics tools.

## What You'll Learn

- HTTP header analysis (Server, X-Powered-By, X-Generator)
- JavaScript library detection from script tags and global variables
- HTML pattern matching for CMS signatures
- Cookie and meta tag fingerprinting
- Building and maintaining a signature database

## Tech Stack

- Python 3.10+
- `requests` — HTTP requests
- `BeautifulSoup4` — HTML parsing
- `re` — regex pattern matching
- `playwright` (optional) — JavaScript-rendered page analysis
- `rich` — formatted output

## How It Works

1. Accept a URL as input
2. Fetch the page and analyze:
   - HTTP response headers (Server, X-Powered-By, Set-Cookie patterns)
   - HTML meta tags (generator, etc.)
   - Script src URLs (jQuery, React, Angular versions)
   - CSS framework signatures (Bootstrap, Tailwind)
   - Comment patterns in HTML
   - robots.txt and common CMS paths (/wp-admin, /administrator)
3. Match findings against a signature database
4. Display detected technologies with confidence levels

## Acceptance Criteria

- [ ] Detects CMS (WordPress, Drupal, Joomla, etc.)
- [ ] Detects JS frameworks (React, Angular, Vue, jQuery)
- [ ] Detects server software from headers
- [ ] Detects CDN (Cloudflare, AWS CloudFront, Akamai)
- [ ] Detects analytics (Google Analytics, Plausible, etc.)
- [ ] Maintainable signature database (JSON/YAML)
- [ ] Supports `--output json`

## Reference Tools to Study

- [Wappalyzer](https://github.com/wappalyzer/wappalyzer) — technology detection patterns
- [urbanadventurer/WhatWeb](https://github.com/urbanadventurer/WhatWeb) — web scanner with 1800+ plugins
