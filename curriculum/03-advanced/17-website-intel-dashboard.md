# Project 17: All-in-One Website Intelligence Dashboard

## Objective

Build a comprehensive website analysis tool that performs DNS, WHOIS, SSL, tech stack, security headers, ports, performance, and social presence checks — all in one web dashboard.

## What You'll Learn

- Full-stack web development
- Async data collection from many sources simultaneously
- Dashboard/UI design for data-heavy applications
- Security header analysis
- Performance metrics collection

## Tech Stack

- **Backend:** Node.js/TypeScript or Python (FastAPI)
- **Frontend:** React + Tailwind CSS
- **APIs:** Multiple OSINT APIs and direct checks

## How It Works

1. Accept a URL via web interface
2. Run all checks concurrently:
   - DNS records (all types)
   - WHOIS registration data
   - SSL certificate details and chain
   - HTTP security headers (CSP, HSTS, X-Frame-Options, etc.)
   - Technology stack detection
   - Open port scan (top 100 ports)
   - Performance metrics (TTFB, page load)
   - Sitemap and robots.txt analysis
   - Social media links and presence
   - Linked pages and external resources
   - Server location and hosting provider
3. Display results in a clean, organized dashboard
4. Allow sharing results via unique URL

## Acceptance Criteria

- [ ] Web UI with URL input
- [ ] At least 15 different check categories
- [ ] All checks run concurrently (fast results)
- [ ] Clean, responsive dashboard layout
- [ ] Each section expandable for details
- [ ] Shareable results via URL
- [ ] Export as JSON and PDF
- [ ] Security grade/score based on headers and config

## Reference Tools to Study

- [Lissy93/web-check](https://github.com/Lissy93/web-check) (32.4K+ stars) — the most popular OSINT tool on GitHub
- [mozilla/observatory](https://github.com/mozilla/http-observatory) — HTTP security scanner
