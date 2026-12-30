# Exercise 03 — Format Robustness

## Format Robustness

### 1. Format Breaking

In the latest execution, none of the three candidates broke the requested formats. All labeled cards followed the required field structure, and all plain prose cards used natural sentences without labels or bullet points. This shows that the updated system prompts handled the three different profiles consistently.

### 2. Incomplete Candidate Profile

Candidate 3 had no usable candidate information. The labeled prompt returned "Not provided" for the missing fields, while the prose prompt explained that there was insufficient information to assess the candidate. Neither version invented candidate qualifications or experience.

### 3. Adapting the Prose Prompt

The prose prompt instructs the model to integrate the recruiter assessment naturally into the final sentence. It also explicitly prohibits labels, headings, and bullet points. The assessment should be written as part of the paragraph rather than introduced with a label such as "Recruiter verdict:".

### 4. Comparison

The labeled format provides predictable field names, making it easier to process programmatically. Plain Prose is more natural to read, but requires careful instructions to prevent the model from adding labels or changing the requested structure.