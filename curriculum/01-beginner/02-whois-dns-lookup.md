# Project 2: WHOIS & DNS Lookup Tool

## Objective

Build a CLI tool that takes a domain and retrieves WHOIS data, DNS records, IP geolocation, and SSL certificate info.

## What You'll Learn

- DNS resolution and record types (A, AAAA, MX, NS, TXT, CNAME, SOA)
- WHOIS protocol and data parsing
- SSL/TLS certificate inspection
- IP geolocation APIs
- Network fundamentals (ports, protocols, name resolution)

## Tech Stack

- Python 3.10+
- `dnspython` — DNS queries
- `python-whois` — WHOIS lookups
- `ssl` + `socket` — SSL certificate extraction
- `requests` — IP geolocation API calls
- `rich` — formatted terminal tables

## How It Works

1. Accept a domain name as input
2. Resolve all DNS record types and display them
3. Perform WHOIS lookup — extract registrar, creation/expiry dates, nameservers
4. Connect to the domain on port 443 and extract SSL certificate details
5. Resolve domain to IP, then query geolocation API (ip-api.com or ipinfo.io)
6. Display everything in a structured, readable format

## Acceptance Criteria

- [ ] Retrieves A, AAAA, MX, NS, TXT, CNAME, SOA records
- [ ] Parses and displays WHOIS registration info
- [ ] Extracts SSL certificate (issuer, subject, expiry, SANs)
- [ ] Shows IP geolocation (country, city, ISP, ASN)
- [ ] Handles domains that don't exist or have no SSL
- [ ] Supports `--output json` for machine-readable output

## Reference Tools to Study

- [laramies/theHarvester](https://github.com/laramies/theHarvester) — DNS enumeration module
- [Lissy93/web-check](https://github.com/Lissy93/web-check) — comprehensive domain analysis
