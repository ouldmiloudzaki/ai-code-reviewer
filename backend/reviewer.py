"""Core code-review logic.

Sends the user's code to a Groq-hosted LLM and asks for a structured JSON
review (summary, quality score, and a list of findings). If no GROQ_API_KEY is
configured, a clear demo response is returned instead so the app still runs.
"""

from __future__ import annotations

import json
import os

MODEL = "llama-3.3-70b-versatile"
MAX_CODE_CHARS = 15000

SYSTEM_PROMPT = """You are a senior software engineer doing a code review.
Analyze the submitted code for bugs, security issues, performance problems,
and readability. Be precise and constructive.

Respond with ONLY a valid JSON object, no markdown, matching this schema:
{
  "language": "the detected programming language",
  "score": <integer 0-100 overall code-quality score>,
  "summary": "a 1-2 sentence overall assessment",
  "findings": [
    {
      "severity": "critical" | "warning" | "suggestion",
      "title": "short title of the issue",
      "line": <integer line number or null>,
      "description": "what the problem is",
      "suggestion": "how to fix it"
    }
  ]
}
Order findings by severity (critical first). If the code is clean, return an
empty findings list and a high score."""


def _demo_review(code: str) -> dict:
    """Returned when no API key is set, so the UI is still fully functional."""
    return {
        "language": "unknown (demo mode)",
        "score": 72,
        "summary": "Demo mode — set a GROQ_API_KEY to get a real AI review. "
                   "This is sample output showing how findings are displayed.",
        "findings": [
            {
                "severity": "warning",
                "title": "Demo mode active",
                "line": None,
                "description": "No GROQ_API_KEY was found in the environment, so "
                               "the app is returning example data instead of a real review.",
                "suggestion": "Copy backend/.env.example to backend/.env and add your "
                              "Groq API key, then restart the server.",
            },
            {
                "severity": "suggestion",
                "title": "Add input validation",
                "line": 1,
                "description": "Sample finding: user input should be validated before use.",
                "suggestion": "Check types and bounds early, and fail with a clear error.",
            },
        ],
        "demo": True,
    }


def review_code(code: str, language: str = "auto") -> dict:
    code = (code or "").strip()
    if not code:
        raise ValueError("No code provided.")
    code = code[:MAX_CODE_CHARS]

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return _demo_review(code)

    # Imported lazily so the app starts even if the package isn't installed yet.
    from groq import Groq

    client = Groq(api_key=api_key)
    lang_hint = "" if language == "auto" else f"\nThe language is {language}."
    completion = client.chat.completions.create(
        model=MODEL,
        temperature=0.2,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Review this code:{lang_hint}\n\n```\n{code}\n```"},
        ],
    )
    data = json.loads(completion.choices[0].message.content)

    # Normalize so the frontend can rely on the shape.
    data.setdefault("language", language if language != "auto" else "unknown")
    data.setdefault("score", 0)
    data.setdefault("summary", "")
    data.setdefault("findings", [])
    data["demo"] = False
    return data
