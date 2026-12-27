
#!/usr/bin/env python3
"""
Exercise 02 — The Wire

This script:
  1. Loads your API key from the .env file
  2. Sends your prompts to an AI model via Groq
  3. Injects the result into index.html

Usage:
    python3 article.py
"""

import os
import sys
import json
import html
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

TEMPERATURE = 0.3
MAX_TOKENS = 800

HTML_OUTPUT_FILE = "index.html"
HTML_PLACEHOLDER = "<!-- AI_OUTPUT -->"


# ============================================================
# HTML Template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Newsroom</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">AI-Generated Press</p>
            <h1 class="publication-name">The Newsroom</h1>
            <p class="publication-tagline">Powered by prompts. Written by you.</p>
        </div>
    </header>

    <main class="container">
        <article class="article-card">

            <div class="article-meta">
                <span class="article-section">Breaking News</span>
                <span class="article-date" id="article-date"></span>
            </div>

            <div class="article-body">
                <!-- AI_OUTPUT -->
            </div>

        </article>
    </main>

    <footer class="site-footer">
        <p>Agentic 0x0 &mdash; Hello, World! &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const dateEl = document.getElementById("article-date");
        if (dateEl) {
            const now = new Date();
            dateEl.textContent = now.toLocaleDateString("en-GB", {
                weekday: "long",
                year: "numeric",
                month: "long",
                day: "numeric"
            });
        }
    </script>

</body>
</html>
"""


# ============================================================
# Load .env file
# ============================================================

def load_env() -> None:
    """Load environment variables from a .env file."""

    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)

    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None

    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print("\n[ERROR] .env file not found.")
        print("Create a .env file containing:")
        print("GROQ_API_KEY=your_key_here")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Retrieve and validate the Groq API key."""

    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print("\n[ERROR] A valid GROQ_API_KEY is required.")
        print("Check your .env file.")
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Send system and user prompts to Groq and return the response."""

    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt.strip()
            },
            {
                "role": "user",
                "content": user_prompt.strip()
            },
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    request = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print("\nSending your prompt to the AI...")

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()

    except urllib.error.HTTPError as error:
        print(f"\n[ERROR] HTTP {error.code}")
        print(error.read().decode("utf-8"))
        sys.exit(1)

    except OSError:
        print("\n[ERROR] Could not connect to api.groq.com.")
        print("Check your internet connection.")
        sys.exit(1)

    print("Response received.\n")

    return content


# ============================================================
# Format AI response as HTML
# ============================================================

def format_article(content: str) -> str:
    """Convert the AI response into properly formatted HTML."""

    formatted_lines = []

    for line in content.splitlines():
        line = line.strip()

        if not line:
            continue

        clean_line = line.replace("**", "").strip()
        normalized = clean_line.lower().rstrip(":")

        if normalized == "title":
            formatted_lines.append("        <h2>Title</h2>")

        elif normalized == "introduction":
            formatted_lines.append("        <h3>Introduction</h3>")

        else:
            safe_line = html.escape(clean_line)
            formatted_lines.append(f"        <p>{safe_line}</p>")

    return "\n".join(formatted_lines)


# ============================================================
# Inject result into index.html
# ============================================================

def inject_into_html(
    content: str,
    html_file: str = HTML_OUTPUT_FILE
) -> None:
    """Generate index.html and insert the formatted article."""

    formatted = format_article(content)

    updated_html = HTML_TEMPLATE.replace(
        HTML_PLACEHOLDER,
        formatted
    )

    with open(html_file, "w", encoding="utf-8") as file:
        file.write(updated_html)

    print(f"Result injected into '{html_file}'.")
    print("Open index.html in your browser to see your article.\n")


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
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
"""


USER_PROMPT = """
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
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    result = call_ai(
        SYSTEM_PROMPT,
        USER_PROMPT
    )

    inject_into_html(result)
