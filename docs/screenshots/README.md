# 📸 Platform screenshots

Taken on the running platform with the final DeBERTa fit model, the LLM feedback service and fictional demo data
(one Junior Python Developer job, four applicants). No real personal data.

- **9 December 2026 (images 02, 05a, 05b, 06–09, 11–13):** the demo candidate Lina Hassan, from application and skill
  test to the final score of 70 under policy version 2, the HR decision and the released feedback. This is the same run
  as the 2-minute demo video in [`deliverables/`](../../deliverables/).
- **8 December 2026 (images 01, 03, 04, 10, 16–18):** sign-in, the job, the first scoring policy, the decisions and the
  API. The API token visible in image 17 belongs to the fictional demo HR account, works only on the local demo server
  and expires after two hours.

| File | Screen | What it shows |
|---|---|---|
| [01_login.png](01_login.png) | Sign in | Staff sign-in and candidate account creation |
| [02_dashboard.png](02_dashboard.png) | Dashboard | Applications, open jobs, mean score, items needing attention |
| [03_jobs.png](03_jobs.png) | Job Postings | The published Junior Python Developer job and its required skills |
| [04_scoring_policy.png](04_scoring_policy.png) | Scoring & Ranking | HR weights saved as policy version 2, with the ranking |
| [05a_screening.png](05a_screening.png) | CV Screening | Parsed CVs and the skills found, each with its source sentence |
| [05b_screening_evidence.png](05b_screening_evidence.png) | CV Screening | HR correction of the extracted evidence, with a reason |
| [06_candidates_fit.png](06_candidates_fit.png) | Candidates | Applicants with the fit prediction, score, status and decision; Lina Hassan 70 final, advance |
| [07_fit_detail.png](07_fit_detail.png) | Candidates → Review | Fit probabilities from `M7_deberta_kev_D1_s46` (evidence only), HR ratings and the score breakdown (70, final, policy v2) |
| [08_verification.png](08_verification.png) | Skill Verification | The Python assessment, its assignment and the graded attempts (Lina 67) |
| [09_ranking.png](09_ranking.png) | Scoring & Ranking | Ranked applicants with provisional and final scores and the policy version used |
| [10_decision.png](10_decision.png) | Candidates | Decided applicants with HR's decision (8 December run) |
| [11_feedback_llm.png](11_feedback_llm.png) | Feedback | Drafts written by the LLM (claude-haiku-4-5) from an anonymised summary; Lina's feedback approved and released |
| [12_analytics.png](12_analytics.png) | Analytics | Score distribution, status counts, HR decisions, common skills |
| [13_candidate_portal.png](13_candidate_portal.png) | My applications | The candidate reads the released feedback |
| [16_api_docs.png](16_api_docs.png) | `/docs` | The API documentation |
| [17_api_success.png](17_api_success.png) | `GET /api/model/status` | Code 200; the DeBERTa model is loaded |
| [18_feedback_api.png](18_feedback_api.png) | `GET /api/model/status` | The full response body: DeBERTa is available, with no fallback |
