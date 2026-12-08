# LLM API check

`HireMind_API_Test.ipynb` checks that a Claude API key works before it is used for feedback drafts (FR-17): it asks
for the key with a hidden prompt (the key is never saved in the notebook) and sends one short test message to
`claude-haiku-4-5-20251001`, the model set in `backend/.env.example`. The platform result of the same check is in
[`docs/screenshots/11_feedback_llm.png`](../../docs/screenshots/11_feedback_llm.png) (drafts marked "drafted by
claude-haiku-4-5") and [`13_candidate_portal.png`](../../docs/screenshots/13_candidate_portal.png) (the released text).
