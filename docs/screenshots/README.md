# 📸 Platform screenshots

Taken on the running platform with the final DeBERTa fit model and the fictional demo data
(`evaluation/demo/seed_demo.py`). No real personal data. The API token visible in images 17–18 belongs to the fictional
demo HR account, works only on the local demo server and expires after two hours.

## 📊 Data Analyst job (full walk-through)

| File | Screen | What it shows |
|---|---|---|
| [01_login.png](data_analyst/01_login.png) | Sign in | Staff sign-in and candidate account creation |
| [02_dashboard.png](data_analyst/02_dashboard.png) | Dashboard | Applications, open jobs, mean score, items needing attention |
| [03_jobs.png](data_analyst/03_jobs.png) | Job Postings | The three published jobs and their required skills |
| [04_scoring_policy.png](data_analyst/04_scoring_policy.png) | Scoring & Ranking | Versioned HR weights and the ranking |
| [05a_screening.png](data_analyst/05a_screening.png) | CV Screening | Parsed CVs and the skills found, each with its source sentence |
| [05b_screening_evidence.png](data_analyst/05b_screening_evidence.png) | CV Screening | HR correction of the extracted evidence, with a reason |
| [06_candidates_fit.png](data_analyst/06_candidates_fit.png) | Candidates | Applicants with the fit prediction, score and decision |
| [07_fit_detail.png](data_analyst/07_fit_detail.png) | Candidates → Review | Fit probabilities from `M7_deberta_kev_D1_s46` (evidence only), HR ratings, final score breakdown |
| [08_verification.png](data_analyst/08_verification.png) | Skill Verification | SQL assessment and the graded attempts |
| [09_ranking.png](data_analyst/09_ranking.png) | Scoring & Ranking | Ranked candidates, provisional and final scores |
| [10_decision.png](data_analyst/10_decision.png) | Candidates | HR decision with its reason |
| [11_feedback_llm.png](data_analyst/11_feedback_llm.png) | Feedback | Draft written by the LLM from an anonymised summary, waiting for HR approval |
| [12_analytics.png](data_analyst/12_analytics.png) | Analytics | Score distribution, status counts, HR decisions, common skills |
| [13_candidate_portal.png](data_analyst/13_candidate_portal.png) | My applications | The candidate sees the released feedback |
| [16_api_docs.png](data_analyst/16_api_docs.png) | `/docs` | The API documentation |
| [17_api_success.png](data_analyst/17_api_success.png) | `GET /api/model/status` | Code 200; the DeBERTa model is loaded |
| [18_feedback_api.png](data_analyst/18_feedback_api.png) | `GET /api/applications/1/feedback` | Code 200; the feedback draft comes from the LLM |

## 🐍 Junior Python Developer job (HR steps done live)

| File | What it shows |
|---|---|
| [01_candidates.png](python_developer/01_candidates.png) | Applicants for the job |
| [02_candidate_review.png](python_developer/02_candidate_review.png) | Review of one applicant |
| [03_skill_verification.png](python_developer/03_skill_verification.png) | A new Python assessment, assigned and graded |
| [04_feedback_draft.png](python_developer/04_feedback_draft.png) | LLM feedback draft waiting for approval |
| [05_released_feedback.png](python_developer/05_released_feedback.png) | The feedback after HR approval and release |
| [06_candidate_portal.png](python_developer/06_candidate_portal.png) | The candidate's view |
