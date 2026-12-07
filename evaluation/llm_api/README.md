# LLM API check

`HireMind_API_Test.ipynb` checks that a Claude API key works before it is used for feedback drafts (FR-17): it asks
for the key with a hidden prompt (the key is never saved in the notebook) and sends one short test message to
`claude-haiku-4-5-20251001`, the model set in `backend/.env.example`. The platform result of the same check is in
[`docs/screenshots/data_analyst/11_feedback_llm.png`](../../docs/screenshots/data_analyst/11_feedback_llm.png) and
[`18_feedback_api.png`](../../docs/screenshots/data_analyst/18_feedback_api.png).
