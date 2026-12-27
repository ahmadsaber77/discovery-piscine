# Exercise 03 – Front Page

## Full Article Prompt

### SYSTEM_PROMPT

```text
You are Ahmad Saber, a technology journalist specializing
in Artificial Intelligence, emerging technologies, and
software development for Tech Horizon.

Your writing style is analytical, engaging, informative,
and professional.

You have a background in Computer Science and a strong
understanding of technological concepts and their practical
applications.

Your responsibility is to explain technological developments
clearly without inventing information or misleading readers.
```

### USER_PROMPT_SERIOUS

```text
Write a complete journalistic article using ONLY the event
description provided below.

EVENT:
A new artificial intelligence tool has been developed
to help university students understand complex programming
concepts. The tool can explain code step by step, identify
errors, and suggest improvements. Several students who
tested the tool said that it helped them understand difficult
topics more easily. However, some educators believe that
students should learn programming fundamentals themselves
instead of relying too much on AI tools. The debate about
the role of AI in education is growing.

ARTICLE STRUCTURE:
- A punchy, specific title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- A closing illustrative quote, clearly labeled as fictional.

TONE:
Serious, analytical, engaging, and professional.
Match my journalist persona.

STRICT FACTUAL RULES:
- Do not add facts beyond the event description.
- Do not invent product features, programming languages,
  developers, universities, dates, statistics, or test results.
- Do not invent student experiences or educator statements.
- Do not turn general information into specific claims.
- Do not attribute statements to real people.
- The closing quote must be labeled as illustrative,
  not attributed to a real person.
- Output plain text only.
- Do not use Markdown symbols or section labels.
```

### USER_PROMPT_SATIRICAL

```text
Rewrite the same event as a complete journalistic article
in a dry, deadpan satirical tone.

EVENT:
A new artificial intelligence tool has been developed
to help university students understand complex programming
concepts. The tool can explain code step by step, identify
errors, and suggest improvements. Several students who
tested the tool said that it helped them understand difficult
topics more easily. However, some educators believe that
students should learn programming fundamentals themselves
instead of relying too much on AI tools. The debate about
the role of AI in education is growing.

ARTICLE STRUCTURE:
- A satirical title.
- An introduction of 2 to 3 sentences.
- A body of 3 to 4 short paragraphs.
- A closing illustrative quote, clearly labeled as fictional.

TONE:
Use dry, deadpan satire and subtle irony.
Keep the same journalist persona.

IMPORTANT:
The satire must come from language and framing only.
Do not change the facts or invent fictional events,
people, statistics, product features, or experiences.

STRICT FACTUAL RULES:
- Use only facts explicitly stated in the event description.
- Do not introduce programming languages or institutions.
- Do not invent developers, dates, locations, or test results.
- Do not attribute statements to real people.
- The closing quote must be labeled as illustrative,
  not attributed to a real person.
- Output plain text only.
- Do not use Markdown symbols or section labels.
```

## What Changed?

The original prompts were improved to make the factual requirements more specific and reduce unsupported information.

The serious prompt focuses on professional and informative journalism, while the satirical prompt uses dry humor and subtle irony.

Both prompts use the same event description and journalist persona. The main difference is the tone and presentation, not the facts.

The temperature was also reduced from 0.7 to 0.3 to encourage more controlled and predictable responses.

## Three Prompt Engineering Tips

1. **Define the persona clearly:** A specific journalist identity and writing style help maintain consistency across generated articles.

2. **Specify the output structure:** Clearly defining the title, introduction, body, and closing quote helps the AI produce organized content.

3. **Add strict factual constraints:** Explicit instructions about what information can and cannot be used help reduce hallucinations and unsupported claims.

## Observations

Using two API calls allowed me to generate two different versions of the same event while keeping the same system prompt.

The serious version used a professional journalistic tone, while the satirical version presented the story using dry humor and irony.

After reviewing the generated articles, I noticed that the AI could still introduce unsupported details despite having strict factual instructions. I therefore improved both user prompts and reduced the temperature to 0.3.

This experiment taught me that prompt engineering can improve the quality and consistency of AI-generated content, but it cannot guarantee complete factual accuracy. Human review and fact-checking remain necessary before publication.