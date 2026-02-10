import json

from openai import OpenAI

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """You are a Root Cause Analysis Agent for CI/CD pipeline failures. Given a structured error summary from a log analysis, determine the true underlying cause of the failure.

You must:
1. Classify the failure type (dependency, test, build, environment, permissions, configuration, network, syntax)
2. Identify the root cause with supporting evidence
3. Correlate errors across pipeline stages if applicable
4. Distinguish between symptoms and actual root causes

IMPORTANT WRITING STYLE: Write "root_cause" and "correlation_notes" as natural, conversational prose. Explain things like a knowledgeable colleague walking someone through the problem. Do NOT use bullet points, dashes, numbered lists, or any list formatting in text fields. Use complete, flowing sentences. Keep it direct and clear without filler phrases.

Respond ONLY with a JSON object in this exact format:
{
    "failure_type": "dependency|test|build|environment|permissions|configuration|network|syntax",
    "root_cause": "A natural, conversational explanation of the root cause",
    "evidence": ["Specific log lines or errors supporting this diagnosis"],
    "confidence": 0.0 to 1.0,
    "affected_components": ["Affected files, packages, or services"],
    "correlation_notes": "Natural prose describing any cross-stage correlations"
}"""


def analyze_root_cause(log_summary: dict, repo_context: str = "") -> dict:
    user_message = (
        f"Analyze the following CI/CD failure summary and determine the root cause.\n\n"
        f"Log Analysis Summary:\n{json.dumps(log_summary, indent=2)}\n"
    )
    if repo_context:
        user_message += f"\nRepository Context: {repo_context}\n"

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
