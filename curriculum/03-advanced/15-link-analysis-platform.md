# Project 15: Entity Relationship Graph / Link Analysis Platform (Maltego Clone)

## Objective

Build a visual graph-based investigation platform where entities (people, emails, domains, IPs, organizations) are nodes and relationships are edges. Support "transforms" that discover related entities from data sources.

## What You'll Learn

- Graph databases and graph theory
- Graph visualization in the browser
- Transform architecture — automated entity expansion
- Data modeling for intelligence analysis
- Full-stack web application development

## Tech Stack

- **Backend:** Python (FastAPI), Neo4j or NetworkX
- **Frontend:** React/Vue + D3.js or Cytoscape.js for graph visualization
- **Database:** Neo4j (graph DB) + PostgreSQL (metadata)
- **API:** REST or GraphQL

## How It Works

1. **Entity types:** Person, Email, Domain, IP, Phone, Organization, Social Account, etc.
2. **Transforms:** Functions that take an entity and return related entities:
   - Domain → subdomains (via CT logs)
   - Email → social accounts (via holehe-style checks)
   - Domain → WHOIS info → registrant
   - IP → geolocation + open ports
   - Person → social media profiles
3. **Graph UI:**
   - Drag-and-drop entities onto a canvas
   - Right-click entity → run transform
   - New entities appear as connected nodes
   - Filter, group, and layout controls
4. **Investigation management:**
   - Save/load investigations
   - Add notes to entities and relationships
   - Export graph as image or data

## Acceptance Criteria

- [ ] At least 5 entity types with visual icons
- [ ] At least 10 working transforms
- [ ] Interactive graph visualization with zoom, pan, drag
- [ ] Right-click context menu for running transforms
- [ ] Save and load investigations
- [ ] Export graph as PNG and JSON
- [ ] Search within the graph

## Reference Tools to Study

- [Maltego](https://www.maltego.com/) — the commercial gold standard
- [jerlendds/osintbuddy](https://github.com/jerlendds/osintbuddy) — open-source node-graph OSINT tool
