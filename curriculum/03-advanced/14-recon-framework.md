# Project 14: Reconnaissance Framework (recon-ng Clone)

## Objective

Build a modular reconnaissance framework with a plugin/module system, interactive CLI, persistent workspaces, and API key management.

## What You'll Learn

- Software architecture — plugin/module systems
- Interactive CLI design (Metasploit-style shell)
- Database design for persistent workspaces
- API key management and credential storage
- Module marketplace concepts

## Tech Stack

- Python 3.10+
- `cmd2` or `prompt_toolkit` — interactive CLI
- `SQLite` or `PostgreSQL` — workspace database
- `importlib` — dynamic module loading
- Plugin architecture with entry points

## How It Works

1. Interactive shell with commands: `use`, `run`, `show`, `set`, `back`, `search`
2. Module categories: recon, discovery, reporting, import, exploit
3. Workspace system:
   - Each workspace has its own database
   - Stores discovered hosts, contacts, credentials, etc.
   - Persistent across sessions
4. Module interface:
   - Each module declares required inputs and API keys
   - Modules write results back to the workspace database
   - Modules can be chained (output of one feeds another)
5. API key management:
   - Secure storage of API keys
   - Modules declare which keys they need
   - Show which modules are available based on configured keys

## Acceptance Criteria

- [ ] Interactive CLI with tab completion
- [ ] At least 10 working modules across 3+ categories
- [ ] Persistent workspace with database
- [ ] Module system that allows adding new modules without modifying core
- [ ] API key management (add, remove, list)
- [ ] Results exportable as JSON, CSV, HTML
- [ ] Help system for each module

## Reference Tools to Study

- [lanmaster53/recon-ng](https://github.com/lanmaster53/recon-ng) (5.4K+ stars) — the original
- [lanmaster53/recon-ng-marketplace](https://github.com/lanmaster53/recon-ng-marketplace) — module system
