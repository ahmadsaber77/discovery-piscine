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
applications. You are passionate about explaining complex
technical developments in a clear and accessible way,
helping readers understand how technology shapes the world.
```

### USER_PROMPT_SERIOUS

```text
Here is the event I want you to cover:

A new artificial intelligence tool has been developed
to help university students understand complex programming
concepts. The tool can explain code step by step, identify
errors, and suggest improvements. Several students who
tested the tool said that it helped them understand difficult
topics more easily. However, some educators believe that
students should learn programming fundamentals themselves
instead of relying too much on AI tools. The debate about
the role of AI in education is growing.

Write a complete journalistic article about this event. Include:
- A punchy, specific title
- An introduction of 2 to 3 sentences that hooks the reader
- A body of 3 to 4 short paragraphs that tell the full story
- A closing quote from someone involved in the event,
  clearly presented as illustrative rather than a real quotation.

Tone: serious. Match my journalist persona exactly.
Use only the information provided and do not invent facts.

STRICT FACTUAL RULES:
- Use only facts explicitly stated in the event description.
- Do not invent dates, locations, prototypes, statistics,
  developers, institutions, or additional events.
- Do not present fictional statements as real quotations.
- If an illustrative closing quote is used, label it clearly.
- Output plain text only. Do not use Markdown symbols
  such as **, *, or #.
- Do not write section labels such as Title, Introduction,
  or Body.
```

### USER_PROMPT_SATIRICAL

```text
Here is the same event, to be rewritten as dry, deadpan satire:

A new artificial intelligence tool has been developed
to help university students understand complex programming
concepts. The tool can explain code step by step, identify
errors, and suggest improvements. Several students who
tested the tool said that it helped them understand difficult
topics more easily. However, some educators believe that
students should learn programming fundamentals themselves
instead of relying too much on AI tools. The debate about
the role of AI in education is growing.

Write a complete journalistic article about this event
in a dry, deadpan satirical tone.

Keep all the same facts. Include:
- A satirical title
- An introduction of 2 to 3 sentences in a dry, ironic register
- A body of 3 to 4 short paragraphs that retell the same story
  with subtle absurdist detachment
- A closing illustrative quote, clearly not presented as
  a real quotation.

The satire comes from tone and framing only.
Do not change facts or invent events, people, or statistics.

STRICT FACTUAL RULES:
- Use only facts explicitly stated in the event description.
- Do not invent dates, locations, prototypes, statistics,
  developers, institutions, or additional events.
- Do not present fictional statements as real quotations.
- If an illustrative closing quote is used, label it clearly.
- Output plain text only. Do not use Markdown symbols
  such as **, *, or #.
- Do not write section labels such as Title, Introduction,
  or Body.
```

## What Changed?

The serious prompt produces a professional journalistic article, while the satirical prompt uses dry humor and irony to present the same event.

Both prompts use the same facts and journalist persona. The main difference is the writing tone and framing.

## Three Prompt Engineering Tips

1. Define the journalist persona clearly to maintain a consistent writing style.
2. Specify the article structure, including title, introduction, body, and closing quote.
3. Add strict factual rules to reduce invented information and improve reliability.

## Observations

Using two API calls allowed me to generate two different versions of the same story. I learned that changing the user prompt can significantly affect the tone and presentation while keeping the same system prompt.

The serious version was professional and informative, while the satirical version used irony and dry humor. I also learned that strict instructions can reduce hallucinations, although AI-generated content still requires human review.
