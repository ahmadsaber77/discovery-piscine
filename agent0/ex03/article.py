#!/usr/bin/env python3

import os
import sys
import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

TEMPERATURE = 0.3
MAX_TOKENS = 1200

HTML_OUTPUT_FILE = "index.html"
PLACEHOLDER_SERIOUS = "<!-- AI_OUTPUT_SERIOUS -->"
PLACEHOLDER_SATIRICAL = "<!-- AI_OUTPUT_SATIRICAL -->"


# ============================================================
# HTML Template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Newsroom — Front Page</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .editions-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 1rem;
        }
        .edition-label {
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: #888;
            margin-bottom: 0.5rem;
        }
        @media (max-width: 768px) {
            .editions-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">AI-Generated Press</p>
            <h1 class="publication-name">The Newsroom</h1>
            <p class="publication-tagline">Powered by prompts. Written by you.</p>
        </div>
    </header>

    <div class="editions-grid">

        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Breaking News</span>
                <span class="article-date" id="article-date-serious"></span>
            </div>
            <p class="edition-label">Serious Edition</p>
            <div class="article-body">
                <!-- AI_OUTPUT_SERIOUS -->
            </div>
        </article>

        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Satirical Section</span>
                <span class="article-date" id="article-date-satirical"></span>
            </div>
            <p class="edition-label">Satirical Edition</p>
            <div class="article-body">
                <!-- AI_OUTPUT_SATIRICAL -->
            </div>
        </article>

    </div>

    <footer class="site-footer">
        <p>Agentic 0x0 &mdash; Hello, World! &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const opts = {
            weekday: "long",
            year: "numeric",
            month: "long",
            day: "numeric"
        };
        const dateStr = new Date().toLocaleDateString("en-GB", opts);
        document.getElementById("article-date-serious").textContent = dateStr;
        document.getElementById("article-date-satirical").textContent = dateStr;
    </script>

</body>
</html>
"""


# ============================================================
# Load .env file
# ============================================================

def load_env() -> None:
    """
    Read key=value pairs from a .env file.
    Looks for .env in the script directory or parent directory.
    """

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
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                print(
                    f"  [WARNING] .env line {line_number} "
                    "is not a valid key=value pair. Skipping."
                )
                continue

            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""

    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key:
        print()
        print("  [ERROR] GROQ_API_KEY is not set.")
        print()
        print("  Open the .env file and add:")
        print("    GROQ_API_KEY=your_actual_key")
        print()
        sys.exit(1)

    if key == "your_key_here":
        print()
        print("  [ERROR] You are still using the placeholder API key.")
        print()
        print("  Replace 'your_key_here' with your real key.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send prompts to an AI model via Groq.
    Return the response as a plain string.
    """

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

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()

    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")

        elif status == 429:
            print()
            print("  [ERROR] Too many requests (HTTP 429).")
            print("  Wait 60 seconds and try again.")

        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")

        print()
        sys.exit(1)

    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Inject result into index.html
# ============================================================

def inject_into_html(
    content: str,
    placeholder: str,
    html_file: str = HTML_OUTPUT_FILE
) -> None:
    """
    Replace a placeholder in index.html with formatted content.
    Each non-empty line becomes a paragraph.
    """

    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    import html as html_module

    formatted = "\n".join(
        f"            <p>{html_module.escape(line.strip())}</p>"
        if line.strip()
        else "            <br>"
        for line in content.split("\n")
    )

    html = html.replace(placeholder, formatted)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  Result injected into '{html_file}'.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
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

Your responsibility is to explain technological developments
clearly without inventing information or misleading readers.
"""


USER_PROMPT_SERIOUS = """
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
"""


USER_PROMPT_SATIRICAL = """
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
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":

    load_env()

    # Regenerate index.html from the template.
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)

    print()
    print("  === Generating serious version (call 1 of 2) ===")

    serious_result = call_ai(
        SYSTEM_PROMPT,
        USER_PROMPT_SERIOUS
    )

    inject_into_html(
        serious_result,
        PLACEHOLDER_SERIOUS
    )

    print()
    print("  === Generating satirical version (call 2 of 2) ===")

    satirical_result = call_ai(
        SYSTEM_PROMPT,
        USER_PROMPT_SATIRICAL
    )

    inject_into_html(
        satirical_result,
        PLACEHOLDER_SATIRICAL
    )

    print()
    print(f"  Both versions injected. Open '{HTML_OUTPUT_FILE}' in your browser.")
    print()
