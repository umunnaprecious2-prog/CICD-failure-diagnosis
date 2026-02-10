from app.services.repo_context import RepoContext


def test_repo_context_summary():
    ctx = RepoContext(
        repo_name="owner/repo",
        branch="main",
        commit_sha="abc123def456",
        ci_platform="github_actions",
        languages=["python", "typescript"],
    )
    summary = ctx.summary()
    assert "owner/repo" in summary
    assert "main" in summary
    assert "abc123de" in summary
    assert "github_actions" in summary
    assert "python" in summary


def test_repo_context_empty():
    ctx = RepoContext(ci_platform="")
    summary = ctx.summary()
    assert summary == "No repository context available"


def test_repo_context_partial():
    ctx = RepoContext(repo_name="test/repo")
    summary = ctx.summary()
    assert "test/repo" in summary


def test_repo_context_default_values():
    ctx = RepoContext()
    assert ctx.repo_name == ""
    assert ctx.branch == ""
    assert ctx.commit_sha == ""
    assert ctx.ci_platform == "github_actions"
    assert ctx.languages == []
