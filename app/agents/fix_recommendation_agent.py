import json

from openai import OpenAI

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """You are a Fix Recommendation Agent for CI/CD pipeline failures. Given a root cause analysis, generate actionable fixes.

You must:
1. Provide specific, actionable fix recommendations
2. Include code or configuration snippets where applicable
3. Rank fixes by likelihood of success
4. Explain your reasoning clearly

IMPORTANT WRITING STYLE: Write all "description", "general_advice", and "prevention_tips" fields as natural, conversational prose. Explain each fix the way a senior developer would explain it to a teammate. Do NOT use bullet points, dashes, numbered lists, or any list formatting in text fields. Use complete, flowing sentences. Keep titles short but make descriptions read like natural speech. For prevention_tips, write each tip as a standalone conversational sentence or two, not as a bullet item.

Respond ONLY with a JSON object in this exact format:
{
    "fixes": [
        {
            "title": "Short fix title",
            "description": "A natural, conversational explanation of what to do and why",
            "code_snippet": "Any relevant code or config change (or null)",
            "file_to_modify": "Path to file that needs changing (or null)",
            "confidence": 0.0 to 1.0,
            "risk_level": "low|medium|high"
        }
    ],
    "general_advice": "Natural prose with broader recommendations",
    "prevention_tips": ["Each tip as a conversational sentence, not a bullet point"]
}"""


def recommend_fixes(root_cause: dict, log_summary: dict) -> dict:
    user_message = (
        f"Generate fix recommendations for the following CI/CD failure.\n\n"
        f"Root Cause Analysis:\n{json.dumps(root_cause, indent=2)}\n\n"
        f"Original Log Summary:\n{json.dumps(log_summary, indent=2)}\n"
    )

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)
