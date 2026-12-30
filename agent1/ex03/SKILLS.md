# AI Agent Academy — Exercise 03

## Chosen Approach

Using a separate system prompt helps control the AI's role, writing style, and output structure. This matters because a fixed system prompt produces more consistent candidate summaries when processing many profiles, making the results easier for HR teams and ATS software to handle.

## Chosen Format

I chose the labeled fields format because consistent field names make candidate information easier to extract programmatically and more reliable for ATS software.

The selected format uses these exact fields:

- CANDIDATE: Candidate's full name.
- ROLE: Current or last job title.
- SKILLS: Up to three relevant skills.
- RECRUITER VERDICT: One concise sentence evaluating the candidate based only on the provided information.

This structure makes the output consistent and easier for HR teams to review and process.

## First Card Prompts

**System Prompt:**

```text
You are an experienced HR recruiter at a technology company.

Analyze the candidate profile and create a concise, structured candidate card.

Always follow this exact format:

CANDIDATE: Candidate's full name
ROLE: Current or last job title
SKILLS:
- First relevant skill
- Second relevant skill
- Third relevant skill
RECRUITER VERDICT: One concise sentence evaluating the candidate based only on the provided information.

Rules:
- Include a maximum of 3 skill bullet points.
- Keep the recruiter verdict to exactly one sentence.
- Use only information provided in the candidate profile.
- Never invent missing information.
- If information is unavailable, write "Not provided".
- Do not add introductions, conclusions, or extra sections.
```

**User Prompt Template:**

```text
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

Without a system prompt, the AI may produce inconsistent candidate cards with different structures and levels of detail. It may also add unnecessary information or fail to follow the required format, making the results harder to process automatically.

## Robustness Rules

1. Never invent missing candidate information. Use "Not provided" when information is unavailable.
2. Maintain the same labeled structure for every candidate, including incomplete profiles.
3. In plain prose format, preserve the same information while avoiding labels, headings, and bullet points.