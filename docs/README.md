# 📚 Project documents

The documents submitted during Senior Project II, as submitted (not edited here). Some pages use the earlier working
name *SmartRecruit AI*; the platform is HireMind. What was finally built, and how it differs from these plans, is in the
main [README](../README.md).

## 🎤 Midterm (Phase 1, October 2026)

| Document | Contents |
|---|---|
| [HireMind_Midterm_Report.pdf](midterm/HireMind_Midterm_Report.pdf) | Phase 1 progress: interface prototype, the CS4085 fit classifier, initial tests, and the issues found (missing assessment counted as zero, tied ranks, zero total weight, 256-token input), which became defects D1–D5 fixed in Phase 2 |
| [HireMind_Midterm_Presentation.pdf](midterm/HireMind_Midterm_Presentation.pdf) | Midterm presentation slides |

## 📝 Assignments (requirements and design)

| Document | Contents | Used in this repository |
|---|---|---|
| [A1_Revised_Requirement_Analysis.pdf](assignments/A1_Revised_Requirement_Analysis.pdf) | Roles, the 22 functional requirements (FR01–FR22) with acceptance tests, the 10 non-functional requirements (NFR01–NFR10) | Every FR / NFR number in the README, the code and the tests |
| [A1_Design_Document.pdf](assignments/A1_Design_Document.pdf) | Use cases, domain classes, ERD and cardinalities, sequence diagrams, system architecture | Database tables (`backend/app/models.py`) and API structure |
| [A1_Gap_and_Correction_Report.pdf](assignments/A1_Gap_and_Correction_Report.pdf) | What was corrected from Senior Project I and why | |
| [A2_Architecture.pdf](assignments/A2_Architecture.pdf) | The layered architecture: presentation, API, AI and evaluation, data | Overall structure of `frontend/` and `backend/` |
