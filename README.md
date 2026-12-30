# Worldwide Client Hunter
Advanced outbound client-hunting tool for freelancers/agencies, in the class of AI sales tools like Sellbird — but open-source, MIT, no keys, no spam.
## Pipeline
Discover (Remotive, Arbeitnow, Jobicy, RemoteOK, Hacker News) → Score (title-weighted, urgency, service match) → Enrich (eligibility blockers, salary hint, contact emails) → Explain (why this lead) → Sequence (3-touch options-first outreach) → Dashboard (HTML) → Follow-up (3/7/14 days)
## Run
```bash
python3 hunter.py --limit 20 > leads.json
python3 dashboard.py leads.json dashboard.html
```
Config: `config.example.json` — services, pricing, min score, countries.
License: MIT
