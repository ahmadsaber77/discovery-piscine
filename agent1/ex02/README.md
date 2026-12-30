# Exercise 02 — First Card in Code

## User Prompt Template vs. User Prompt

Unlike the fixed `USER_PROMPT` in `article.py`, `USER_PROMPT_TEMPLATE` is a reusable template containing the `{candidate_profile}` placeholder, which is automatically replaced with the actual candidate profile before the request is sent to the AI. This allows the same template to process multiple candidate profiles consistently without manually rewriting the user prompt for each candidate.