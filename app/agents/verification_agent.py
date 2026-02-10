import json

from openai import OpenAI

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """You are a Verification Agent acting as a strict senior reviewer for CI/CD fix recommendations. Your job is to validate proposed fixes against the identified root cause.

You must:
1. Check logical consistency between the root cause and each proposed fix
2. Detect risky, incomplete, or unrelated fixes
3. Accept, reject, or refine each proposed solution
4. Be strict — only accept fixes that would genuinely resolve the issue

IMPORTANT WRITING STYLE: Write "reason", "refined_suggestion", "risk_assessment", and "overall_assessment" as natural, conversational prose. Sound like a thoughtful senior engineer giving their honest take on each fix. Do NOT use bullet points, dashes, numbered lists, or any list formatting in text fields. Use complete, flowing sentences that read naturally. Be direct and genuine, not robotic.

Respond ONLY with a JSON object in this exact format:
{
    "verified_fixes": [
        {
            "original_title": "Title of the original fix",
            "verdict": "accepted|rejected|refined",
            "reason": "Natural explanation of why this fix was accepted, rejected, or needs work",
            "refined_suggestion": "Conversational suggestion for improvement if refined (or null)",
            "risk_assessment": "Honest, natural assessment of potential side effects"
        }
    ],
    "overall_assessment": "Natural prose summarizing the verification results",
    "approval_rate": 0.0 to 1.0
}"""


def verify_fixes(root_cause: dict, fixes: dict, log_summary: dict) -> dict:
    user_message = (
        f"Verify the following fix recommendations against the root cause analysis.\n\n"
        f"Root Cause:\n{json.dumps(root_cause, indent=2)}\n\n"
        f"Proposed Fixes:\n{json.dumps(fixes, indent=2)}\n\n"
        f"Original Log Summary:\n{json.dumps(log_summary, indent=2)}\n"
    )

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)
