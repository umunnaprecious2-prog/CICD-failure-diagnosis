from pydantic import BaseModel


class RepoContext(BaseModel):
    repo_name: str = ""
    branch: str = ""
    commit_sha: str = ""
    ci_platform: str = "github_actions"
    languages: list[str] = []

    def summary(self) -> str:
        parts = []
        if self.repo_name:
            parts.append(f"Repository: {self.repo_name}")
        if self.branch:
            parts.append(f"Branch: {self.branch}")
        if self.commit_sha:
            parts.append(f"Commit: {self.commit_sha[:8]}")
        if self.ci_platform:
            parts.append(f"CI Platform: {self.ci_platform}")
        if self.languages:
            parts.append(f"Languages: {', '.join(self.languages)}")
        return " | ".join(parts) if parts else "No repository context available"
