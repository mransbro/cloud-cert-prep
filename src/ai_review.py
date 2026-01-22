"""AI review helpers for architect scenario responses."""

from __future__ import annotations

import os

from openai import OpenAI

from models import ArchitectScenario

DEFAULT_MODEL: str = "gpt-4o-mini"

# Return type: (review_text, used_model, error_message)
ReviewResult = tuple[str | None, str | None, str | None]


def review_architect_answer(
    scenario: ArchitectScenario,
    user_answer: str,
    model: str | None = None,
    api_key: str | None = None
) -> ReviewResult:
    """
    Review a user's free-form response with an AI model.

    Returns:
        (review_text, used_model, error_message)
    """
    if not user_answer.strip():
        return None, None, "No response provided. Skipping AI review."

    api_key = api_key or os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None, None, "OPENAI_API_KEY not set. Skipping AI review."

    used_model = model or os.getenv("OPENAI_MODEL", DEFAULT_MODEL)

    system_prompt = (
        "You are a principal cloud architect reviewing a colleague's proposed solution. "
        "Compare their answer to the recommended solution and identify what they got right "
        "and what they missed. Be direct, constructive, and practical. "
        "Focus on correctness, trade-offs, security, reliability, performance, and cost."
    )

    user_prompt = (
        "Compare a colleague's proposed solution against the recommended approach.\n\n"
        "## Scenario\n"
        f"{scenario.situation}\n\n"
        "## Requirements\n"
        + "\n".join(f"- {r}" for r in scenario.requirements)
        + "\n\n## Colleague's Proposed Solution (REVIEW THIS)\n"
        f"{user_answer}\n\n"
        "## Recommended Solution (COMPARE AGAINST THIS)\n"
        f"{scenario.solution}\n\n"
        "## Key Points the Colleague Should Have Addressed\n"
        + "\n".join(f"- {p}" for p in scenario.key_points)
        + "\n\n---\n\n"
        "Provide feedback in Markdown:\n"
        "1) **Summary** - Did they propose the right approach? (1-2 sentences)\n"
        "2) **What They Got Right** - Correct elements in their answer\n"
        "3) **What They Missed** - Key points from the recommended solution they didn't mention\n"
        "4) **Verdict** - Pass/Needs Work with brief rationale\n"
    )

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=used_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3
        )
        review_text = (response.choices[0].message.content or "").strip()
        if not review_text:
            return None, used_model, "AI review returned an empty response."
        return review_text, used_model, None
    except Exception as exc:  # pragma: no cover - network/API errors
        return None, used_model, f"AI review failed: {exc}"


def test_openai_key(api_key: str, model: str | None = None) -> tuple[bool, str]:
    """Validate the OpenAI API key with a minimal request."""
    if not api_key.strip():
        return False, "No API key provided."

    used_model = model or DEFAULT_MODEL
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=used_model,
            messages=[
                {"role": "system", "content": "You are a health check."},
                {"role": "user", "content": "Reply with 'OK' only."}
            ],
            temperature=0
        )
        content = (response.choices[0].message.content or "").strip()
        if not content:
            return False, "Test succeeded but returned an empty response."
        return True, "API key is valid."
    except Exception as exc:  # pragma: no cover - network/API errors
        return False, f"API key test failed: {exc}"
