# Project 8: Phone Number Intelligence Tool

## Objective

Build a CLI tool that takes a phone number and determines country, carrier, line type, and searches for associated online accounts.

## What You'll Learn

- Phone number formatting standards (E.164, national formats)
- Carrier and line type lookup
- API chaining — using output of one API as input to another
- Data enrichment patterns
- International phone number handling

## Tech Stack

- Python 3.10+
- `phonenumbers` — parsing, validation, carrier/geocoding
- `requests` — API calls
- `rich` — formatted output

## How It Works

1. Accept a phone number (with country code) as input
2. Validate and parse the number
3. Determine: country, region, carrier, line type (mobile/landline/VoIP)
4. Query public sources for associated information:
   - Reverse lookup services
   - Social media searches
   - Caller ID databases (where legal/available)
5. Display all gathered intelligence

## Acceptance Criteria

- [ ] Parses and validates phone numbers in various formats
- [ ] Identifies country, carrier, and line type
- [ ] Handles international numbers correctly
- [ ] Queries at least 2 external data sources
- [ ] Displays formatted output with all findings
- [ ] Supports `--output json`

## Reference Tools to Study

- [sundowndev/phoneinfoga](https://github.com/sundowndev/phoneinfoga) (~12K stars, Go) — phone OSINT framework
