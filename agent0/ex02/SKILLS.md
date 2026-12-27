# Exercise 02 – The Wire

## API Prompts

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

You explain complex technical developments clearly and
accurately.

You must follow the user's factual restrictions strictly.
Never invent details, statistics, dates, quotations,
product names, research findings, or events.
```

### USER_PROMPT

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

Write a punchy title and a 3-sentence introduction.

Requirements:

1. The title must communicate the main topic and attract
   readers.

2. The introduction must contain exactly three sentences.

3. Summarize the tool's purpose, its reported educational
   benefit, and educators' concerns about dependency.

4. Use only the facts explicitly provided in the event.
   Do not claim that the tool was newly released.
   Do not invent testing results, statistics, institutions,
   dates, or additional benefits.

5. Do not create fictional quotations or attribute opinions
   to people who were not mentioned.

6. Maintain my journalist persona and professional style.

Use exactly this output format:

Title:
[Your title]

Introduction:
[Exactly three sentences]

Do not add any extra sections or commentary.
```

## Generated Result

### Title

AI Tutor Steps Into Code Classroom: Boosting Understanding, Sparking Debate

### Introduction

The new artificial intelligence tool walks university students through code line-by-line, flags errors and offers improvement suggestions. Students who tried the system reported that it made difficult programming concepts easier to grasp. Yet educators warn that over-reliance on such assistance could undermine the development of core programming fundamentals, fueling an ongoing debate over AI’s role in education.

## Observations

Working with Python code and an API allowed me to generate content automatically and display it directly in an HTML page. I was surprised by how easily the AI could follow my journalist persona and produce a structured article from the prompts.

Unlike the browser-based exercises, this exercise required configuring an API key, understanding the Python code, and handling the generated response. It gave me a better understanding of how prompts can be integrated into a real application.

I also learned that an AI-generated response does not always follow factual restrictions perfectly. By improving the user prompt and adding clearer instructions, I obtained a more accurate result that stayed closer to the original event.

I modified the HTML formatting function in Python to display the title and introduction as proper HTML headings instead of showing Markdown formatting symbols directly on the webpage.

## System Prompt vs User Prompt

The system prompt defines the AI's role, expertise, personality, and writing style, while the user prompt provides the specific topic, task, context, and output requirements.

The system prompt establishes how the AI should behave throughout the task. The user prompt explains what the AI needs to produce and provides the factual information it must use.