import logging
from typing import Annotated

from fastapi import APIRouter, File, Form, UploadFile
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.core.orchestrator import run_diagnosis
from app.services.memory_store import memory_store
from app.services.repo_context import RepoContext

logger = logging.getLogger(__name__)

router = APIRouter()


class DiagnoseRequest(BaseModel):
    raw_log: str
    repo_name: str = ""
    branch: str = ""
    commit_sha: str = ""
    ci_platform: str = "github_actions"
    languages: list[str] = []


@router.post("/diagnose")
async def diagnose(request: DiagnoseRequest):
    context = RepoContext(
        repo_name=request.repo_name,
        branch=request.branch,
        commit_sha=request.commit_sha,
        ci_platform=request.ci_platform,
        languages=request.languages,
    )
    try:
        report = run_diagnosis(request.raw_log, context)
    except Exception as e:
        logger.exception("Diagnosis failed")
        return JSONResponse(
            status_code=500,
            content={"error": str(e)},
        )
    return report


@router.post("/diagnose/upload")
async def diagnose_upload(
    file: Annotated[UploadFile, File(...)],
    repo_name: Annotated[str, Form()] = "",
    branch: Annotated[str, Form()] = "",
    commit_sha: Annotated[str, Form()] = "",
    ci_platform: Annotated[str, Form()] = "github_actions",
):
    content = await file.read()
    raw_log = content.decode("utf-8", errors="replace")

    context = RepoContext(
        repo_name=repo_name,
        branch=branch,
        commit_sha=commit_sha,
        ci_platform=ci_platform,
    )
    try:
        report = run_diagnosis(raw_log, context)
    except Exception as e:
        logger.exception("Diagnosis upload failed")
        return JSONResponse(
            status_code=500,
            content={"error": str(e)},
        )
    return report


@router.get("/history")
async def get_history(limit: int = 10):
    return {"history": memory_store.list_recent(limit)}


@router.get("/diagnosis/{diagnosis_id}")
async def get_diagnosis(diagnosis_id: str):
    report = memory_store.get(diagnosis_id)
    if report is None:
        return {"error": "Diagnosis not found"}
    return report


@router.get("/health")
async def health():
    return {"status": "healthy", "version": "1.0.0"}
