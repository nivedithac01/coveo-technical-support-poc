# Coveo Technical Support Case Manager

A Python CLI tool for managing technical support operations, designed for Product Specialist - Technical Support workflows.

## Features

- **Case Queue Management** — View, filter, and prioritise open support cases by severity and SLA status
- **Knowledge Base Article Tracker** — Track KB article creation, link articles to resolved cases, identify documentation gaps
- **R&D Escalation Workflow** — Escalate cases to engineering with structured reproduction steps, logs, and context
- **SLA Monitoring** — Real-time SLA compliance tracking with breach alerts and risk visibility
- **Daily Scrum Report** — Generate Scrum-ready support summaries: open cases, escalations, SLA risks, resolved yesterday

## Quick Start

```bash
pip install -r requirements.txt
python main.py --help
```

## Usage

```bash
# View open case queue sorted by SLA urgency
python main.py queue --sort sla

# Add a new support case
python main.py add --customer "Acme Corp" --subject "Search API returns 500" --severity P2

# Escalate a case to R&D
python main.py escalate --case-id C-1042 --repro-steps "1. Call /search endpoint with empty query" --logs "error_500.log"

# Track KB article for a resolved case
python main.py kb --action create --case-id C-1038 --title "Fixing search index rebuild timeout"

# View SLA dashboard
python main.py sla

# Generate daily Scrum report
python main.py scrum-report
```

## Project Structure

```
coveo-technical-support-poc/
├── main.py              # CLI entry point
├── case_manager.py      # Case queue and lifecycle logic
├── kb_tracker.py        # Knowledge base article tracking
├── escalation.py        # R&D escalation workflow
├── sla_monitor.py       # SLA compliance monitoring
├── sample_data.py       # Sample case and KB data
├── tests/
│   └── test_case_manager.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies

- Python 3.8+
- argparse (CLI)
- JSON (data persistence)
- datetime (SLA calculations)
