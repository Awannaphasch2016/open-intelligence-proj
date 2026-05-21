# Project 18: Automated Recon Pipeline

## Objective

Build an end-to-end automated reconnaissance pipeline that chains tools together (subdomain enum, port scan, crawl, screenshot, vuln detect) with a pipeline orchestrator.

## What You'll Learn

- Pipeline/workflow orchestration
- Tool integration and subprocess management
- Result aggregation from heterogeneous sources
- Docker containerization for tool isolation
- CI/CD-like automation patterns

## Tech Stack

- Python 3.10+
- `asyncio` + `subprocess` — tool orchestration
- Docker — tool containers
- PostgreSQL — results database
- Web dashboard (optional) — results viewer

## How It Works

1. Accept a target domain
2. Execute pipeline stages in order (with parallelism within stages):
   - **Stage 1 — Subdomain Discovery:** Run subfinder, amass, crt.sh queries
   - **Stage 2 — DNS Resolution:** Resolve all discovered subdomains
   - **Stage 3 — Port Scanning:** Scan live hosts for open ports (nmap/masscan)
   - **Stage 4 — Web Crawling:** Crawl discovered web services for URLs
   - **Stage 5 — Screenshots:** Capture screenshots of all web services
   - **Stage 6 — Tech Detection:** Fingerprint technology stacks
   - **Stage 7 — Vulnerability Scan:** Check for known CVEs and misconfigs
3. Aggregate all results into a unified database
4. Generate comprehensive report with findings

## Acceptance Criteria

- [ ] At least 5 pipeline stages
- [ ] Stages run in correct dependency order
- [ ] Parallelism within stages (multiple tools/targets)
- [ ] Results stored in database
- [ ] Configurable pipeline (enable/disable stages, set tools)
- [ ] Resume interrupted scans
- [ ] Generate HTML report with screenshots
- [ ] Docker support for tool isolation

## Reference Tools to Study

- [blacklanternsecurity/bbot](https://github.com/blacklanternsecurity/bbot) (9.5K+ stars) — recursive scanner
- [six2dez/reconftw](https://github.com/six2dez/reconftw) (7.3K+ stars) — automated recon
- [yogeshojha/rengine](https://github.com/yogeshojha/rengine) (8.5K+ stars) — recon framework with web UI
