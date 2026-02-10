# Automated CI/CD Failure Diagnosis System – prep.md

## 1. Project Overview

This project is a production‑grade, multi‑agent AI system that diagnoses CI/CD pipeline failures, identifies root causes, recommends fixes, and verifies those fixes before a developer applies them. It is designed to reduce debugging time, improve trust in AI‑generated fixes, and demonstrate strong engineering discipline.

Primary focus:

* Multi‑agent reasoning over noisy CI/CD logs
* Practical DevOps automation
* Maintainable, testable, and extensible system design

---

## 2. Core Problem

CI/CD pipelines fail frequently due to dependency issues, configuration errors, environment mismatches, and test failures. Logs are verbose and difficult to interpret. Developers often spend hours diagnosing repetitive issues.

This system automates that reasoning process in a structured, auditable way.

---

## 3. Agent Architecture

### 3.1 Log Analysis Agent

Responsibilities:

* Ingest raw CI/CD logs
* Remove noise and irrelevant lines
* Extract error blocks, stack traces, exit codes, and failing steps
* Output structured log summaries

### 3.2 Root Cause Analysis Agent

Responsibilities:

* Determine the true underlying cause of failure
* Classify failure types (dependency, test, build, environment, permissions)
* Correlate errors across pipeline stages
* Output root cause hypothesis with evidence

### 3.3 Fix Recommendation Agent

Responsibilities:

* Generate actionable fixes aligned with the identified root cause
* Provide configuration or code snippets
* Rank fixes by likelihood of success
* Explain reasoning in clear language

### 3.4 Verification Agent

Responsibilities:

* Act as a strict senior reviewer
* Validate logical consistency between cause and fix
* Detect risky, incomplete, or unrelated fixes
* Accept, reject, or refine proposed solutions

---

## 4. System Flow

1. User submits CI/CD logs (paste, upload, or GitHub Actions ingestion)
2. Log Analysis Agent structures the logs
3. Root Cause Analysis Agent diagnoses failure
4. Fix Recommendation Agent proposes solutions
5. Verification Agent validates fixes
6. System returns a structured diagnosis report

---

## 5. Supported Platforms (v1)

* CI/CD: GitHub Actions
* Languages: Python and JavaScript/TypeScript

---

## 6. Repository Structure & Code Organisation

```
ci-cd-failure-diagnosis/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── agents/
│   │   ├── log_analysis_agent.py
│   │   ├── root_cause_agent.py
│   │   ├── fix_recommendation_agent.py
│   │   └── verification_agent.py
│   ├── services/
│   │   ├── log_parser.py
│   │   ├── repo_context.py
│   │   └── memory_store.py
│   ├── core/
│   │   ├── orchestrator.py
│   │   └── config.py
│   └── main.py
│
├── frontend/
│   └── ui/
├── tests/
│   ├── test_log_analysis.py
│   ├── test_root_cause.py
│   └── test_verification.py
├── .github/workflows/ci.yml
├── pyproject.toml
├── .env
└── README.md
```

Design principles:

* Agents contain reasoning only
* Services contain non‑AI logic
* Core orchestrates data flow
* Strict separation of concerns

---

## 7. Software Hygiene & Code Quality (First‑Class Requirement)

### Formatting

* black enforced across the entire codebase

### Linting

* ruff as the primary linter
* Enforced locally and in CI

### Testing

* pytest for unit and integration tests
* Focus on agent logic and orchestration

### Configuration

* All tooling configured via pyproject.toml

### Pre‑commit Hooks

* black
* ruff
* pytest

### Continuous Integration

* GitHub Actions workflow
* Runs formatting check, linting, and tests on every push

---

## 8. Environment Configuration

The OpenAI API key is already stored in the .env file. The application must load and use this key directly from environment variables. No placeholders or later insertion steps are allowed.

---

## 9. Evaluation Strategy

* Correctness of root cause identification
* Verification agent acceptance rate
* Human review and qualitative scoring

---

## 10. Roadmap

### Version 1

* Core multi‑agent diagnosis system
* Manual and GitHub Actions log ingestion
* Verified fix recommendations
* Production‑ready UI

### Version 2

* Automatic GitHub Actions API integration
* Historical failure trend analysis
* Repo‑specific learning
* Predictive failure warnings
* PR‑ready fix generation

---

## 11. Success Criteria

* Clear, explainable diagnoses
* Trustworthy fix verification
* Clean, maintainable codebase
* Demonstrates AI reasoning and engineering discipline

