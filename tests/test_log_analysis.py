from app.services.log_parser import (
    extract_error_blocks,
    extract_exit_codes,
    extract_failing_steps,
    remove_noise,
)

SAMPLE_LOG = """
2024-01-15T10:00:00Z [info] Starting build process
##[debug] Setting up environment
$ npm run build
[info] Compiling TypeScript...
[error] TS2307: Cannot find module '@/utils/auth'
  at src/components/Login.tsx:5:1
  at src/components/Dashboard.tsx:3:1
##[error]Process completed with exit code 1
[error] Build failed with exit code 1
2024-01-15T10:01:00Z [info] Cleaning up
"""

SAMPLE_LOG_MULTI = """
$ pip install -r requirements.txt
ERROR: Could not find a version that satisfies the requirement nonexistent-pkg==1.0.0
ERROR: No matching distribution found for nonexistent-pkg==1.0.0
Process completed with exit code 1
##[error]The process has failed
$ pytest tests/
FAILED tests/test_auth.py::test_login - AssertionError
Process completed with exit code 1
"""


def test_extract_error_blocks():
    blocks = extract_error_blocks(SAMPLE_LOG)
    assert len(blocks) > 0
    assert any("TS2307" in b["content"] for b in blocks)


def test_extract_error_blocks_multiple():
    blocks = extract_error_blocks(SAMPLE_LOG_MULTI)
    assert len(blocks) > 0
    assert any("nonexistent-pkg" in b["content"] for b in blocks)


def test_extract_exit_codes():
    codes = extract_exit_codes(SAMPLE_LOG)
    assert 1 in codes


def test_extract_exit_codes_multiple():
    codes = extract_exit_codes(SAMPLE_LOG_MULTI)
    assert codes.count(1) >= 2


def test_extract_failing_steps():
    steps = extract_failing_steps(SAMPLE_LOG)
    assert len(steps) > 0
    assert any("exit code" in s.lower() for s in steps)


def test_extract_failing_steps_multi():
    steps = extract_failing_steps(SAMPLE_LOG_MULTI)
    assert len(steps) > 0


def test_remove_noise():
    cleaned = remove_noise(SAMPLE_LOG)
    assert "##[debug]" not in cleaned
    assert "[error]" in cleaned


def test_remove_noise_preserves_errors():
    cleaned = remove_noise(SAMPLE_LOG)
    assert "TS2307" in cleaned
    assert "exit code 1" in cleaned


def test_empty_log():
    blocks = extract_error_blocks("")
    assert blocks == []
    codes = extract_exit_codes("")
    assert codes == []
    steps = extract_failing_steps("")
    assert steps == []


def test_clean_log_no_errors():
    clean_log = "$ npm run build\n[info] Build succeeded\nDone in 2.3s"
    blocks = extract_error_blocks(clean_log)
    assert blocks == []
    codes = extract_exit_codes(clean_log)
    assert codes == []
