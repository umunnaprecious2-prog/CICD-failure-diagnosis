# Automated CI/CD Failure Diagnosis System – claude.md

This file contains strict build instructions. Follow exactly. Do not improvise architecture, structure, or tooling.

---

## 1. Environment Assumptions (Mandatory)

* The OpenAI API key already exists in the .env file
* Load and use the API key directly from environment variables
* Do NOT use placeholders
* Do NOT ask for key insertion later

---

## 2. Initial Setup

1. Create the repository structure exactly as defined in prep.md
2. Initialize a Python project using pyproject.toml
3. Install dependencies for:

   * FastAPI
   * LLM client
   * pytest
   * black
   * ruff
   * pre‑commit

---

## 3. Code Quality Configuration

### pyproject.toml

* Configure black formatting
* Configure ruff linting rules
* Configure pytest

### Pre‑commit

* Add hooks for black, ruff, and pytest
* Ensure hooks run automatically on commit

---

## 4. Agent Implementation Order

1. Log Analysis Agent

   * Accept raw logs
   * Output structured error summaries

2. Root Cause Analysis Agent

   * Classify failure types
   * Provide evidence‑backed diagnosis

3. Fix Recommendation Agent

   * Generate actionable fixes
   * Provide code or config snippets

4. Verification Agent

   * Validate fixes strictly
   * Reject or refine weak solutions

---

## 5. Orchestration

* Implement a central orchestrator
* Enforce agent execution order
* Pass structured outputs between agents

---

## 6. API Layer

* Build FastAPI endpoints
* Accept log input and return diagnosis reports

---

## 7. Frontend

* Build a production‑ready UI
* Support log paste and file upload
* Display structured results clearly

---

## 8. Testing

* Write pytest tests for:

  * Agent outputs
  * Orchestration logic
* Ensure tests pass before proceeding

---

## 9. Continuous Integration

* Create GitHub Actions workflow
* Enforce:

  * black formatting
  * ruff linting
  * pytest tests

---

## 10. Validation

* Confirm no placeholders exist for API keys
* Confirm linting and formatting pass
* Confirm tests pass locally and in CI

---

Follow prep.md as the source of truth. Do not deviate from defined architecture or standards.
