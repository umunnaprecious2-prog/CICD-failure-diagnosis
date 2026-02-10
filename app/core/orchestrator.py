import uuid

from app.agents.fix_recommendation_agent import recommend_fixes
from app.agents.log_analysis_agent import analyze_logs
from app.agents.root_cause_agent import analyze_root_cause
from app.agents.verification_agent import verify_fixes
from app.services.memory_store import memory_store
from app.services.repo_context import RepoContext


def run_diagnosis(raw_log: str, repo_context: RepoContext | None = None) -> dict:
    diagnosis_id = str(uuid.uuid4())
    context_summary = repo_context.summary() if repo_context else ""

    # Step 1: Log Analysis
    log_summary = analyze_logs(raw_log)

    # Step 2: Root Cause Analysis
    root_cause = analyze_root_cause(log_summary, context_summary)

    # Step 3: Fix Recommendations
    fixes = recommend_fixes(root_cause, log_summary)

    # Step 4: Verification
    verification = verify_fixes(root_cause, fixes, log_summary)

    report = {
        "diagnosis_id": diagnosis_id,
        "log_analysis": log_summary,
        "root_cause": root_cause,
        "fix_recommendations": fixes,
        "verification": verification,
    }

    memory_store.store(diagnosis_id, report)

    return report
