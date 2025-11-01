# Phishing Simulation & Awareness Campaign

Run safe phishing simulations (templates + tracking) and generate awareness metrics. **For training only**.

## Features
- Sends templated emails (dry-run supported) via SMTP or exports as .eml for review.
- Tracks clicks via unique tokens and logs results to CSV.
- Aggregates campaign metrics and produces simple charts.

## Quick Start
```bash
cd scripts
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python send_campaign.py --dry-run --recipients recipients.csv --template sample_templates/password_reset.txt
python analyze_results.py --events events.csv
```

## Ethics
- Obtain explicit approval before any simulation.
- Use your org's approved mail relay and legal disclaimers.
- Never phish real credentials; use training portals only.
