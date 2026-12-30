# Exercise 01 — Format as a Constraint

## Format Tests

Using a separate system prompt helps control the AI's role, writing style, and output structure. This matters because a fixed system prompt produces more consistent candidate summaries when processing many profiles, making the results easier for HR teams and ATS software to handle.


## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose the labeled fields format because consistent field names make candidate information easier to extract programmatically and more reliable for ATS software.
