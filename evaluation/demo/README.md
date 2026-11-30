# Demo data (presentation and demo video)

Fills a fresh platform with realistic, fictional data so every screen has content: one HR account, three published
jobs (Data Analyst, Junior Python Developer, HR Coordinator), nine applicants with generated CVs (strong, middle and
weak profiles for each job), a SQL assessment taken by three applicants, scores, one HR decision and one feedback
draft waiting for approval. No real personal data.

1. Start the platform as in the main README, with the final fit model (`python -m app.cli fetch-model`) and an admin
   account (`python -m app.cli create-admin admin@hiremind.test 'AdminPass123'`).
2. `python evaluation/demo/seed_demo.py --admin admin@hiremind.test --password 'AdminPass123'`
3. Sign in as HR with `hr@hiremind.demo` / `DemoHR2026!`.

Run it once per fresh database (it stops if the demo HR account already exists). With `ANTHROPIC_API_KEY` set on the
server, the feedback draft is written by Claude; otherwise by the built-in template.
Use a separate database from the UT-01 usability test (`evaluation/ut01_usability`).
