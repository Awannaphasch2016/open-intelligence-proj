# Project 16: Automated Attack Surface Mapper (SpiderFoot Clone)

## Objective

Build a comprehensive automated OSINT collector that, given a target, runs 100+ modules to collect data from dozens of sources, correlates results, and produces a threat intelligence report.

## What You'll Learn

- Event-driven architecture
- Large-scale data correlation and deduplication
- Module system design at scale
- Web dashboard development
- Threat scoring and risk assessment

## Tech Stack

- **Backend:** Python (FastAPI), asyncio
- **Frontend:** React or Vue — web dashboard
- **Database:** PostgreSQL + Elasticsearch
- **Queue:** Redis or RabbitMQ for module orchestration

## How It Works

1. Accept a seed target: domain, IP, email, person name, or phone number
2. Determine target type and select applicable modules
3. Run modules in waves (event-driven):
   - Module A discovers subdomains → triggers Module B to resolve IPs
   - Module B resolves IPs → triggers Module C to check Shodan
   - Each module emits "events" that other modules consume
4. Correlate all gathered data:
   - Link entities across sources
   - Deduplicate findings
   - Calculate risk scores
5. Web dashboard showing:
   - Summary statistics
   - Entity graph
   - Timeline of discoveries
   - Detailed module results
   - Exportable reports

## Acceptance Criteria

- [ ] Supports at least 5 seed target types
- [ ] At least 30 working modules
- [ ] Event-driven module orchestration
- [ ] Web dashboard with summary and details
- [ ] Entity correlation across modules
- [ ] Risk scoring for findings
- [ ] Export as JSON, CSV, and HTML report

## Reference Tools to Study

- [smicallef/spiderfoot](https://github.com/smicallef/spiderfoot) (17.1K+ stars) — 200+ modules
- [blacklanternsecurity/bbot](https://github.com/blacklanternsecurity/bbot) (9.5K+ stars) — recursive scanner
