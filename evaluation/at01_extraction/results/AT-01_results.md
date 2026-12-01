# AT-01 results (NFR-07): skill extraction accuracy

**Run on 1 December 2026.** Result: **micro-F1 0.697** (precision 0.969, recall 0.544). The NFR-07 target of
micro-F1 ≥ 0.85 is **not met**.

## How the test was done

- **30 CVs:** 24 from the training split, already read by hand during the supervisor's plan (step B2), and 6 from the
  test split chosen by `select_cvs.py` (seed 42). Only file names and skill names are kept here, no CV text.
- **Two annotators, independently:** each listed the skills from the platform's skill list that the CV shows, without
  seeing the other's sheet or the parser output. Agreement before discussion: pairwise F1 **0.878**.
- **Adjudication:** every difference (88 decisions) was discussed and recorded; the agreed list is the gold standard.
- **Scoring:** `score_extraction.py` runs the platform's CV parser (`backend/app/parser.py`) on the 30 files and
  compares its skills with the gold standard.

## What the result means

- **High precision (0.969):** when the parser reports a skill, it is almost always right (7 wrong out of 224). It does
  not invent skills.
- **Low recall (0.544):** it missed 182 of the 399 gold skills.
  - **120 misses are inferred skills:** the skill name does not appear in the CV. The annotators inferred it from the
    description (for example teamwork from "collaborated with teams"). Most are soft skills: teamwork 20, problem
    solving 19, leadership 14. The keyword-based parser only finds skills that are written.
  - **62 misses are written but not counted:** some skills ("communication", "sales", "oracle", "C") are only counted
    inside a skills section, to avoid false matches, and "testing" needs a specific phrase such as "unit testing".
- **Secondary analysis, for explanation only (not the NFR-07 measure):** counting only gold skills that are written in
  the CV, recall is 0.778 and micro-F1 is 0.863. The official result stays 0.697, because the gold standard was fixed
  before scoring.

Planned improvement (future work): detect implied and soft skills, for example with a language model or a trained
extractor, and relax the section-only rules, then measure again on 30 new CVs.

---

## Full scoring report

CVs: 30 · gold skills: 399 · parser skills: 224

| Measure | Value |
|---|---|
| True positives | 217 |
| False positives | 7 |
| False negatives | 182 |
| Micro precision | 0.969 |
| Micro recall | 0.544 |
| **Micro-F1** | **0.697** |
| NFR-07 target (≥ 0.85) | not met |

Agreement between the two annotators before discussion (pairwise F1): 0.878

## Most missed skills (false negatives)

- communication: 25
- problem solving: 20
- teamwork: 20
- testing: 14
- leadership: 14
- sales: 10
- data analysis: 9
- project management: 9
- c: 8
- oracle: 8

## Most frequent wrong skills (false positives)

- marketing: 3
- tableau: 1
- networking: 1
- crm: 1
- leadership: 1

## Per CV

| CV | Gold | Parser | Missed | Extra |
|---|---|---|---|---|
| cv01.docx | 8 | 4 | communication, data analysis, problem solving, teamwork, testing | tableau |
| cv02.docx | 9 | 2 | accounting, communication, data analysis, english, problem solving, sales, teamwork | — |
| cv03.docx | 17 | 12 | angular, c, communication, problem solving, project management, testing | networking |
| cv04.docx | 12 | 6 | communication, customer service, leadership, problem solving, project management, teamwork | — |
| cv05.docx | 5 | 0 | leadership, problem solving, project management, teamwork, testing | — |
| cv06.docx | 19 | 12 | bash, c, communication, data visualization, oracle, problem solving, project management, testing | marketing |
| cv07.docx | 10 | 3 | communication, english, leadership, problem solving, sales, teamwork, time management | — |
| cv08.docx | 8 | 2 | communication, data analysis, english, excel, problem solving, teamwork | — |
| cv09.docx | 14 | 8 | c, communication, leadership, problem solving, teamwork, testing | — |
| cv10.docx | 9 | 4 | communication, data visualization, leadership, oracle, teamwork | — |
| cv11.docx | 17 | 12 | communication, oracle, teamwork, testing, ui/ux | — |
| cv12.docx | 9 | 4 | communication, data analysis, leadership, sales, teamwork | — |
| cv13.docx | 14 | 5 | communication, customer service, docker, leadership, linux, networking, oracle, project management, teamwork | — |
| cv14.docx | 4 | 1 | communication, problem solving, teamwork | — |
| cv15.docx | 37 | 30 | c, communication, cybersecurity, oracle, problem solving, teamwork, testing | — |
| cv16.docx | 15 | 11 | bash, computer vision, javascript, nlp, sales | crm |
| cv17.docx | 17 | 12 | data analysis, data visualization, javascript, machine learning, sales | — |
| cv18.docx | 26 | 16 | angular, c, communication, computer vision, english, leadership, mysql, networking, sales, ui/ux | — |
| cv21.docx | 9 | 4 | accounting, communication, data analysis, problem solving, sales, teamwork | marketing |
| cv22.docx | 18 | 14 | communication, hadoop, leadership, testing | — |
| cv24.docx | 8 | 2 | communication, data analysis, leadership, problem solving, teamwork, testing | — |
| cv25.docx | 10 | 4 | communication, data analysis, leadership, sales, teamwork, time management | — |
| cv27.docx | 8 | 2 | accounting, communication, leadership, problem solving, sales, teamwork | — |
| cv29.docx | 8 | 4 | communication, data analysis, problem solving, project management | — |
| cv31.docx | 10 | 4 | communication, critical thinking, problem solving, project management, statistics, testing, time management | leadership |
| cv32.docx | 16 | 12 | bash, cybersecurity, oracle, teamwork | — |
| cv33.docx | 6 | 2 | c, problem solving, teamwork, testing | — |
| cv34.docx | 21 | 13 | angular, communication, oracle, problem solving, project management, teamwork, testing, ui/ux | — |
| cv35.docx | 24 | 15 | c, communication, data visualization, leadership, oracle, problem solving, project management, r, testing, time management | marketing |
| cv36.docx | 11 | 4 | c, communication, leadership, networking, problem solving, sales, testing | — |