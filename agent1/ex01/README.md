# Format Tests

## Candidate Profile

- **Name:** Sophie Bernard
- **Experience:** 3 years as Customer Support Manager
- **Skills:** Conflict resolution, CRM tools, English (fluent)
- **Education:** Bachelor in Business Administration

---

## Test 1 — Labeled Fields

**System Prompt:**

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

**Result:**

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience.

STRENGTHS: Skilled in conflict resolution, CRM tools, and fluent English, with a Bachelor's degree in Business Administration.

WATCH OUT: No information is provided about team size, leadership experience, or measurable performance results.

---

## Test 2 — Bullet List

**System Prompt:**

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

**Result:**

- Sophie Bernard has 3 years of experience as a customer support manager.
- Skilled in conflict resolution, CRM tools, and fluent English.
- Holds a Bachelor's degree in Business Administration.

---

## Test 3 — One-Line Verdict

**System Prompt:**

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.

**Result:**

SHORTLIST: Sophie has 3 years of customer support management experience and relevant skills in conflict resolution, CRM tools, and English.

---

## Recommendation

I recommend the labeled fields format because consistent field names make candidate information easier to extract programmatically and more reliable for ATS software.

It also separates candidate information into clear categories, making it easier for recruiters to review and compare candidates.