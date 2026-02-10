from openai import OpenAI

from app.core.config import OPENAI_API_KEY, OPENAI_MODEL
from app.services.log_parser import (
    extract_error_blocks,
    extract_exit_codes,
    extract_failing_steps,
    remove_noise,
)

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """You are a CI/CD Log Analysis Agent. Your job is to analyze raw CI/CD pipeline logs and produce a structured error summary.

You must:
1. Identify all errors, failures, and warnings
2. Extract relevant stack traces and error messages
3. Note the failing pipeline steps and exit codes
4. Remove noise and focus on actionable information

IMPORTANT WRITING STYLE: Write the "summary" field as natural, conversational prose. Explain what happened the way a senior engineer would explain it to a teammate over coffee. Do NOT use bullet points, dashes, numbered lists, or any list formatting in text fields. Write in complete, flowing sentences. Avoid filler phrases like "it appears that" or "it is worth noting".

Respond ONLY with a JSON object in this exact format:
{
    "errors": [{"message": "...", "type": "...", "location": "..."}],
    "stack_traces": ["..."],
    "failing_steps": ["..."],
    "exit_codes": [1],
    "summary": "A natural, conversational explanation of what went wrong",
    "severity": "critical|high|medium|low"
}"""


def analyze_logs(raw_log: str) -> dict:
    cleaned_log = remove_noise(raw_log)
    error_blocks = extract_error_blocks(raw_log)
    exit_codes = extract_exit_codes(raw_log)
    failing_steps = extract_failing_steps(raw_log)

    pre_analysis = {
        "cleaned_log_preview": cleaned_log[:3000],
        "error_blocks": [b["content"] for b in error_blocks[:10]],
        "exit_codes": exit_codes,
        "failing_steps": failing_steps,
    }

    user_message = (
        f"Analyze the following CI/CD log data and produce a structured summary.\n\n"
        f"Pre-extracted data:\n"
        f"- Exit codes: {pre_analysis['exit_codes']}\n"
        f"- Failing steps: {pre_analysis['failing_steps']}\n"
        f"- Error blocks found: {len(error_blocks)}\n\n"
        f"Error blocks:\n"
        + "\n---\n".join(pre_analysis["error_blocks"][:5])
        + f"\n\nFull cleaned log (first 3000 chars):\n{pre_analysis['cleaned_log_preview']}"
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

    import json

    result = json.loads(response.choices[0].message.content)
    result["exit_codes"] = result.get("exit_codes", []) or exit_codes
    result["failing_steps"] = result.get("failing_steps", []) or failing_steps

    return result
