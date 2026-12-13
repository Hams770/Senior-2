<div align="center">

<img src="frontend/img/logo.svg" alt="HireMind logo" width="96">

# HireMind Intelligence Platform

**AI-Assisted Recruitment with Verified Skills and HR-Led Decisions** 🧠🤝

CS4177 Senior Project II · Effat University

Supervisors: Dr. Naila Marir · Dr. Fidaa Abed · Instructor: Dr. Naila Marir

Team: Hams Aljohani · Rawan Khojah · Mervat Orri

🔗 **Related repository:** our CS4085 Deep Learning project, where the fit classifier comes from: [github.com/Hams770/HireMind-DL](https://github.com/Hams770/HireMind-DL)

🗃️ **Dataset** and how to download it: [`dataset/`](dataset/)

📸 **Screenshots** of every screen with the final model and demo data: [`docs/screenshots/`](docs/screenshots/)

📦 **Final deliverables** (report, presentation, demo videos and the cinematic videos): [`deliverables/`](deliverables/)


[![Tests](https://github.com/Hams770/Senior-2/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Hams770/Senior-2/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-CPU-EE4C2C?logo=pytorch&logoColor=white)
![Model](https://img.shields.io/badge/Fit%20model-DeBERTa--v3--small-5B4BC4)
![Requirements](https://img.shields.io/badge/Functional%20requirements-22%2F22-2E8B57)

</div>

---

📄 HireMind helps HR teams screen CVs for a job, verify claimed skills with short assessments, and rank
candidates with a transparent, HR-weighted score. The AI only supplies evidence: **👩‍💼 HR makes every
decision, and the system never rejects a candidate automatically.**

🤖 **The fit classifier** (No Fit / Potential Fit / Good Fit) started as our CS4085 Deep Learning project
([github.com/Hams770/HireMind-DL](https://github.com/Hams770/HireMind-DL)), whose BERT-Tiny model found few Good Fit
candidates. During this project it was improved step by step (longer input, a skills-check "knowledge" line, evidence
selection, and finally DeBERTa-v3-small): on the held-out test split, Good Fit recall rose from 15.07% to 36.90% and
macro-F1 from 37.89% to 45.11%. Every experiment is in [`experiments/`](experiments/). Because Good Fit is still the
hardest class, the platform also flags possible Good Fit candidates for HR review instead of letting the model decide.

## ✅ Status

| Part | Requirements | Status |
|---|---|---|
| Interface: 10 HR screens + candidate portal + sign-in, connected to the API, new visual identity | FR-19, FR-21 | ✅ **Done** ([`frontend/`](frontend/)) |
| Login, roles, ownership checks | FR-01, FR-02, NFR-04 | ✅ **Done** (backend + tests) |
| Jobs and versioned scoring policies | FR-03, FR-04 | ✅ **Done** |
| CV upload (PDF/DOCX, ≤ 10 MB, private storage) | FR-05, FR-19 | ✅ **Done**, defects D4 and D5 fixed |
| Scoring engine | FR-10, FR-14, FR-15, NFR-08 | ✅ **Done**, defects D1, D2 and D3 fixed |
| Audit log | FR-22 | ✅ **Done** for jobs, policies, staff and applications |
| CV parser (text, sections, skills with excerpts, HR correction) | FR-06 – FR-08 | ✅ **Done** (PDF and DOCX; scanned CVs are reported, not read) |
| Fit classifier service: DeBERTa-v3-small + knowledge + evidence (final model), BERT-Tiny + Knowledge as fallback, SHA-256 checked, Good Fit review flag | FR-09, NFR-10 | ✅ **Done**; each model reproduces its recorded validation result ([check](evaluation/fr09_fit/), [experiments](experiments/)) |
| Skill assessments (MCQ graded by key, practical graded by HR rubric, time limit) | FR-11 – FR-13 | ✅ **Done** |
| Provisional and final scores, ranking with breakdown, HR decisions, hiring outcome | FR-10, FR-14 – FR-16, FR-20 | ✅ **Done** |
| Feedback drafts (anonymised; LLM if a key is set, otherwise a template) released only after HR approval | FR-17, FR-18 | ✅ **Done** |
| Analytics computed only from stored records | FR-21 | ✅ **Done** |

## 🚀 Run it

Requires Python 3.11 or newer.

```sh
cd backend
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-model.txt              # fit classifier (PyTorch, CPU); optional
python -m app.cli fetch-model                       # final fit model, 568 MB, checked by SHA-256; optional
python -m app.cli create-admin admin@hiremind.test 'AdminPass123'
uvicorn app.main:app --reload
```

- 📘 API documentation (try every endpoint): http://127.0.0.1:8000/docs
- 🖥️ The platform: http://127.0.0.1:8000/login.html (sign in with the admin account, add an HR account in Settings, or create a candidate account on the sign-in page)

By default the data is stored in SQLite (`backend/hiremind.db`). Settings go in `backend/.env` (copy
[`backend/.env.example`](backend/.env.example); the file is never committed): `DATABASE_URL` for PostgreSQL
(`docker compose up -d` starts one), and `ANTHROPIC_API_KEY` to have feedback drafts written by the LLM instead of the template.

🧪 **Tests:** `cd backend && pytest -q` (105 tests; 4 more run the real models when PyTorch is installed, 109 in total). On every push GitHub also runs a browser test of every screen and the
non-functional tests on PostgreSQL; the screenshots and `nfr_report.md` are published to the `test-results` branch.

## 📊 Non-functional results (latest run, with the final DeBERTa model)

| Test | Requirement | Target | Measured |
|---|---|---|---|
| PT-01 | NFR-01 | Dashboard p95 ≤ 2 s (10 users, 200 requests) | ✅ p95 1.2 s, 0 errors |
| PT-02 | NFR-02 | CV analysis p95 ≤ 120 s over 50 CVs | ✅ p95 0.74 s with the DeBERTa fit prediction, 50/50 parsed and predicted |
| PT-03 | NFR-03 | 100 simultaneous applications, none lost or duplicated | ✅ 100 stored, 100 unique |
| ST-01 | NFR-04 | No access outside role and ownership | ✅ 22 protected endpoints × anonymous / wrong role / other HR refused; forged, expired and tampered tokens refused |
| RT-01 | NFR-06 | Retries ≤ 2, invalid files rejected, data survives a restart | ✅ Passed |
| RP-01 | NFR-08 | Same inputs and policy give the same score | ✅ Passed |
| FT-01 | NFR-09 | 10 CV pairs differing in an irrelevant attribute | ✅ 0 differences in skills or score |
| UT-01 | NFR-05 | 4 of 5 users finish a task in 5 minutes, SUS reported | ✅ Met: 5 of 5 participants finished every task within 5 minutes (median 3 min). SUS mean **52** (45–60), below the usual average of 68: users found it somewhat complex ([results](evaluation/ut01_usability/results/UT-01_results.md)) |
| AT-01 | NFR-07 | Skill extraction micro-F1 ≥ 0.85 on 30 annotated CVs | ⚠️ Done, target not met: micro-F1 **0.697** (precision 0.969, recall 0.544; two annotators, agreement 0.878). The parser rarely invents skills but misses implied and soft skills ([results](evaluation/at01_extraction/results/AT-01_results.md)) |

## 🧮 How a candidate is scored

| Component | Evidence | Who provides it |
|---|---|---|
| `tech` | Share of the job's required skills found in the CV | CV parser (HR can correct) |
| `exp`, `edu`, `soft` | Experience, education, soft skills, 0-100 | HR, from the CV evidence |
| `ver` | Mean score of the assigned skill assessments | Assessments |

The score is the weighted mean of the components that have evidence, using the job's latest policy.
It is *provisional* while any weighted component is not assessed and *final* when all are present.
## 🤖 The fit classifier (FR-09)

Every experiment behind this classifier, from the CS4085 model to the final DeBERTa model, is in
[`experiments/`](experiments/) with all results in [`experiments/RESULTS.md`](experiments/RESULTS.md).

The classifier reads the CV text and the job text and gives P(No Fit), P(Potential Fit) and P(Good Fit). HR sees these
in the Candidates screen **as evidence only: they are not part of the score and never reject anyone.** Two models are
listed in [`fit_model.json`](backend/models/fit_model.json); the first that loads is used, and each prediction shows
which model made it.

| | Final model | Fallback |
|---|---|---|
| Model | DeBERTa-v3-small + Knowledge v1 + evidence selection, reviewed labels (D1), seed 46 | BERT-Tiny + Knowledge v1, seed 42 |
| Input | knowledge line in front of the job text; the CV and job sentences that hold requirements and evidence, within 512 tokens | knowledge line in front of the job text, 512 tokens |
| Weights | 568 MB, downloaded by `python -m app.cli fetch-model` | 17.6 MB, in [`backend/models/`](backend/models/) |
| Validation (mean of 8 seeds) | accuracy 57.23, Good Fit recall 39.45, macro-F1 49.73 | accuracy 56.79, Good Fit recall 36.72, macro-F1 48.61 |
| Test (run once) | accuracy 48.21, Good Fit recall 36.90, macro-F1 45.11, Potential recall 40.77 | accuracy 49.29, Good Fit recall 39.08, macro-F1 43.21, Potential recall 23.42 |
| HR review flag | P(Good Fit) ≥ 0.35 | P(Good Fit) ≥ 0.25 |

- 🏆 **Choice:** DeBERTa is the only setting that beat the knowledge model on validation (accuracy and Good Fit recall
  together, no other metric more than 2 points lower), and the supervisor adopted it. On test the two models are close;
  DeBERTa is more balanced across the three classes.
- 🔒 **Integrity:** weights are loaded only if their SHA-256 matches the model card.
- 🔁 **Same inputs as in training:** the input pipeline is a frozen copy of the training code
  ([`backend/app/fit_input/`](backend/app/fit_input/)). CI runs the platform's own code on the frozen validation split
  and checks that each model reproduces its recorded result ([`evaluation/fr09_fit/`](evaluation/fr09_fit/)).
- 🚩 **Good Fit review flag:** a candidate whose P(Good Fit) reaches the threshold is flagged "possible Good Fit ·
  review" even when another class is on top. Thresholds were chosen on validation only (reasons in the model card).
- 🧩 **Optional (NFR-10):** without `requirements-model.txt` the platform works and says why the classifier is
  unavailable; without the DeBERTa file it uses the fallback. The first run downloads the pinned tokenizers from
  Hugging Face.

## 🔌 Main API endpoints

| Method and path | Who | Purpose |
|---|---|---|
| `POST /api/auth/register` | anyone | Create a candidate account |
| `POST /api/auth/login` | anyone | Get an access token |
| `POST /api/auth/staff` | admin | Create an HR or admin account |
| `POST /api/jobs`, `PATCH /api/jobs/{id}` | HR (owner) | Create or edit a job |
| `POST /api/jobs/{id}/publish`, `/close` | HR (owner) | Open or close applications |
| `POST /api/jobs/{id}/policies` | HR (owner) | Save new scoring weights as a new version |
| `POST /api/jobs/{id}/applications` | candidate | Apply with one PDF or DOCX CV |
| `GET /api/applications/mine` | candidate | Application status |
| `GET /api/jobs/{id}/applications` | HR (owner) | Applications for a job |
| `GET /api/applications/{id}/cv` | owner HR or the candidate | Download the CV (private) |
| `GET /api/applications/{id}/parsed` | HR (owner) | Extracted text, sections and skills with their source sentence |
| `PATCH /api/applications/{id}/parsed` | HR (owner) | Correct text or skills with a reason; the parser output is kept |
| `POST /api/applications/{id}/parse` | HR (owner) | Run the parser again |
| `POST /api/jobs/{id}/assessments` | HR (owner) | Create an MCQ or practical assessment for a required skill |
| `POST /api/applications/{id}/assessments` | HR (owner) | Assign assessments to an applicant |
| `GET /api/applications/{id}/assessments` | HR (owner) or the candidate | Attempts and results (candidates never see the answer key) |
| `POST /api/attempts/{id}/start`, `/submit` | candidate | Timed attempt; late attempts are recorded as *not assessed* |
| `POST /api/attempts/{id}/grade` | HR (owner) | Grade a practical answer with its rubric |
| `PUT /api/applications/{id}/ratings` | HR (owner) | Rate experience, education and soft skills (0-100) from the CV evidence |
| `POST /api/applications/{id}/evaluate` | HR (owner) | Provisional score, or final when all evidence exists; history kept |
| `GET /api/jobs/{id}/ranking` | HR (owner) | Ranked candidates, ties share a rank, full breakdown |
| `POST /api/applications/{id}/decision` | HR (owner) | Advance, hold or reject, with a reason (never automatic) |
| `POST /api/applications/{id}/outcome` | HR (owner) | Final hiring outcome |
| `POST /api/applications/{id}/feedback` | HR (owner) | Draft feedback from an anonymised summary |
| `POST /api/feedback/{id}/approve`, `/release` | HR (owner) | Approve (or edit) the draft, then release it |
| `GET /api/applications/{id}/feedback` | HR (owner) or the candidate | Candidates see only released feedback |
| `POST /api/scoring/preview` | HR | Score for given components and weights |
| `GET /api/applications/{id}/fit`, `POST …/fit` | HR (owner) | Fit prediction, or run it again |
| `GET /api/model/status` | HR | Is the classifier loaded, and if not why |
| `GET /api/audit` | admin | Audit log |

## 🗂️ Structure

```
frontend/              screens (HTML, CSS, JavaScript): sign-in, 10 HR screens, candidate portal
e2e/                   browser test that walks every screen and saves screenshots
nfr/                   load, concurrency and restart tests
evaluation/            FR-09 model check; kits for the tests that need people: UT-01 usability, AT-01 skill extraction accuracy; demo data; LLM API check
docs/screenshots/      screenshots of every screen (demo data, final model)
deliverables/          final report, presentation (PPTX and PDF), the two demo videos and the cinematic videos
dataset/               the frozen data split (IDs only), the reviewed labels and the download script
experiments/           every fit-classifier experiment, one folder each, from CS4085 M0 to the final DeBERTa (RESULTS.md)
backend/app/
  main.py              FastAPI application
  models.py            database tables (one per entity of the ERD)
  security.py          password hashing, tokens, role checks
  parser.py, skills.py CV parser and skill vocabulary
  scoring.py           scoring engine (D1-D3 fixed)
  fit_model.py         fit classifier service (FR-09)
  audit.py             audit log
  feedback_writer.py   anonymised feedback drafts (LLM or template)
  routers/             auth, jobs, applications, assessments, evaluations, feedback, admin endpoints
backend/models/        fit model weights (fallback and CS4085 M0; DeBERTa downloaded) and model card
backend/app/fit_input/ frozen input pipeline of the fit model (knowledge line, evidence selection)
backend/tests/         automated tests (TC-01 to TC-08, TC-10 to TC-18, TC-20, D1-D5, ST-01, NFR-08, FR-22)
docker-compose.yml     local PostgreSQL
```

## 🐞 Defects from the midterm and their fixes

| ID | Defect | Fix | Test |
|---|---|---|---|
| D1 | Missing assessment counted as zero | Stored as *not assessed* and excluded; the final score needs all evidence | `test_d1_*`, `test_fr14_*` |
| D2 | Equal scores got different ranks | Ties share a rank (1, 2, 2, 4) | `test_d2_*` |
| D3 | Zero total weight gave NaN | Rejected by the server | `test_tc04_*`, `test_d3_*` |
| D4 | Analysis started without a file | Upload rejected without a non-empty file | `test_d4_*` |
| D5 | DOC files accepted | Only PDF and DOCX, checked by extension and content | `test_d5_*` |
