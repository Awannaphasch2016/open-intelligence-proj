# Project 11: Shodan / Censys Scanner Integration

## Objective

Build a tool that queries Shodan and Censys for exposed services, open ports, banners, and vulnerabilities on a target.

## What You'll Learn

- Internet-wide scanning concepts
- Service fingerprinting and banner grabbing
- CVE correlation with exposed services
- Attack surface mapping
- API integration with Shodan and Censys

## Tech Stack

- Python 3.10+
- `shodan` — Shodan API library
- `censys` — Censys API library
- `requests` — fallback API calls
- `rich` — formatted tables and output

## How It Works

1. Accept a target (domain, IP, or CIDR range) as input
2. Resolve domain to IP(s) if needed
3. Query Shodan for:
   - Open ports and services
   - Banners (HTTP headers, SSH versions, etc.)
   - Known vulnerabilities (CVEs)
   - Organization, ISP, geolocation
4. Query Censys for:
   - Certificates
   - Service protocols
   - Additional exposure data
5. Merge and deduplicate results
6. Generate an attack surface report

## Acceptance Criteria

- [ ] Accepts domain, IP, or CIDR as input
- [ ] Queries both Shodan and Censys
- [ ] Lists open ports with service details
- [ ] Shows known CVEs for exposed services
- [ ] Displays SSL certificate information
- [ ] Generates structured report
- [ ] Supports `--output json`

## Reference Tools to Study

- [projectdiscovery/uncover](https://github.com/projectdiscovery/uncover) (2.8K+ stars) — multi-engine search
- [achillean/shodan-python](https://github.com/achillean/shodan-python) — official Shodan library
