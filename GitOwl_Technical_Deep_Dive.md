# GitOwl — Complete Technical Deep-Dive Documentation

> **Document Purpose:** Permanent engineering knowledge base and advanced technical interview preparation guide for **GitOwl** (verified directly against repository source code — no assumptions, no fabricated features, no secrets).
>
> **Authoritative Scope:** Covers all three subsystems in the monorepo:
> 1. **Core Python Engine & CLI** (`gitowl/`) — `v0.1.0`, PyPI package + GitHub Actions runner + offline eval harness
> 2. **Playground Web App & Serverless API** (`playground/web/` + `api/review.py`) — React/Vite landing page + stateless FastAPI Vercel Python function
> 3. **Dashboard & GitHub App** (`dashboard/`) — Next.js 16 App Router + Prisma/PostgreSQL + NextAuth + GitHub App Webhook (`@google/genai`)
>
> **Security Note:** All API keys, tokens, secrets, and `.env` values are intentionally replaced with placeholders throughout this document.

---

## Table of Contents

- [1. Complete Project Overview](#1-complete-project-overview)
  - [1.1 What Problem GitOwl Solves](#11-what-problem-gitowl-solves)
  - [1.2 Why This Project Was Built](#12-why-this-project-was-built)
  - [1.3 Target Users and Real-World Use Cases](#13-target-users-and-real-world-use-cases)
  - [1.4 Main Features (Implemented vs. Incomplete/Planned)](#14-main-features-implemented-vs-incompleteplanned)
  - [1.5 High-Level System Architecture](#15-high-level-system-architecture)
  - [1.6 Technology Stack & Trade-Off Analysis](#16-technology-stack--trade-off-analysis)
- [2. Complete Architecture and Data Flow](#2-complete-architecture-and-data-flow)
  - [2.1 Three-Subsystem Architecture](#21-three-subsystem-architecture)
  - [2.2 Workflow A — CLI / GitHub Actions PR Review (`gitowl review-pr`)](#22-workflow-a--cli--github-actions-pr-review-gitowl-review-pr)
  - [2.3 Workflow B — Live Playground Demo (`POST /api/review`)](#23-workflow-b--live-playground-demo-post-apireview)
  - [2.4 Workflow C — GitHub App Webhook (`dashboard/src/app/api/webhooks/github/route.ts`)](#24-workflow-c--github-app-webhook-dashboardsrcappapiwebhooksgithubroutets)
  - [2.5 Workflow D — Dashboard OAuth, Repo Sync & Policy Override](#25-workflow-d--dashboard-oauth-repo-sync--policy-override)
  - [2.6 Workflow E — PR Description Generation (`describe-pr`)](#26-workflow-e--pr-description-generation-describe-pr)
  - [2.7 Workflow F — Offline Evaluation Harness (`python -m gitowl.eval`)](#27-workflow-f--offline-evaluation-harness-python--m-gitowleval)
  - [2.8 Component Interaction & Deployment Architecture](#28-component-interaction--deployment-architecture)
- [3. Complete Folder and File Breakdown](#3-complete-folder-and-file-breakdown)
  - [3.1 Root Configuration & Deployment Files](#31-root-configuration--deployment-files)
  - [3.2 Core Python Engine (`gitowl/`)](#32-core-python-engine-gitowl)
  - [3.3 AI Provider Layer (`gitowl/ai_client/`)](#33-ai-provider-layer-gitowlai_client)
  - [3.4 Evaluation Harness (`gitowl/eval/`)](#34-evaluation-harness-gitowleval)
  - [3.5 Serverless Playground API (`api/`)](#35-serverless-playground-api-api)
  - [3.6 Playground Frontend (`playground/web/`)](#36-playground-frontend-playgroundweb)
  - [3.7 Next.js Dashboard & GitHub App (`dashboard/`)](#37-nextjs-dashboard--github-app-dashboard)
  - [3.8 CI/CD Workflows (`.github/workflows/`) & Examples](#38-cicd-workflows-githubworkflows--examples)
- [4. Code-Level Deep Dive](#4-code-level-deep-dive)
  - [4.1 Configuration Precedence Engine (`gitowl/config.py`)](#41-configuration-precedence-engine-gitowlconfigpy)
  - [4.2 Shared Data Contracts (`gitowl/models.py`)](#42-shared-data-contracts-gitowlmodelspy)
  - [4.3 Core Review Orchestrator (`gitowl/reviewer.py`)](#43-core-review-orchestrator-gitowlreviewerpy)
  - [4.4 Diff Parsing, Commentable Lines & Compression (`gitowl/diff_utils.py`)](#44-diff-parsing-commentable-lines--compression-gitowldiff_utilspy)
  - [4.5 Policy Filtering Engine (`gitowl/policy.py`)](#45-policy-filtering-engine-gitowlpolicypy)
  - [4.6 Heuristic Risk Scoring & Reconciliation (`gitowl/risk.py`)](#46-heuristic-risk-scoring--reconciliation-gitowlriskpy)
  - [4.7 AI Client Strategy/Registry & Prompt Parsing (`gitowl/ai_client/`)](#47-ai-client-strategyregistry--prompt-parsing-gitowlai_client)
  - [4.8 GitHub REST Client & Idempotency (`gitowl/github_client.py` & `comment.py`)](#48-github-rest-client--idempotency-gitowlgithub_clientpy--commentpy)
  - [4.9 Inline Suggestions (`gitowl/suggest.py`) & Semgrep (`semgrep_runner.py`)](#49-inline-suggestions-gitowlsuggestpy--semgrep-semgrep_runnerpy)
  - [4.10 Dashboard Webhook & AI Bug Analysis (`dashboard/src/app/api/webhooks/github/route.ts` & `lib/ai.ts`)](#410-dashboard-webhook--ai-bug-analysis-dashboardsrcappapiwebhooksgithubroutets--libaits)
  - [4.11 Playground Serverless Endpoint (`api/review.py`) & Diff Editor (`DiffInput.tsx`)](#411-playground-serverless-endpoint-apireviewpy--diff-editor-diffinputtsx)
  - [4.12 Evaluation Harness Scoring Math (`gitowl/eval/scoring.py` & `mock_provider.py`)](#412-evaluation-harness-scoring-math-gitowlevalscoringpy--mock_providerpy)
- [5. Technical Concepts Behind the Project](#5-technical-concepts-behind-the-project)
- [6. Security, Performance, and Scalability Analysis](#6-security-performance-and-scalability-analysis)
  - [6.1 Security Audit (Implemented Protections vs. Vulnerabilities)](#61-security-audit-implemented-protections-vs-vulnerabilities)
  - [6.2 Real Bugs & Technical Debt Discovered in Source Code](#62-real-bugs--technical-debt-discovered-in-source-code)
  - [6.3 Performance Bottlenecks & Scalability Limits](#63-performance-bottlenecks--scalability-limits)
  - [6.4 Production-Readiness Roadmap](#64-production-readiness-roadmap)
- [7. Testing and Debugging](#7-testing-and-debugging)
  - [7.1 Existing Test Suite (166 Passing Tests)](#71-existing-test-suite-166-passing-tests)
  - [7.2 Eval Harness Verification](#72-eval-harness-verification)
  - [7.3 How to Run Tests, Linters, and Type Checks](#73-how-to-run-tests-linters-and-type-checks)
  - [7.4 Debugging Workflows & Common Failure Scenarios](#74-debugging-workflows--common-failure-scenarios)
  - [7.5 Recommended Additional Tests](#75-recommended-additional-tests)
- [8. Deployment and Production Workflow](#8-deployment-and-production-workflow)
- [9. Extremely Advanced Interview Preparation (Levels 1–7)](#9-extremely-advanced-interview-preparation-levels-17)
- [10. Interview Communication Guide](#10-interview-communication-guide)
- [11. Appendix: Complete Source Code Reference](#11-appendix-complete-source-code-reference)

---

## 1. Complete Project Overview

### 1.1 What Problem GitOwl Solves
Human pull-request (PR) code review is a major engineering bottleneck:
- Senior engineers spend hours reading diffs line by line to catch security bugs (SQL injection, hardcoded secrets, weak hashes), logic errors (off-by-one checks), and risky changes touching sensitive files (`auth`, `payment`, `.github/workflows`).
- Pure **static analysis (SAST)** tools like Semgrep catch known patterns fast, but produce false positives and miss contextual/business-logic bugs.
- Pure **LLM reviews** catch contextual logic bugs, but can hallucinate, under-report risk, exceed context limits on large diffs, emit malformed JSON, or attach inline comments to lines that don't exist in the diff (causing GitHub `422 Unprocessable Entity` errors).

**GitOwl** combines **optional static analysis (Semgrep)** + **structured LLM reasoning** + **deterministic policy filtering** + **independent heuristic risk scoring** + **GitHub API integration** to produce actionable, low-noise PR reviews, inline one-click fixes, Check Run status badges, and auto-generated PR descriptions.

### 1.2 Why This Project Was Built
Built by **Manthan Dubey** (`MarutiDubey/GitOwl`) as an open-source, MIT-licensed, provider-agnostic AI code review engine that works:
- **Zero-infra via GitHub Actions** (`pip install gitowl`),
- **Locally from the terminal** (`gitowl review-diff`),
- **Statelessly on the web** (Live Playground at `gitowl.vercel.app`), and
- **As a hosted GitHub App with a management dashboard** (`dashboard/`).

### 1.3 Target Users and Real-World Use Cases
| User Segment | Use Case | Entry Point |
|---|---|---|
| Individual / OSS developers | Free local diff reviews using Ollama or low-cost APIs | `gitowl review-diff` |
| Engineering teams in CI/CD | Automated PR review comments, Check Runs, and inline fixes | `.github/workflows/gitowl-review.yml` |
| Visitors evaluating GitOwl | Paste any diff without signing in or installing anything | Playground (`playground/web` + `api/review.py`) |
| Team leads / org admins | Enable/disable repos, override severity/model/ignore paths, track tokens & cost | Dashboard (`dashboard/`) |

### 1.4 Main Features (Implemented vs. Incomplete/Planned)

| Feature | Status | Verified Source Location |
|---|---|---|
| Unified diff parsing, stats & compression | **Implemented** | `gitowl/diff_utils.py` |
| Provider-agnostic AI client (OpenRouter, OpenAI-compatible, Ollama) | **Implemented** | `gitowl/ai_client/` |
| Optional Semgrep SAST scan + AI false-positive dismissal | **Implemented** | `gitowl/semgrep_runner.py`, `gitowl/ai_client/prompt.py` |
| Repo policy engine (`min_severity`, `ignore_paths`) via `.gitowl.toml` | **Implemented** | `gitowl/policy.py`, `gitowl/config.py` |
| Independent heuristic risk scoring + `reconcile(ai_risk, heuristic)` | **Implemented** | `gitowl/risk.py` |
| Cost/token/latency tracking with built-in pricing + TOML overrides | **Implemented** | `gitowl/pricing.py`, `gitowl/reviewer.py` |
| Idempotent PR summary comment via `<!-- gitowl-review -->` marker | **Implemented** | `gitowl/comment.py`, `gitowl/github_client.py` |
| One-click inline `suggestion` PR review comments (with 422 line guard) | **Implemented** | `gitowl/suggest.py`, `gitowl/diff_utils.py` |
| GitHub Check Run (`success` / `neutral` / `failure`) with full Markdown | **Implemented** | `gitowl/cli.py`, `gitowl/github_client.py` |
| AI PR description generator with idempotent HTML markers | **Implemented** | `gitowl/describe.py` |
| Offline precision/recall/F1 evaluation harness | **Implemented** | `gitowl/eval/` |
| Stateless web playground (`/api/review`) | **Implemented** | `api/review.py`, `playground/web/` |
| Dashboard GitHub OAuth login, repo sync, policy editor | **Implemented** | `dashboard/src/` |
| GitHub App Webhook review bot (`@google/genai` `gemini-2.5-flash`) | **Implemented** | `dashboard/src/app/api/webhooks/github/route.ts`, `dashboard/src/lib/ai.ts` |
| Dashboard Analytics charts & Settings page | **Placeholder / Coming Soon** | `dashboard/src/app/analytics/page.tsx`, `settings/page.tsx`, `HomeClient.tsx` |
| Automatic `gitowl/dashboard.py` -> `review-completed` payload alignment | **Mismatch (Bug!)** | See Section 6.2 |
| `dashboard/src/app/api/migrate/route.ts` | **Temporary unauthenticated hack** | See Section 6.1 & 6.2 |

### 1.5 High-Level System Architecture

```mermaid
flowchart TB
    subgraph Users["Users & Triggers"]
        Dev["Developer (CLI / Local Git)"]
        GHA["GitHub Actions (PR Events)"]
        WebUser["Public Visitor (Browser)"]
        Admin["Team Admin (Browser)"]
    end

    subgraph Core["Subsystem 1: Core Python Engine (gitowl/)"]
        CLI["gitowl/cli.py"]
        Rev["gitowl/reviewer.py"]
        Diff["gitowl/diff_utils.py"]
        Sem["gitowl/semgrep_runner.py"]
        Pol["gitowl/policy.py"]
        Risk["gitowl/risk.py"]
        Price["gitowl/pricing.py"]
        AI["gitowl/ai_client/"]
        GH["gitowl/github_client.py"]
    end

    subgraph Play["Subsystem 2: Playground (Vercel)"]
        Web["React/Vite SPA (playground/web)"]
        API["FastAPI Serverless (api/review.py)"]
    end

    subgraph Dash["Subsystem 3: Dashboard & GitHub App (Next.js)"]
        Next["Next.js 16 App Router (dashboard/)"]
        WH["POST /api/webhooks/github"]
        PolicyAPI["GET /api/policy"]
        MetricsAPI["POST /api/webhooks/review-completed"]
        Gem["lib/ai.ts (@google/genai)"]
        DB[("PostgreSQL (Prisma)")]
    end

    subgraph Ext["External Services"]
        GHAPI["GitHub REST API"]
        LLM["OpenAI-Compatible LLM API\n(OpenRouter / Sybil / Gemini / Ollama)"]
        GemAPI["Google Gemini API"]
    end

    Dev --> CLI
    GHA --> CLI
    CLI --> Rev
    CLI --> GH --> GHAPI
    CLI -.optional.-> PolicyAPI
    CLI -.best-effort.-> MetricsAPI

    WebUser --> Web -->|"POST /api/review"| API
    API --> Rev

    Rev --> Diff
    Rev --> Sem
    Rev --> AI --> LLM
    Rev --> Pol
    Rev --> Price
    Rev --> Risk

    Admin --> Next --> DB
    GHAPI -->|"PR Webhook (HMAC-SHA256)"| WH
    WH --> DB
    WH --> Gem --> GemAPI
    WH -->|"createComment"| GHAPI
    PolicyAPI --> DB
    MetricsAPI --> DB
```

### 1.6 Technology Stack & Trade-Off Analysis

| Layer | Selected Technology | Why It Was Selected | Alternatives & Trade-Offs |
|---|---|---|---|
| Core Language | **Python 3.11+** | Rich AI/diff ecosystem, `tomllib` in stdlib (no extra TOML dep), matches Semgrep | Go/Rust (faster startup, single binary, weaker quick iteration & Semgrep integration) |
| HTTP Client | **`httpx==0.28.1`** | Clean sync/async API, explicit timeouts, strong exception hierarchy | `requests` (no async, older typing), `urllib` (verbose) |
| Diff Parser | **`unidiff==0.7.5`** | Accurate hunk/line-number tracking (`target_line_no` for RIGHT-side GitHub comments) | Regex parsing (fragile on renames/deletions/binary diffs) |
| Config | **`.gitowl.toml` (`tomllib`) + `python-dotenv`** | Team-shared version-controlled policy + CI env overrides | YAML (requires PyYAML, indentation pitfalls), JSON (no comments) |
| Static Analysis | **Semgrep (`1.97.0`, optional extra)** | Fast multi-language rule engine, JSON output, auto-detected at runtime | CodeQL (heavier setup, GitHub-specific), Bandit (Python-only) |
| Playground API | **FastAPI (`0.115.6`) + Pydantic (`2.10.4`)** | Thin Vercel Python serverless wrapper, automatic request/response validation | Flask (manual validation), raw Next.js route (would duplicate Python review engine) |
| Playground UI | **React 19 + Vite 8 + TypeScript + GSAP/Motion** | Fast static build, rich visual landing page | Next.js (overkill for stateless SPA with no SSR needs) |
| Dashboard | **Next.js 16 (App Router) + Prisma 6 + PostgreSQL** | Server Components, API routes, NextAuth integration, type-safe ORM | Express + SPA (more boilerplate, two deployments) |
| Dashboard Auth | **NextAuth v4 (`github` provider + PrismaAdapter)** | Drop-in GitHub OAuth + JWT sessions storing GitHub `access_token` | Clerk/Auth0 (external dependency & pricing) |
| GitHub App | **Octokit + `@octokit/auth-app`** | Official SDK, handles App JWT generation and installation token exchange | Raw `fetch` (must hand-roll RS256 JWT signing & token caching) |

---

## 2. Complete Architecture and Data Flow

### 2.1 Three-Subsystem Architecture
A crucial architectural insight (frequently missed by people who only read the README) is that **GitOwl has two separate AI review paths**:
1. **The Python Engine Path** (`gitowl/reviewer.py`): Used by the CLI, GitHub Actions, Eval harness, and the Playground API (`api/review.py`). Speaks the OpenAI-compatible `/chat/completions` HTTP protocol via `httpx`, enforces strict JSON output, applies `.gitowl.toml` policy, tracks tokens/cost/latency, runs Semgrep optionally, and reconciles AI risk with deterministic heuristics.
2. **The Dashboard GitHub App Webhook Path** (`dashboard/src/app/api/webhooks/github/route.ts` -> `dashboard/src/lib/ai.ts`): Directly calls Google's `@google/genai` SDK (`gemini-2.5-flash`) with a Markdown prompt and posts directly to GitHub via Octokit `issues.createComment`. **It does NOT reuse the Python engine, Semgrep, `policy.py`, `risk.py`, `pricing.py`, or `suggest.py`.**

### 2.2 Workflow A — CLI / GitHub Actions PR Review (`gitowl review-pr`)

```mermaid
sequenceDiagram
    participant GH as GitHub PR Event
    participant GHA as GitHub Actions
    participant CLI as gitowl/cli.py
    participant Dash as Dashboard API (Optional)
    participant GHAPI as GitHub REST API
    participant Sem as Semgrep CLI (Optional)
    participant Rev as reviewer.py
    participant LLM as AI Provider (/chat/completions)

    GH->>GHA: pull_request (opened/synchronize/reopened)
    GHA->>CLI: gitowl review-pr owner/repo PR --post
    CLI->>Dash: GET /api/policy?repo=owner/repo (if GITOWL_DASHBOARD_URL set)
    alt 403 Disabled
        Dash-->>CLI: 403 PolicyDisabled
        CLI-->>GHA: Exit 0 (skip review)
    else 200 Override
        Dash-->>CLI: min_severity, ignore_paths, ai_model
    else Unset / 404 / Error
        CLI->>CLI: Keep local .gitowl.toml + env config
    end
    CLI->>GHAPI: GET /repos/{repo}/pulls/{pr} (head SHA)
    CLI->>GHAPI: GET /repos/{repo}/pulls/{pr} (Accept: v3.diff)
    GHAPI-->>CLI: Unified diff string
    CLI->>Sem: semgrep --config auto --json <changed existing files>
    Sem-->>CLI: list[Finding] (or [] if missing/failed)
    CLI->>Rev: review_diff(diff, config, semgrep_findings)
    Rev->>Rev: parse_stats + compress_diff
    Rev->>LLM: POST /chat/completions (SYSTEM_PROMPT + diff + semgrep)
    LLM-->>Rev: Strict JSON response + usage tokens
    Rev->>Rev: parse_review_response + apply_policy + _record_cost
    Rev->>Rev: heuristic_risk + reconcile(ai_risk, heuristic)
    Rev-->>CLI: Review(result, stats)
    CLI->>Dash: POST GITOWL_DASHBOARD_URL (best-effort metrics)
    CLI->>GHAPI: GET comments -> PATCH existing or POST new (<!-- gitowl-review -->)
    opt --suggest flag
        CLI->>CLI: build_inline_suggestions (filter commentable_lines)
        CLI->>GHAPI: POST /repos/{repo}/pulls/{pr}/reviews (event: COMMENT)
    end
    opt pr_sha available
        CLI->>GHAPI: POST /repos/{repo}/check-runs (success/neutral/failure)
    end
```

### 2.3 Workflow B — Live Playground Demo (`POST /api/review`)
1. User clicks an example chip or pastes a diff in `playground/web/src/components/DiffInput.tsx`.
2. User clicks **Review**, triggering `handleReview()` in `App.tsx`, which calls `reviewDiff(diff)` in `playground/web/src/api.ts`.
3. `POST /api/review` (proxied to `127.0.0.1:8123` in Vite dev; rewritten to `/api/review.py` on Vercel via `vercel.json`).
4. `api/review.py`:
   - Strips whitespace; rejects empty diff with **`400`**.
   - Checks `diff.count("\n") > 500` (`MAX_LINES`); rejects oversized diff with **`413`**.
   - Calls `load_config()` (`500` on `ConfigError`).
   - Calls `review_diff(diff, config, semgrep_findings=[])` (`502` on `AIProviderError`).
   - Maps `Review` dataclass into Pydantic `ReviewResponse` (note: omits `usage`, `dismissed`, and `source`/`rule_id`).
5. `ReviewOutput.tsx` renders the risk badge, diff stats (`+N/-M`), summary, findings, and suggested code fixes.

### 2.4 Workflow C — GitHub App Webhook (`dashboard/src/app/api/webhooks/github/route.ts`)
1. GitHub delivers a `POST` event with `x-github-event` and `x-hub-signature-256`.
2. Webhook reads raw request body (`request.text()` — critical so HMAC verifies exact bytes, not re-serialized JSON).
3. Verifies HMAC-SHA256 using `WEBHOOK_SECRET` and `crypto.timingSafeEqual`.
4. Parses JSON; ignores events unless `event === "pull_request"` and `action` is `"opened"` or `"synchronize"`.
5. Queries PostgreSQL via Prisma: `prisma.repository.findFirst({ where: { repoId } })`. Skips if missing or `!repo.isEnabled`.
6. Exchanges `GITHUB_APP_ID` + `GITHUB_PRIVATE_KEY` + `installationId` for an installation-scoped Octokit client (`getInstallationOctokit`).
7. Fetches raw PR diff via `octokit.rest.pulls.get({ ..., mediaType: { format: "diff" } })`.
8. Calls `analyzeDiffAndPostReview()` in `dashboard/src/lib/ai.ts`:
   - Calls `ai.models.generateContent({ model: 'gemini-2.5-flash', ... })`.
   - Extracts `riskScore` and `usageMetadata.totalTokenCount`.
   - Posts comment via `octokit.rest.issues.createComment` (NOTE: always creates a new comment — not idempotent like the Python CLI!).
   - Inserts a `ReviewLog` row in PostgreSQL.

### 2.5 Workflow D — Dashboard OAuth, Repo Sync & Policy Override
1. User clicks **Sign in with GitHub** (`Sidebar.tsx`) -> NextAuth `GithubProvider` with scope `read:user user:email repo`.
2. NextAuth uses `PrismaAdapter` (persisting `User`/`Account`) but configures `session: { strategy: "jwt" }`. The `jwt` callback copies GitHub's `account.access_token` onto the JWT, and the `session` callback exposes `session.user.id` and `session.accessToken`.
3. User clicks **Sync GitHub** (`SyncButton.tsx`) -> `POST /api/repos/sync` calls `https://api.github.com/user/repos?per_page=100&sort=updated` and upserts each repo using the composite unique key `userId_repoId`.
4. User opens `/repositories/[id]` -> Server Component checks ownership -> renders `PolicyClient.tsx`.
5. Clicking **Save Policy** sends `PATCH /api/repos/[id]` -> verifies ownership -> updates `minSeverity`, `aiModel`, `ignorePaths`, `isEnabled`.

### 2.6 Workflow E — PR Description Generation (`describe-pr`)
1. `gitowl describe-pr owner/repo PR --post` fetches the PR diff via `GitHubClient.fetch_pr_diff`.
2. `describe_diff()` sends the diff with `DESCRIBE_SYSTEM_PROMPT` to the configured AI provider's `describe()` method.
3. `parse_describe_response()` extracts `{title, summary, changes}` into `PrDescription`.
4. `render_description()` formats Markdown; `merge_into_body()` wraps it in `<!-- gitowl-describe:begin -->` / `<!-- gitowl-describe:end -->`, replacing only its own section on re-runs while preserving hand-written text.

### 2.7 Workflow F — Offline Evaluation Harness (`python -m gitowl.eval`)
1. Importing `gitowl.eval` imports `mock_provider`, registering `eval-mock` in the provider registry as a side effect.
2. `load_cases()` reads sorted `*.diff` files and requires a matching `*.expected.json` (fails loudly with `FileNotFoundError` if missing).
3. `run_eval()` runs every case through the real `review_diff(..., semgrep_findings=[])` pipeline.
4. `score_case()` greedily matches findings to expected bugs by exact file + `abs(finding.line - expected.line) <= line_tolerance` (default `2`).
5. `aggregate()` micro-averages TP/FP/FN across all cases to compute overall Precision, Recall, and F1.
6. `--fail-under 0.80` in CI exits with code `1` if F1 drops below `0.80`.

### 2.8 Component Interaction & Deployment Architecture
- **Root Vercel Project** (`vercel.json`): Builds `playground/web` into `playground/web/dist` and maps `/api/(.*)` to Python serverless function `api/review.py`.
- **Dashboard Vercel Project** (`dashboard/vercel.json`): Separate Next.js deployment connected to pooled + unpooled PostgreSQL (`DATABASE_URL` / `DATABASE_URL_UNPOOLED`).
- **PyPI Package** (`.github/workflows/publish.yml`): Triggered on GitHub Release publication, uses **OIDC Trusted Publishing** (`id-token: write`) with no stored PyPI API token.

---

## 3. Complete Folder and File Breakdown

### 3.1 Root Configuration & Deployment Files
| Path | Purpose | Key Details |
|---|---|---|
| `pyproject.toml` | Python package metadata, deps, tool configs | `gitowl==0.1.0`, Python `>=3.11`, optional `semgrep` extra, console script `gitowl = "gitowl.cli:main"`, packages eval corpus data, strict `mypy` (`disallow_untyped_defs = true`) |
| `requirements.txt` | Pinned runtime dependencies | `httpx==0.28.1`, `python-dotenv==1.0.1`, `semgrep==1.97.0`, `unidiff==0.7.5` |
| `requirements-dev.txt` | Dev/test/CI tools | Includes `-r requirements.txt` + `pytest`, `pytest-cov`, `ruff`, `black`, `isort`, `mypy`, `pip-audit`, `pre-commit` |
| `vercel.json` | Playground Vercel config | Builds `playground/web`, outputs `playground/web/dist`, rewrites `/api/(.*)` -> `/api/review` |
| `.env.example` | Environment template | Documents `AI_PROVIDER`, `AI_BASE_URL`, `AI_MODEL`, `AI_API_KEY`, `GITHUB_TOKEN`, `SEMGREP_TIMEOUT_SECONDS`, `MAX_DIFF_LINES`, `LOG_LEVEL` |
| `.gitignore` | Secret & artifact exclusions | Ignores `.env`, `.env.*` (except `.env.example`), `*.pem`, `*.key`, `node_modules/`, `.venv/`, `.next/` |
| `README.md` | Public project documentation | Architecture Mermaid diagram, quickstart, CLI & Action setup |

### 3.2 Core Python Engine (`gitowl/`)
| Path | Purpose | Key Symbols | Interactions |
|---|---|---|---|
| `gitowl/__init__.py` | Package marker & version | `__version__ = "0.1.0"` | Imported by `cli.py` |
| `gitowl/__main__.py` | Enables `python -m gitowl` | Calls `cli.main()` | Delegates to `cli.py` |
| `gitowl/models.py` | Shared immutable/mutable contracts | `RiskLevel`, `Severity`, `FindingSource`, `Finding`, `UsageStats`, `ReviewResult`, `PrDescription` | Imported by nearly every module |
| `gitowl/logging_config.py` | One-time root logger setup | `setup_logging()`, `get_logger()` | Reads `LOG_LEVEL` env var |
| `gitowl/config.py` | Layered config loader | `AIConfig`, `ReviewPolicy`, `Config`, `ConfigError`, `load_config()` | `defaults < .gitowl.toml < env vars`; calls `load_dotenv(override=False)` |
| `gitowl/diff_utils.py` | Diff parsing, line mapping, compression | `DiffStats`, `parse_stats()`, `_naive_stats()`, `commentable_lines()`, `compress_diff()` | Uses `unidiff.PatchSet` with defensive fallback |
| `gitowl/policy.py` | Pure finding filtering | `severity_rank()`, `meets_threshold()`, `is_ignored()`, `apply_policy()` | Called before risk scoring in `reviewer.py` |
| `gitowl/risk.py` | Independent heuristic risk scorer | `_SENSITIVE_HINTS`, `touches_sensitive_paths()`, `heuristic_risk()`, `reconcile()` | Takes `max(ai_risk, heuristic)` |
| `gitowl/pricing.py` | USD cost estimation | `DEFAULT_PRICING`, `PricingTable`, `default_pricing_table()` | Returns `None` for unknown models (never guesses) |
| `gitowl/semgrep_runner.py` | Optional SAST wrapper | `SemgrepError`, `is_available()`, `scan_paths()`, `parse_semgrep_json()`, `scan_diff_files()`, `write_temp_and_scan()` | Uses `shutil.which` + `subprocess.run` |
| `gitowl/reviewer.py` | Central review orchestrator | `Review`, `review_diff()`, `_record_cost()`, `empty_review()` | Wires diff, AI, policy, pricing, risk |
| `gitowl/describe.py` | PR description generator | `DESCRIBE_BEGIN`, `DESCRIBE_END`, `describe_diff()`, `render_description()`, `merge_into_body()` | Uses `ai_client.get_provider` |
| `gitowl/suggest.py` | Inline suggestion builder | `InlineSuggestion`, `_body_for()`, `build_inline_suggestions()` | Filters using `diff_utils.commentable_lines()` |
| `gitowl/comment.py` | PR Markdown renderer | `COMMENT_MARKER`, `render_comment()`, `render_error_comment()`, `_finding_line()`, `_footer()` | Includes GitHub `suggestion` blocks & dismissed details |
| `gitowl/github_client.py` | GitHub REST API wrapper | `GitHubError`, `GitHubClient` (`fetch_pr_diff`, `fetch_pr_body`, `update_pr_body`, `post_review_comments`, `post_or_update_comment`, `fetch_pr_sha`, `post_check_run`) | Uses `httpx`, API version `2022-11-28` |
| `gitowl/dashboard.py` | Optional dashboard HTTP client | `PolicyDisabled`, `fetch_policy_override()`, `send_usage_metrics()` | Best-effort (5s timeout), only 403 aborts review |
| `gitowl/cli.py` | `argparse` CLI entrypoint | `cmd_review_diff`, `cmd_review_pr`, `cmd_describe_diff`, `cmd_describe_pr`, `cmd_providers`, `build_parser`, `main` | Exit codes: `0` OK, `2` Config/GitHub error, `3` AI error |

### 3.3 AI Provider Layer (`gitowl/ai_client/`)
| Path | Purpose | Key Symbols |
|---|---|---|
| `gitowl/ai_client/__init__.py` | Public exports | `AIProvider`, `AIProviderError`, `get_provider`, `register_provider` |
| `gitowl/ai_client/base.py` | Abstract base interface | `AIProvider` (`review` abstract, `describe` optional default raising `AIProviderError`) |
| `gitowl/ai_client/registry.py` | Plugin-style registry | `_REGISTRY`, `register_provider()`, `available_providers()`, `get_provider()` |
| `gitowl/ai_client/openai_compatible.py` | Shared `/chat/completions` HTTP client | `OpenAICompatibleProvider` (`_post_chat`, `review`, `describe`, `_usage_from`), `OpenRouterProvider`, `OpenAIProvider` |
| `gitowl/ai_client/ollama.py` | Local Ollama provider | `OllamaProvider` (`requires_api_key = False`, auto-appends `/v1`) |
| `gitowl/ai_client/prompt.py` | Prompt builders & strict JSON parsers | `SYSTEM_PROMPT`, `build_user_prompt()`, `_extract_json()`, `_coerce_risk()`, `_coerce_severity()`, `_clean_suggestion()`, `parse_review_response()`, `DESCRIBE_SYSTEM_PROMPT`, `build_describe_prompt()`, `parse_describe_response()` |

### 3.4 Evaluation Harness (`gitowl/eval/`)
| Path | Purpose | Key Symbols |
|---|---|---|
| `gitowl/eval/__init__.py` | Corpus loader & runner | `CASES_DIR`, `load_cases()`, `run_eval()` |
| `gitowl/eval/__main__.py` | CLI runner (`python -m gitowl.eval`) | `_mock_config()`, `_report_to_json()`, `_print_human()`, `main()` |
| `gitowl/eval/scoring.py` | Pure precision/recall/F1 math | `ExpectedBug`, `EvalCase`, `Match`, `Metrics`, `CaseResult`, `EvalReport`, `match()`, `score_case()`, `aggregate()` |
| `gitowl/eval/mock_provider.py` | Deterministic regex mock | `_DETECTORS` (5 rules, intentionally omits `subprocess(..., shell=True)`), `MockProvider`, `_scan()` |

### 3.5 Serverless Playground API (`api/`)
| Path | Purpose | Key Details |
|---|---|---|
| `api/review.py` | Vercel Python FastAPI endpoint | `POST /api/review`, `MAX_LINES = 500`, inserts repo root into `sys.path`, wraps `gitowl.reviewer.review_diff` |
| `api/requirements.txt` | Serverless Python deps | Mirrors root `requirements.txt` minus `semgrep`, plus `fastapi==0.115.6` and `pydantic==2.10.4` |

### 3.6 Playground Frontend (`playground/web/`)
Core functional files:
- `playground/web/vite.config.ts`: React plugin + dev proxy `/api -> http://127.0.0.1:8123`.
- `playground/web/src/api.ts`: Types (`Finding`, `ReviewResponse`, `Example`), `ReviewApiError`, `reviewDiff()`, `EXAMPLES` (4 built-in diffs: Security bug, Logic bug, Small refactor, Clean change).
- `playground/web/src/App.tsx`: Holds `diff`, `loading`, `result`, `error`, `isMobileMenuOpen` state; registers GSAP `ScrollTrigger`; lazy-loads WebGL `Orb`; wires sections (`HowItWorks`, `Screenshot`, `Try it live`, `Features`, `Setup`).
- `playground/web/src/components/DiffInput.tsx`: Example chips + syntax-highlighted overlay editor (transparent `<textarea>` layered over a scroll-synced `<pre>` using `useRef` + `useMemo`).
- `playground/web/src/components/ReviewOutput.tsx`: Renders risk pill, file/line stats, summary, findings, and suggested code blocks.
- Decorative/UI animation components: `BlurText`, `BorderGlow`, `ClickSpark`, `CustomCursor`, `FuzzyText`, `GlitchText`, `GooeyNav`, `GradualBlur`, `LiquidButton`, `Orb` (WebGL via `ogl`), `ResizableNavbar`, `ScrollFloat`, `ShimmerButton`, `Shuffle`, `SpotlightCard`, `TextType`.

### 3.7 Next.js Dashboard & GitHub App (`dashboard/`)
| Path | Purpose |
|---|---|
| `dashboard/prisma/schema.prisma` | PostgreSQL schema: NextAuth (`User`, `Account`, `Session`, `VerificationToken`) + GitOwl (`Repository`, `ReviewLog`) |
| `dashboard/src/lib/prisma.ts` | Singleton `PrismaClient` (reused across HMR reloads in dev via `global`) |
| `dashboard/src/lib/auth.ts` | NextAuth config: `PrismaAdapter` + `GithubProvider` (`repo` scope) + JWT session carrying GitHub `accessToken` |
| `dashboard/src/lib/github.ts` | `getInstallationOctokit(installationId)` using `@octokit/auth-app`, normalizes escaped `\\n` in private key |
| `dashboard/src/lib/ai.ts` | Calls `@google/genai` `gemini-2.5-flash`, posts comment via callback, writes `ReviewLog` |
| `dashboard/src/lib/utils.ts` | Tailwind `cn()` helper (`clsx` + `tailwind-merge`) |
| `dashboard/src/app/api/auth/[...nextauth]/route.ts` | NextAuth `GET`/`POST` handler |
| `dashboard/src/app/api/webhooks/github/route.ts` | HMAC-SHA256 verified GitHub PR webhook handler (`maxDuration = 60`) |
| `dashboard/src/app/api/policy/route.ts` | `GET /api/policy?repo=owner/name` (consumed by Python CLI `dashboard.py`) |
| `dashboard/src/app/api/webhooks/review-completed/route.ts` | `POST` endpoint to ingest CLI review metrics into `ReviewLog` |
| `dashboard/src/app/api/repos/sync/route.ts` | `POST` syncs user's up-to-100 GitHub repos via Octokit/fetch into Prisma |
| `dashboard/src/app/api/repos/[id]/route.ts` | `PATCH` updates repo policy with session + ownership verification |
| `dashboard/src/app/api/migrate/route.ts` | Temporary `GET` route running raw `ALTER TABLE` (technical debt / security risk!) |
| `dashboard/src/app/layout.tsx` | Root dark layout with `Outfit`/`Inter` fonts, `Providers`, `Sidebar` |
| `dashboard/src/app/page.tsx` + `components/HomeClient.tsx` | Server Component queries `ReviewLog` aggregates; Client Component renders cards + recent interventions |
| `dashboard/src/app/repositories/page.tsx` + `components/SyncButton.tsx` | Lists synced repos with Active/Offline status |
| `dashboard/src/app/repositories/[id]/page.tsx` + `components/PolicyClient.tsx` | Per-repo policy editor (`isEnabled`, `minSeverity`, `ignorePaths`, `aiModel`) |
| `dashboard/src/app/analytics/page.tsx` | Placeholder ("Analytics Engine Coming Soon") |
| `dashboard/src/app/settings/page.tsx` | Placeholder ("Settings Panel Coming Soon") |
| `dashboard/src/components/layout/Sidebar.tsx` | Animated navigation + GitHub Sign In / Sign Out |
| `dashboard/src/components/Providers.tsx` | Client wrapper for NextAuth `SessionProvider` |

### 3.8 CI/CD Workflows (`.github/workflows/`) & Examples
- `.github/workflows/ci.yml`: Two jobs on `push`/`pull_request` to `main`/`develop`:
  - `quality`: `ruff check`, `black --check`, `isort --check-only`, `mypy gitowl`, `pytest --cov=gitowl`, `python -m gitowl.eval --fail-under 0.80`.
  - `security`: `pip-audit -r requirements.txt || true`, `semgrep --config auto --error --quiet gitowl || true` (both non-blocking).
- `.github/workflows/gitowl-review.yml` (copied from `examples/gitowl-review.yml`): Runs `gitowl review-pr` on PR `opened`, `synchronize`, `reopened` with `contents: read`, `pull-requests: write`, `checks: write`.
- `.github/workflows/publish.yml`: Builds sdist/wheel and publishes to PyPI via OIDC Trusted Publishing on GitHub Release.

---

## 4. Code-Level Deep Dive

### 4.1 Configuration Precedence Engine (`gitowl/config.py`)
```python
# Precedence: defaults < .gitowl.toml < environment variables
load_dotenv(override=False)  # real OS/CI env vars always beat .env
```
- `_load_toml()` uses Python 3.11+ stdlib `tomllib.load()`. Missing file returns `{}`; malformed TOML raises `ConfigError`.
- `load_config(config_path: Path | None = None)` accepts an optional path so unit tests don't depend on CWD.
- Note an edge case: `AI_API_KEY` is intentionally **never** read from `.gitowl.toml` (only from env vars) so teams cannot accidentally commit secrets into repo config.
- `Config`, `AIConfig`, and `ReviewPolicy` are all `@dataclass(frozen=True)`, allowing safe functional updates via `dataclasses.replace()` in `dashboard.py`.

### 4.2 Shared Data Contracts (`gitowl/models.py`)
- `RiskLevel(str, Enum)`, `Severity(str, Enum)`, `FindingSource(str, Enum)`: Inheriting from `str` makes equality and serialization effortless (`.value` gives `"Low"`, `"error"`, `"semgrep"`).
- `UsageStats` is `frozen=True`: the provider captures token counts and latency first; `reviewer._record_cost()` replaces it with a priced copy via `dataclasses.replace(usage, estimated_cost_usd=cost)`.
- `Finding.location()` returns `"(general)"` if no file, `"file:line"` if line present, or `"file"` otherwise.

### 4.3 Core Review Orchestrator (`gitowl/reviewer.py`)
Step-by-step execution inside `review_diff(diff, config, *, semgrep_findings=None)`:
1. `stats = parse_stats(diff)` — computes `files_changed`, `added_lines`, `removed_lines`, `changed_files`.
2. `prepared = compress_diff(diff, config.max_diff_lines)` — caps oversized diffs while keeping headers.
3. `provider = get_provider(config.ai)` -> `result = provider.review(prepared, findings)`.
4. `result.findings = apply_policy(result.findings, config.policy)` — **crucial ordering:** policy filtering runs *before* risk scoring so dropped/ignored findings never inflate PR risk.
5. `_record_cost(result, config)` — estimates cost via `PricingTable(config.pricing_overrides)`.
6. `heuristic = heuristic_risk(stats, result.findings)` -> `final_risk = reconcile(result.risk, heuristic)`.
7. Returns `Review(result=result, stats=stats)`.

**Why this ordering matters:** If an `error` finding is in an ignored path (e.g., `tests/**`), dropping it before step 6 prevents the PR from being falsely flagged `High` risk.

### 4.4 Diff Parsing, Commentable Lines & Compression (`gitowl/diff_utils.py`)
- `parse_stats()` wraps `unidiff.PatchSet(diff)` in a `try/except`, falling back to `_naive_stats()` when a malformed/truncated diff fails strict hunk-length checks.
- `commentable_lines()` solves a real GitHub REST API pitfall: **GitHub rejects inline PR review comments with HTTP `422` if `line` is not on the RIGHT side (added or context line) of a diff hunk.** It checks `line.target_line_no is not None and (line.is_added or line.is_context)`.
- `compress_diff()` tracks a `budget = max_lines`. Structural headers (`diff `, `index `, `--- `, `+++ `, `@@`) are always kept even after budget hits 0, preserving diff structure for the LLM while eliding excess body lines and appending a truncation marker.

### 4.5 Policy Filtering Engine (`gitowl/policy.py`)
- Pure functions, zero I/O.
- `is_ignored()` normalizes Windows backslashes (`replace("\\", "/")`) and matches both `pattern` and `**/{pattern}` via `fnmatch`, so bare `*.md` matches nested `src/docs/foo.md`.
- General findings (`finding.file is None`) bypass path ignoring and are gated only by `min_severity`.

### 4.6 Heuristic Risk Scoring & Reconciliation (`gitowl/risk.py`)
Deterministic safety net preventing an LLM from under-reporting risk:
- **HIGH** if any of:
  - `error_findings > 0`
  - Sensitive path touched (`auth`, `login`, `password`, `secret`, `token`, `crypto`, `security`, `payment`, `migration`, `Dockerfile`, `.github/workflows`, `requirements`, `settings`) **AND** `total_changed_lines >= 50`
  - `total_changed_lines >= 500` OR `files_changed >= 15`
- **MEDIUM** if any of:
  - `warning_findings > 0` OR sensitive path touched
  - `total_changed_lines >= 100` OR `files_changed >= 5`
- **LOW** otherwise.
- `reconcile(ai_risk, heuristic)` returns whichever has the higher `_RANK` (`LOW=0 < MEDIUM=1 < HIGH=2`). It can **only raise** risk, never lower it.

### 4.7 AI Client Strategy/Registry & Prompt Parsing (`gitowl/ai_client/`)
- **Registry Pattern** (`registry.py`): `@register_provider` decorator stores classes by lowercase `name`. Adding a new provider requires zero changes to `reviewer.py` or `cli.py`.
- **Template Method / Inheritance** (`openai_compatible.py`): `OpenAICompatibleProvider` implements `_post_chat()` once with `temperature: 0.1` and `_REQUEST_TIMEOUT_SECONDS = 120.0`. `OpenRouterProvider` adds `HTTP-Referer` and `X-Title`; `OllamaProvider` sets `requires_api_key = False` and normalizes `/v1`.
- **Prompt Injection Framing** (`prompt.py`): Wraps untrusted diffs inside `<diff>...</diff>` tags.
- **Defensive JSON Extraction** (`_extract_json`): Uses `content.find("{")` and `content.rfind("}")` to tolerate LLMs wrapping JSON in ```` ```json ```` fences or prose.
- **Graceful Coercion**: Unknown `risk` defaults to `MEDIUM`; unknown `severity` defaults to `WARNING`; `_clean_suggestion()` strips accidental Markdown fences from replacement code.
- **False-Positive Dismissal**: Any Semgrep finding whose `rule_id` appears in `dismissed_rule_ids` is moved to `ReviewResult.dismissed` (rendered inside a collapsed `<details>` block for audit transparency).

### 4.8 GitHub REST Client & Idempotency (`gitowl/github_client.py` & `comment.py`)
- Uses `X-GitHub-Api-Version: 2022-11-28`.
- **Idempotency via HTML marker:** Every PR summary comment begins with `<!-- gitowl-review -->`. Before posting, `_existing_comment_id()` lists PR comments; if the marker exists, it `PATCH`es that comment instead of creating spam duplicates on every `git push` (`synchronize` event).
- **Check Runs:** `cli.py` maps `LOW -> "success"`, `MEDIUM -> "neutral"`, `HIGH -> "failure"`. Best-effort — a failure to post a Check Run logs a warning without failing the review.
- **Error Commenting:** If GitHub fetch or AI fails and `--post` is set, `_post_error()` posts a branded error comment + failing Check Run so failures are visible directly in the PR UI.
- **Limitation:** `_existing_comment_id()` only reads the first page of comments (default 30 comments per GitHub API page — no pagination).

### 4.9 Inline Suggestions (`gitowl/suggest.py`) & Semgrep (`semgrep_runner.py`)
- `build_inline_suggestions()` intersects findings (having `suggestion`, `file`, `line`) against `commentable_lines(diff)` before sending a single batched `event: "COMMENT"` review call via `POST /pulls/{pr}/reviews`.
- `semgrep_runner.scan_paths()` treats exit code `1` as non-fatal (Semgrep returns `1` when findings exist!). Only missing/invalid JSON or exit codes outside `(0, 1)` raise `SemgrepError`.

### 4.10 Dashboard Webhook & AI Bug Analysis (`dashboard/src/app/api/webhooks/github/route.ts` & `lib/ai.ts`)
Key implementation details in the webhook handler:
1. `export const maxDuration = 60;` — extends Vercel serverless timeout for LLM calls.
2. Uses `crypto.timingSafeEqual` for constant-time HMAC-SHA256 verification (mitigates timing attacks).
   - **Edge case:** `crypto.timingSafeEqual` throws a `RangeError` if `Buffer.from(signature).length !== Buffer.from(digest).length`!
3. **Real bug fixed earlier in this session** in `dashboard/src/lib/ai.ts`:
   - Line 66 previously had `\${diff}` (escaped dollar sign), so Gemini literally received `${diff}` instead of the actual PR diff, responding `"Please provide the Git diff you would like me to review"`. Fixed to `${diff}` in commit `6cef970`.
   - `riskScore` parsing previously checked case-sensitive `"High"` / `"Low"` even though the prompt asks for `[HIGH / MEDIUM / LOW]`. Updated to case-insensitive `[HIGH]` / `[LOW]`.

### 4.11 Playground Serverless Endpoint (`api/review.py`) & Diff Editor (`DiffInput.tsx`)
- `api/review.py` adds repo root to `sys.path` so Vercel's Python runtime can import `gitowl`.
- Enforces `MAX_LINES = 500` before calling `review_diff()` to cap public unauthenticated abuse/cost.
- `DiffInput.tsx` implements a lightweight syntax-highlighted diff editor **without Monaco/CodeMirror**: a transparent `<textarea>` sits directly above a `<pre>`, synchronized via `handleScroll` (`preRef.current.scrollTop = e.currentTarget.scrollTop`) and memoized line classification via `useMemo`.

### 4.12 Evaluation Harness Scoring Math (`gitowl/eval/scoring.py` & `mock_provider.py`)
- Greedy deterministic bipartite matching: for each `ExpectedBug` in order, claims the first unmatched `Finding` with matching `file` and `abs(finding.line - expected.line) <= line_tolerance`.
- Computes:
  - $\text{Precision} = \frac{TP}{TP + FP}$
  - $\text{Recall} = \frac{TP}{TP + FN}$
  - $F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$
- **Micro-averaging** (`aggregate`): sums TP, FP, FN across all cases before computing Precision/Recall/F1 (so larger cases contribute proportionally).
- `mock_provider.py` intentionally omits a detector for `subprocess(..., shell=True)` so false-negative accounting is genuinely tested!

---

## 5. Technical Concepts Behind the Project

| Concept | Level | How GitOwl Actually Uses It |
|---|---|---|
| React State, Hooks (`useState`, `useEffect`, `useRef`, `useMemo`) | Beginner–Int. | `App.tsx` manages async review state; `DiffInput.tsx` syncs scroll via `useRef` and memoizes line highlighting via `useMemo` |
| Lazy Loading (`React.lazy` + `Suspense`) | Intermediate | `App.tsx` lazy-loads WebGL `Orb` component so first paint isn't blocked |
| Async/Await & Promises | Beginner–Int. | `api.ts` `fetch`, `Promise.all` in `/api/repos/sync`, Next.js Route Handlers |
| Next.js Server vs. Client Components | Intermediate | `page.tsx`, `repositories/page.tsx`, `repositories/[id]/page.tsx` query Prisma directly on the server and pass serialized props to Client Components (`HomeClient`, `PolicyClient`) |
| FastAPI + Pydantic Validation | Beginner–Int. | `api/review.py` auto-validates `ReviewRequest` JSON and serializes `ReviewResponse`, returning `422` on invalid schemas |
| REST API & HTTP Semantics | Beginner–Int. | `200`, `201`, `400`, `401`, `403`, `404`, `413`, `500`, `502`; `GET`/`POST`/`PATCH` |
| Unified Diff Format | Intermediate | `---`/`+++`, `@@ -old +new @@`, `+` added, `-` removed, ` ` context; RIGHT-side line numbers |
| GitHub REST API & App Auth | Advanced | Personal/Actions token (`Bearer`) in Python vs. RS256 App JWT -> Installation Access Token via `@octokit/auth-app` in Dashboard |
| Webhook Security (HMAC-SHA256 + `timingSafeEqual`) | Advanced | Prevents forged webhook payloads and timing side-channel leaks |
| NextAuth JWT vs. Database Sessions | Advanced | Uses `PrismaAdapter` for users/accounts but `strategy: "jwt"` so `access_token` is carried in the JWT cookie |
| Prisma ORM & Composite Unique Keys | Intermediate | `@@unique([userId, repoId])` enables idempotent `upsert` during repo sync |
| Dataclasses, ABC, Strategy & Registry Patterns | Intermediate | `models.py`, `ai_client/base.py`, `ai_client/registry.py` |
| Side-Effect Registration | Advanced | Importing `gitowl.eval` imports `mock_provider`, triggering `@register_provider` |
| Pure Functions & Testability | Intermediate | `policy.py`, `risk.py`, `pricing.py`, `eval/scoring.py` have zero I/O |
| OIDC Trusted Publishing | Advanced | `.github/workflows/publish.yml` publishes to PyPI using short-lived GitHub OIDC tokens (`id-token: write`), eliminating long-lived secrets |

---

## 6. Security, Performance, and Scalability Analysis

### 6.1 Security Audit (Implemented Protections vs. Vulnerabilities)

| Area | Implemented Protections | Gaps / Vulnerabilities & Recommendations |
|---|---|---|
| Webhook Verification | HMAC-SHA256 on raw body + `crypto.timingSafeEqual` | Length mismatch throws `RangeError` (500 instead of 401); check `Buffer.length` first. Missing replay protection (`x-github-delivery` dedup). |
| Public Playground Endpoint | `MAX_LINES = 500` caps diff lines | **No rate limiting** (IP/token bucket), **no character/byte cap** (500 lines of 100 KB each = 50 MB!), **no CORS policy**, **no timeout guard** on upstream abuse. |
| Dashboard API Auth | `PATCH /api/repos/[id]` checks session + ownership; `/api/repos/sync` checks session | **`GET /api/policy`** is unauthenticated (exposes repo policy metadata). **`POST /api/webhooks/review-completed`** is unauthenticated (anyone can inject fake `ReviewLog` rows!). **`GET /api/migrate`** is unauthenticated and runs raw `ALTER TABLE`! |
| Prompt Injection | Diffs wrapped in `<diff>...</diff>` tags | Soft framing only — malicious code comments can still try to instruct the LLM to return `risk: "Low"` or empty findings. Mitigation: heuristic risk floor (`risk.py`) helps catch large/sensitive changes, but can't catch subtle logic bugs if the LLM hides findings. |
| Secret Management | `.env` git-ignored; `AI_API_KEY` never read from `.gitowl.toml`; PyPI uses OIDC | `dashboard/src/lib/auth.ts` stores GitHub OAuth `access_token` with broad `repo` scope inside the JWT. No secret rotation/masking in `render_error_comment` if an upstream error echoes a key fragment. |
| Error Exposure | `api/review.py` catches `AIProviderError` -> `502` | `api/review.py` returns `str(e)` directly (`f"review failed upstream: {str(e)}"`), which leaks upstream response body snippets (up to 300 chars). |
| Subprocess Execution | `semgrep_runner.py` passes arg list (`shell=False`) | File paths starting with `-` could theoretically be parsed as flags if not preceded by `--`. |
| Supply Chain | Dependencies pinned in `requirements.txt`; `pip-audit` in CI | `pip-audit` and `semgrep` in `ci.yml` end with `\|\| true` (non-blocking). |

### 6.2 Real Bugs & Technical Debt Discovered in Source Code
These are **verified directly from the codebase** (huge bonus points in senior engineering interviews!):

1. **Dashboard Metrics Payload Mismatch (Broken Integration!):**
   - `gitowl/dashboard.py` sends **snake_case**: `{"repo", "pr_number", "risk", "prompt_tokens", "completion_tokens", "total_tokens", "estimated_cost_usd", "latency_ms", "model"}` to `POST GITOWL_DASHBOARD_URL`.
   - `dashboard/src/app/api/webhooks/review-completed/route.ts` expects **camelCase**: `{ repoFullName, prNumber, riskScore, tokensUsed, cost, latency }`.
   - **Impact:** Metrics sent from the Python CLI to the dashboard endpoint will always return `400 Missing required fields`!
2. **Webhook `diff` Escaping Bug (Fixed during this session):**
   - `dashboard/src/lib/ai.ts` had `\${diff}` instead of `${diff}`, sending literal text to Gemini.
3. **Unauthenticated Migration Route (`dashboard/src/app/api/migrate/route.ts`):**
   - Raw `ALTER TABLE` exposed on a public `GET` endpoint. Should be removed and replaced with proper Prisma migrations.
4. **Hardcoded `gemini-2.5-flash` in `dashboard/src/lib/ai.ts`:**
   - Ignores the `model` parameter passed from `repo.aiModel`! The policy editor lets admins pick `gpt-4o`, `claude-3.5-sonnet`, etc., but `lib/ai.ts` ignores it completely.
5. **Non-Idempotent Webhook Comments:**
   - Unlike `gitowl/github_client.py` (which updates its existing `<!-- gitowl-review -->` comment), the dashboard webhook calls `issues.createComment` every time, spamming the PR on every push.
6. **Hardcoded "Google Gemini API" footer in `playground/web/src/App.tsx`:**
   - Footer says diffs use Google Gemini API even when the backend is configured with OpenRouter or Sybil Hub.
7. **Prisma Query Logging in Production (`dashboard/src/lib/prisma.ts`):**
   - `log: ["query"]` logs every SQL query even in production.
8. **Outdated `playground/README.md`:**
   - Still references `uvicorn playground.api.review:app` and `Root Directory: playground`, whereas the file moved to `api/review.py` with root `vercel.json`.

### 6.3 Performance Bottlenecks & Scalability Limits
- **Synchronous blocking HTTP calls** in `gitowl/ai_client/openai_compatible.py` and `api/review.py`: `def review()` uses sync `httpx.post()` inside FastAPI (runs in a threadpool, holding a worker thread for up to 120s).
- **Serverless timeout mismatch**: `api/review.py` uses `httpx` timeout `120s`, while Vercel Hobby serverless functions time out far earlier (10–60s).
- **Unbounded comment listing**: `github_client._existing_comment_id()` fetches only page 1 (30 comments max) on active PRs.
- **No caching**: Repeated reviews of unchanged diffs re-call the LLM; no content-hash caching (e.g., SHA-256 of normalized diff + model + prompt version).
- **Dashboard `Home` page (`dashboard/src/app/page.tsx`)**: Loads **all** `ReviewLog` rows for all user repos into Node.js memory to sum tokens/cost instead of using SQL aggregates (`prisma.reviewLog.aggregate()`).
- **No background queue for GitHub App webhook**: `POST /api/webhooks/github` runs the full LLM call synchronously inside the HTTP handler. GitHub recommends returning `202` within **10 seconds**; slow LLM calls risk webhook timeouts and duplicate retries.

### 6.4 Production-Readiness Roadmap
1. Fix payload contract mismatch between `gitowl/dashboard.py` and `review-completed/route.ts` + add HMAC/API-key auth.
2. Remove `dashboard/src/app/api/migrate/route.ts` and manage schema via `prisma migrate deploy`.
3. Add rate limiting (Upstash Redis) + byte-size limit (`MAX_BYTES`) to `api/review.py`.
4. Move GitHub App webhook processing onto a queue (Inngest / Trigger.dev / SQS) and respond `202 Accepted` immediately.
5. Add comment marker idempotency + honor `repo.aiModel` in `dashboard/src/lib/ai.ts`.
6. Replace in-memory `ReviewLog` reduction in `dashboard/src/app/page.tsx` with `prisma.reviewLog.aggregate()`.
7. Add length check before `crypto.timingSafeEqual` and dedup on `x-github-delivery`.

---

## 7. Testing and Debugging

### 7.1 Existing Test Suite (166 Passing Tests)
Verified by running `.\.venv\Scripts\python.exe -m pytest -q --no-header` during repository analysis:
**Result:** `166 passed in 1.31s`

Test files under `tests/`:
- `test_cli.py`, `test_comment.py`, `test_config.py`, `test_describe.py`, `test_diff_utils.py`, `test_eval.py`, `test_github_client.py`, `test_policy.py`, `test_pricing.py`, `test_prompt_parsing.py`, `test_providers.py`, `test_reviewer.py`, `test_risk.py`, `test_semgrep_runner.py`, `test_suggest.py`.
- Shared fixture: `tests/fixtures/sample.diff`, `tests/conftest.py`.

**Coverage gap (honest verification):** There are **zero automated tests** for:
- `api/review.py` (FastAPI route, 400/413/500/502 responses)
- `playground/web/` (React components)
- `dashboard/` (Next.js API routes, webhook HMAC verification, Prisma queries, `lib/ai.ts`)

### 7.2 Eval Harness Verification
Offline precision/recall evaluation runs in CI as a merge gate:
```powershell
.\.venv\Scripts\python.exe -m gitowl.eval --fail-under 0.80
```
Live evaluation against your configured `.env` provider:
```powershell
.\.venv\Scripts\python.exe -m gitowl.eval --live --json
```

Verified offline run (`eval-mock`) across all **12** corpus cases in `gitowl/eval/cases/`:
| Case | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| `benign_rename` | 0 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| `clean` | 0 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| `command_injection` | 0 | 0 | 1 | 0.000 | 0.000 | 0.000 |
| `eval_input` | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `hardcoded_secret` | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `multi_bug` | 2 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `shell_injection` | 0 | 0 | 1 | 0.000 | 0.000 | 0.000 |
| `sql_fstring` | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `sql_injection` | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `unsafe_deserialization` | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `weak_hash` | 1 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| `yaml_load` | 0 | 0 | 1 | 0.000 | 0.000 | 0.000 |
| **AGGREGATE** | **8** | **0** | **3** | **1.000** | **0.727** | **0.842** |

Passes CI gate `F1 >= 0.80` (`0.842 >= 0.80`).

### 7.3 How to Run Tests, Linters, and Type Checks
```powershell
# Unit & integration tests with coverage
.\.venv\Scripts\python.exe -m pytest --cov=gitowl --cov-report=term-missing

# Linting & formatting (matches CI)
.\.venv\Scripts\ruff.exe check gitowl tests
.\.venv\Scripts\black.exe --check gitowl tests
.\.venv\Scripts\isort.exe --check-only gitowl tests

# Strict type checking
.\.venv\Scripts\mypy.exe gitowl
```

### 7.4 Debugging Workflows & Common Failure Scenarios
| Symptom | Root Cause | How to Diagnose / Fix |
|---|---|---|
| `429 Too Many Requests` / `free_tier_new_account_hold` | Provider rate limit or new account cooldown | Check provider dashboard; switch `AI_PROVIDER`/`AI_MODEL` in `.env` |
| `503 Service Unavailable` | Model overloaded | Switch to faster/available model (e.g., `gemini-3.1-flash-lite` or `Qwen/Qwen3-Coder-Next-FP8`) |
| `Could not parse ... review JSON` | Model emitted non-JSON or truncated output | Run with `--log-level DEBUG`; check `max_diff_lines` and model instruction-following |
| GitHub `422 Unprocessable Entity` on inline comment | Line number not on RIGHT side of hunk | Verify `diff_utils.commentable_lines(diff)` includes `(file, line)` |
| Bot replies "Please provide the Git diff" | Escaped `\${diff}` in `dashboard/src/lib/ai.ts` | Fixed in commit `6cef970`; ensure Vercel dashboard redeployed |
| `401 Invalid signature` on webhook | `WEBHOOK_SECRET` mismatch or body parsed before HMAC | Compare raw `request.text()` HMAC with `x-hub-signature-256` |
| CLI metrics never appear in dashboard | Payload mismatch (`snake_case` vs `camelCase`) | Fix `dashboard.py` / `review-completed/route.ts` contract |

### 7.5 Recommended Additional Tests
1. FastAPI `TestClient` tests for `api/review.py` (empty diff `400`, >500 lines `413`, `ConfigError` `500`, `AIProviderError` `502`, valid `200`).
2. Vitest/Jest tests for `dashboard/src/app/api/webhooks/github/route.ts` (missing signature, wrong length signature, invalid HMAC, valid HMAC, ignored action, disabled repo).
3. Unit test for `dashboard/src/lib/ai.ts` asserting the actual diff string is interpolated into the Gemini prompt (prevents regression of the `\${diff}` bug!).
4. Contract test ensuring `gitowl/dashboard.py` JSON keys match `review-completed/route.ts`.

---

## 8. Deployment and Production Workflow

### Local Development
```powershell
# 1. Python engine + Playground API (from repo root)
.\.venv\Scripts\python.exe -m venv .venv
.\.venv\Scripts\pip.exe install -r requirements-dev.txt
.\.venv\Scripts\pip.exe install fastapi==0.115.6 pydantic==2.10.4
.\.venv\Scripts\python.exe -m uvicorn api.review:app --reload --port 8123

# 2. Playground Frontend (new terminal)
cd playground\web
npm install
npm run dev

# 3. Dashboard (separate terminal, requires PostgreSQL + GitHub App env vars)
cd dashboard
npm install
npx prisma generate
npx prisma db push
npm run dev
```

### Environment Variables (Placeholders Only — Never Commit Secrets)
| Variable | Subsystem | Purpose |
|---|---|---|
| `AI_PROVIDER` | Engine / Playground | `openrouter` \| `openai` \| `ollama` |
| `AI_BASE_URL` | Engine / Playground | OpenAI-compatible base URL (e.g., `https://api.hub.sybil.com/v1`) |
| `AI_MODEL` | Engine / Playground | Model ID (e.g., `Qwen/Qwen3-Coder-Next-FP8`, `gemini-3.1-flash-lite`) |
| `AI_API_KEY` | Engine / Playground | `<YOUR_AI_API_KEY>` (not needed for Ollama) |
| `GITHUB_TOKEN` | Engine / CLI | `<YOUR_GITHUB_PAT_OR_ACTIONS_TOKEN>` |
| `GITOWL_DASHBOARD_URL` | Engine (Optional) | Base URL of deployed dashboard for policy/metrics |
| `SEMGREP_TIMEOUT_SECONDS` | Engine | Default `60` |
| `MAX_DIFF_LINES` | Engine | Default `2000` |
| `LOG_LEVEL` | Engine | Default `INFO` |
| `DATABASE_URL` | Dashboard | `<POSTGRES_POOLED_URL>` |
| `DATABASE_URL_UNPOOLED` | Dashboard | `<POSTGRES_DIRECT_URL>` |
| `NEXTAUTH_SECRET` | Dashboard | `<RANDOM_NEXTAUTH_SECRET>` |
| `GITHUB_ID` / `GITHUB_SECRET` | Dashboard | `<GITHUB_OAUTH_APP_CREDS>` |
| `GITHUB_APP_ID` / `GITHUB_PRIVATE_KEY` | Dashboard Webhook | `<GITHUB_APP_ID>` / `<PEM_PRIVATE_KEY_WITH_ESCAPED_NEWLINES>` |
| `WEBHOOK_SECRET` | Dashboard Webhook | `<GITHUB_WEBHOOK_SECRET>` |
| `GEMINI_API_KEY` | Dashboard Webhook | `<YOUR_GEMINI_API_KEY>` |

---

## 9. Extremely Advanced Interview Preparation (Levels 1–7)

### Level 1: Beginner
**Q1: What is GitOwl and what problem does it solve?**
- **Answer:** GitOwl is an AI-assisted code review engine that reviews GitHub pull requests automatically. It summarizes changes, flags bugs and security flaws with OWASP references, assigns a Low/Medium/High risk score, and can post one-click inline fix suggestions.
- **Concept:** Pull requests are code change proposals; automating first-pass review reduces senior engineer bottlenecks.
- **GitOwl Application:** Core engine in `gitowl/`, web demo in `playground/web` + `api/review.py`, hosted GitHub App & policy portal in `dashboard/`.
- **Follow-up:** *How is it different from just pasting code into ChatGPT?*
  - Strong answer: GitOwl integrates directly into GitHub Actions/webhooks, parses unified diffs for valid RIGHT-side line numbers, optionally reconciles Semgrep findings to reduce false positives, enforces team-shared `.gitowl.toml` policy, and applies an independent heuristic risk floor.

**Q2: What is a unified diff?**
- **Answer:** A text format showing only changed lines with `---`/`+++` file headers, `@@ -old +new @@` hunk headers, `+` added lines, `-` removed lines, and context lines.
- **GitOwl Application:** Parsed with `unidiff.PatchSet` in `gitowl/diff_utils.py`.

### Level 2: Basic Technical
**Q3: Why does `api/review.py` enforce `MAX_LINES = 500` when `gitowl/config.py` already has `MAX_DIFF_LINES = 2000`?**
- **Answer:** `api/review.py` is a public, unauthenticated endpoint with no owner approving requests. Capping at 500 lines rejects abusive payloads with HTTP `413` before spending tokens or running diff compression.
- **Follow-up:** *Is line-count validation sufficient against abuse?*
  - Strong answer: No — 500 minified lines could still be megabytes. I would also add a byte-size limit (`Content-Length` / `len(diff)`) and IP-based rate limiting.

**Q4: What HTTP status codes does `api/review.py` return and why?**
- **Answer:** `200` on success, `400` on empty diff, `413` (Payload Too Large) when >500 lines, `422` (automatic from FastAPI/Pydantic) on invalid request schema, `500` on `ConfigError`, `502` (Bad Gateway) on upstream `AIProviderError`.

**Q5: How does GitOwl avoid spamming a PR with duplicate comments on every push?**
- **Answer:** `gitowl/comment.py` embeds `<!-- gitowl-review -->` at the top. `GitHubClient._existing_comment_id()` searches existing comments for that marker and uses `PATCH` to update it in place instead of `POST`ing a new one. (I also know the Dashboard webhook currently lacks this idempotency and always calls `createComment` — a known gap.)

### Level 3: Intermediate
**Q6: Why does `apply_policy()` run BEFORE `heuristic_risk()` in `reviewer.py`?**
- **Answer:** Because ignored or sub-threshold findings shouldn't inflate the PR risk score. If `tests/**` is ignored and contains an `error`-severity finding, filtering first prevents a false `High` risk score and failing Check Run.

**Q7: Explain the Registry / Strategy pattern in `gitowl/ai_client/`.**
- **Answer:** Every AI provider inherits from `AIProvider` (`base.py`) and registers itself via `@register_provider` in `registry.py`. `reviewer.py` only calls `get_provider(config.ai)`. Adding Anthropic, Bedrock, or a custom provider requires zero changes to the orchestrator.

**Q8: How does `DiffInput.tsx` achieve syntax highlighting without a heavy library like Monaco?**
- **Answer:** It stacks a transparent `<textarea>` over a `<pre>` with identical font/padding/line-height. `useMemo` highlights lines (`+`, `-`, `@@`, headers), and `onScroll` copies `scrollTop`/`scrollLeft` from the `<textarea>` to the `<pre>` via a `useRef`.
- **Trade-off:** Tiny bundle size and fast load, vs. harder soft-wrap alignment edge cases.

### Level 4: Advanced
**Q9: Why does `gitowl/suggest.py` check `commentable_lines(diff)` before calling GitHub's Reviews API?**
- **Answer:** GitHub's `POST /pulls/{pr}/reviews` rejects the **entire batch** with HTTP `422` if even one inline comment targets a line not on the RIGHT side of a hunk (e.g., an unchanged line outside context or a deleted line). Filtering against `unidiff`'s `target_line_no` for added/context lines eliminates batch failures.

**Q10: Explain how GitHub App authentication in `dashboard/src/lib/github.ts` differs from `GITHUB_TOKEN` in `gitowl/github_client.py`.**
- **Answer:** `GITHUB_TOKEN` is a pre-scoped PAT or Actions workflow token sent directly as `Bearer`. A GitHub App signs a short-lived RS256 JWT with `GITHUB_APP_ID` + `GITHUB_PRIVATE_KEY`, exchanges it for a short-lived installation access token scoped to that `installationId`, and `@octokit/auth-app` automates that handshake and refresh.

**Q11: Why must the webhook handler read `await request.text()` instead of `await request.json()` before HMAC verification?**
- **Answer:** HMAC-SHA256 is computed over the exact raw bytes GitHub sent. Parsing and re-stringifying JSON can change whitespace or key order, causing valid signatures to fail verification.

### Level 5: Very Advanced
**Q12: What is a subtle bug with `crypto.timingSafeEqual(Buffer.from(signature), Buffer.from(digest))` in the webhook handler?**
- **Answer:** `timingSafeEqual` requires both buffers to be the **exact same byte length**, otherwise it throws a `RangeError` (causing a `500` instead of `401`). Fix: check `sigBuf.length !== digBuf.length` first and return `401`.

**Q13: How does your eval harness avoid circular validation ("testing the mock against itself")?**
- **Answer:** `mock_provider.py` does **not** read `.expected.json`. It independently scans `+` lines with regexes and intentionally omits a detector for `subprocess(..., shell=True)`, guaranteeing at least one real false negative so FN counting and precision/recall/F1 math are genuinely exercised.

**Q14: What real bugs or architectural inconsistencies exist in your own codebase right now?**
- **Answer (shows massive seniority & ownership):**
  1. **Contract mismatch:** `gitowl/dashboard.py` sends snake_case JSON, while `dashboard/src/app/api/webhooks/review-completed/route.ts` expects camelCase (and lacks authentication).
  2. **Divergent review pipelines:** The GitHub App webhook (`lib/ai.ts`) uses `@google/genai` directly instead of calling the Python engine, so it bypasses Semgrep, `policy.py`, `risk.py`, and idempotent comment updates — and even ignores the `repo.aiModel` parameter!
  3. **Security debt:** `dashboard/src/app/api/migrate/route.ts` is an unauthenticated `GET` running raw `ALTER TABLE`.
  4. **Dashboard aggregation:** `dashboard/src/app/page.tsx` loads all `ReviewLog` rows into memory instead of using `prisma.reviewLog.aggregate()`.

### Level 6: Expert-Level Architecture & System Design
**Q15: How would you redesign GitOwl to handle 10,000 PR webhooks per minute reliably?**
- **Answer:**
  1. Decouple ingestion from execution: `POST /api/webhooks/github` verifies HMAC, checks `x-github-delivery` idempotency in Redis, pushes a job onto SQS/Kafka/Inngest, and returns `202 Accepted` in `<100ms`.
  2. Autoscaling Python worker pool consumes jobs, fetches diffs (streaming/chunking large diffs), runs Semgrep in isolated ephemeral containers, and invokes LLMs with exponential backoff, jitter, and provider fallback.
  3. Cache review results keyed by `sha256(normalized_diff + model + prompt_version + policy)`.
  4. Unify both pipelines so the webhook invokes the Python core engine (eliminating duplicated logic).

**Q16: How do you mitigate indirect prompt injection in an AI code reviewer?**
- **Answer:** Treat code/PR content as untrusted input:
  1. Delimit diffs (`<diff>...</diff>`).
  2. Never give the LLM tool access or write permissions directly — it only outputs structured JSON.
  3. Validate output strictly with schema/coercion (`_coerce_risk`, `_coerce_severity`).
  4. Run deterministic **independent** checks (Semgrep + `heuristic_risk()` where `reconcile` can only *raise* risk, never lower it).
  5. Keep human approval mandatory before merging or applying `suggestion` commits.

### Level 7: Extremely Difficult Cross-Questioning
**Q17: "Your README says you drastically reduce false positives, yet `parse_review_response()` lets the LLM unilaterally dismiss any Semgrep finding via `dismissed_rule_ids`. Isn't that dangerous?"**
- **Strong Answer:** That's a valid trade-off. If an attacker injects a comment convincing the LLM to dismiss a SQL injection `rule_id`, a real vulnerability gets hidden from the main findings list. In GitOwl, dismissed findings aren't silently deleted — they're preserved in `ReviewResult.dismissed` and rendered in a `<details>` audit section. For high-stakes production repos, I'd add a policy allowlist so `ERROR`-severity SAST findings can never be dismissed by the LLM without human review.

**Q18: "You use `strategy: 'jwt'` in NextAuth AND store GitHub's `access_token` in the JWT cookie. What are the security implications?"**
- **Strong Answer:** NextAuth encrypts/signs JWT cookies (JWE with `NEXTAUTH_SECRET`), so browsers can't read `access_token` directly — however, placing a long-lived `repo`-scoped OAuth token inside a stateless JWT increases blast radius if `NEXTAUTH_SECRET` leaks and makes immediate server-side token revocation harder compared to database sessions storing tokens in the `Account` table. Switching to database sessions (already backed by `PrismaAdapter`!) or scoping tokens down to GitHub App installation permissions is cleaner.

**Q19: "Why does `gitowl/dashboard.py` swallow every HTTP error except `403`, and what happens if the dashboard goes down during a security incident?"**
- **Strong Answer:** Fail-open for policy fetch and metrics guarantees a dashboard outage never breaks CI/CD PR reviews across customer repos — teams still get reviews using their local `.gitowl.toml` committed in git. Only an explicit `403` (admin intentionally disabled the repo) raises `PolicyDisabled`.

---

## 10. Interview Communication Guide

### 30-Second Pitch
> "GitOwl is an AI-assisted code review engine for GitHub pull requests. It pairs optional Semgrep static analysis with any OpenAI-compatible LLM, applies team-shared policy rules from `.gitowl.toml`, and reconciles the AI's judgment with an independent heuristic risk score. It runs as a CLI/GitHub Action (`pip install gitowl`), a stateless web playground on Vercel, and a Next.js management dashboard backed by PostgreSQL."

### 1-Minute Explanation
> "Code review is a major bottleneck, and pure static analysis produces too much noise while raw LLMs can hallucinate, under-report risk, or break GitHub's API on invalid line numbers. I built GitOwl to solve that across three parts: a core Python engine (`gitowl/`), a public FastAPI + React playground, and a Next.js + Prisma dashboard with a GitHub App webhook. Every diff flows through parsing, compression, optional Semgrep scanning, strict-JSON AI review, policy filtering, cost tracking, and heuristic risk reconciliation — then posts idempotent summary comments, Check Runs, and one-click inline suggestions."

### 3-Minute Detailed Explanation
Cover in order:
1. **Problem** (human PR bottleneck, SAST noise vs. raw LLM unreliability).
2. **Core Pipeline** (`cli.py` -> `reviewer.py`: `diff_utils` -> `semgrep_runner` -> `ai_client` -> `policy` -> `pricing` -> `risk.reconcile`).
3. **Reliability Engineering** (`commentable_lines` preventing 422s, `<!-- gitowl-review -->` idempotency, `eval` harness with greedy matching & CI F1 gate).
4. **Full-Stack Delivery** (stateless Playground via `vercel.json` + `api/review.py`, and Dashboard via Next.js/Prisma/NextAuth/Octokit App).
5. **Known Debt & Next Steps** (unifying webhook & Python engine, fixing metrics payload mismatch, queuing webhooks).

### 5-Minute Technical Deep-Dive Script
Walk through one concrete PR end-to-end:
- Developer pushes code with SQL injection -> `pull_request: synchronize` -> `gitowl review-pr --post --suggest`.
- Explain `config.py` precedence, `diff_utils.parse_stats()` fallback, `compress_diff()` header preservation.
- Explain `prompt.py` strict JSON schema, `_extract_json()` tolerance, `dismissed_rule_ids`.
- Explain why `apply_policy()` runs **before** `heuristic_risk()`.
- Explain `reconcile()` taking `max(ai_risk, heuristic)`.
- Explain `GitHubClient.post_or_update_comment()` idempotency + `suggest.py` RIGHT-side line guard + Check Run badge.
- Close with the `166` passing pytest tests + offline eval harness CI gate (`F1 >= 0.80`).

### Handling Tough Cross-Questioning & Unknowns
- **When you don't know:** *"I haven't benchmarked that specific edge case yet. Based on the current implementation in `X`, here is what would happen, and here is how I would verify and fix it."*
- **When a weakness is exposed:** Acknowledge it directly (e.g., *"Yes, `review-completed/route.ts` is missing auth and has a casing mismatch with `dashboard.py` — that's the top item I'd fix before scaling this to external teams."*). Senior interviewers reward honesty + sharp engineering judgment far more than defensiveness.

---

## 11. Appendix: Complete Source Code Reference

> Generated verbatim from first-party repository files (excluding `node_modules`, `.venv`, `.next`, caches, build outputs, binaries, lockfiles, and `.env` secret files).

#### Included First-Party Files Index (160 files)

| File Path | Lines |
|---|---:|
| `.github/workflows/ci.yml` | 65 |
| `.github/workflows/gitowl-review.yml` | 53 |
| `.github/workflows/publish.yml` | 52 |
| `.pre-commit-config.yaml` | 25 |
| `api/requirements.txt` | 11 |
| `api/review.py` | 91 |
| `dashboard/components.json` | 25 |
| `dashboard/eslint.config.mjs` | 18 |
| `dashboard/next.config.ts` | 7 |
| `dashboard/package.json` | 42 |
| `dashboard/postcss.config.mjs` | 7 |
| `dashboard/prisma/schema.prisma` | 89 |
| `dashboard/src/app/analytics/page.tsx` | 24 |
| `dashboard/src/app/api/auth/[...nextauth]/route.ts` | 6 |
| `dashboard/src/app/api/migrate/route.ts` | 21 |
| `dashboard/src/app/api/policy/route.ts` | 45 |
| `dashboard/src/app/api/repos/[id]/route.ts` | 60 |
| `dashboard/src/app/api/repos/sync/route.ts` | 61 |
| `dashboard/src/app/api/webhooks/github/route.ts` | 112 |
| `dashboard/src/app/api/webhooks/review-completed/route.ts` | 48 |
| `dashboard/src/app/globals.css` | 66 |
| `dashboard/src/app/layout.tsx` | 35 |
| `dashboard/src/app/page.tsx` | 68 |
| `dashboard/src/app/repositories/[id]/page.tsx` | 25 |
| `dashboard/src/app/repositories/page.tsx` | 95 |
| `dashboard/src/app/settings/page.tsx` | 24 |
| `dashboard/src/components/HomeClient.tsx` | 148 |
| `dashboard/src/components/PolicyClient.tsx` | 154 |
| `dashboard/src/components/Providers.tsx` | 7 |
| `dashboard/src/components/SyncButton.tsx` | 39 |
| `dashboard/src/components/layout/Sidebar.tsx` | 107 |
| `dashboard/src/components/ui/button.tsx` | 58 |
| `dashboard/src/lib/ai.ts` | 109 |
| `dashboard/src/lib/auth.ts` | 33 |
| `dashboard/src/lib/github.ts` | 25 |
| `dashboard/src/lib/prisma.ts` | 11 |
| `dashboard/src/lib/utils.ts` | 6 |
| `dashboard/tsconfig.json` | 34 |
| `dashboard/vercel.json` | 5 |
| `demo/insecure.py` | 10 |
| `demo/insecure_example.py` | 15 |
| `examples/gitowl-review.yml` | 53 |
| `gitowl/__init__.py` | 3 |
| `gitowl/__main__.py` | 6 |
| `gitowl/ai_client/__init__.py` | 15 |
| `gitowl/ai_client/base.py` | 44 |
| `gitowl/ai_client/ollama.py` | 24 |
| `gitowl/ai_client/openai_compatible.py` | 160 |
| `gitowl/ai_client/prompt.py` | 187 |
| `gitowl/ai_client/registry.py` | 45 |
| `gitowl/cli.py` | 340 |
| `gitowl/comment.py` | 136 |
| `gitowl/config.py` | 174 |
| `gitowl/dashboard.py` | 100 |
| `gitowl/describe.py` | 60 |
| `gitowl/diff_utils.py` | 129 |
| `gitowl/eval/__init__.py` | 80 |
| `gitowl/eval/__main__.py` | 158 |
| `gitowl/eval/cases/benign_rename.diff` | 11 |
| `gitowl/eval/cases/benign_rename.expected.json` | 4 |
| `gitowl/eval/cases/clean.diff` | 10 |
| `gitowl/eval/cases/clean.expected.json` | 4 |
| `gitowl/eval/cases/command_injection.diff` | 10 |
| `gitowl/eval/cases/command_injection.expected.json` | 6 |
| `gitowl/eval/cases/eval_input.diff` | 9 |
| `gitowl/eval/cases/eval_input.expected.json` | 6 |
| `gitowl/eval/cases/hardcoded_secret.diff` | 8 |
| `gitowl/eval/cases/hardcoded_secret.expected.json` | 6 |
| `gitowl/eval/cases/multi_bug.diff` | 17 |
| `gitowl/eval/cases/multi_bug.expected.json` | 7 |
| `gitowl/eval/cases/shell_injection.diff` | 8 |
| `gitowl/eval/cases/shell_injection.expected.json` | 6 |
| `gitowl/eval/cases/sql_fstring.diff` | 9 |
| `gitowl/eval/cases/sql_fstring.expected.json` | 6 |
| `gitowl/eval/cases/sql_injection.diff` | 8 |
| `gitowl/eval/cases/sql_injection.expected.json` | 6 |
| `gitowl/eval/cases/unsafe_deserialization.diff` | 10 |
| `gitowl/eval/cases/unsafe_deserialization.expected.json` | 6 |
| `gitowl/eval/cases/weak_hash.diff` | 10 |
| `gitowl/eval/cases/weak_hash.expected.json` | 6 |
| `gitowl/eval/cases/yaml_load.diff` | 11 |
| `gitowl/eval/cases/yaml_load.expected.json` | 6 |
| `gitowl/eval/mock_provider.py` | 118 |
| `gitowl/eval/scoring.py` | 133 |
| `gitowl/github_client.py` | 173 |
| `gitowl/logging_config.py` | 29 |
| `gitowl/models.py` | 100 |
| `gitowl/policy.py` | 69 |
| `gitowl/pricing.py` | 70 |
| `gitowl/reviewer.py` | 117 |
| `gitowl/risk.py` | 68 |
| `gitowl/semgrep_runner.py` | 138 |
| `gitowl/suggest.py` | 60 |
| `playground/web/.oxlintrc.json` | 8 |
| `playground/web/index.html` | 16 |
| `playground/web/package.json` | 30 |
| `playground/web/src/App.tsx` | 299 |
| `playground/web/src/api.ts` | 113 |
| `playground/web/src/components/BlurText.tsx` | 112 |
| `playground/web/src/components/BorderGlow.css` | 118 |
| `playground/web/src/components/BorderGlow.tsx` | 191 |
| `playground/web/src/components/ClickSpark.tsx` | 171 |
| `playground/web/src/components/CustomCursor.tsx` | 90 |
| `playground/web/src/components/DiffInput.tsx` | 103 |
| `playground/web/src/components/Features.tsx` | 84 |
| `playground/web/src/components/FuzzyText.tsx` | 279 |
| `playground/web/src/components/GlitchText.css` | 121 |
| `playground/web/src/components/GlitchText.tsx` | 38 |
| `playground/web/src/components/GooeyNav.css` | 178 |
| `playground/web/src/components/GooeyNav.tsx` | 192 |
| `playground/web/src/components/GradualBlur.css` | 31 |
| `playground/web/src/components/GradualBlur.tsx` | 278 |
| `playground/web/src/components/HowItWorks.tsx` | 154 |
| `playground/web/src/components/LiquidButton.css` | 56 |
| `playground/web/src/components/LiquidButton.tsx` | 45 |
| `playground/web/src/components/Orb.css` | 9 |
| `playground/web/src/components/Orb.tsx` | 316 |
| `playground/web/src/components/ResizableNavbar.css` | 193 |
| `playground/web/src/components/ResizableNavbar.tsx` | 208 |
| `playground/web/src/components/ReviewOutput.tsx` | 84 |
| `playground/web/src/components/Screenshot.tsx` | 23 |
| `playground/web/src/components/ScrollFloat.css` | 15 |
| `playground/web/src/components/ScrollFloat.tsx` | 88 |
| `playground/web/src/components/Setup.tsx` | 96 |
| `playground/web/src/components/ShimmerButton.css` | 102 |
| `playground/web/src/components/ShimmerButton.tsx` | 58 |
| `playground/web/src/components/Shuffle.css` | 18 |
| `playground/web/src/components/Shuffle.tsx` | 308 |
| `playground/web/src/components/SpotlightCard.css` | 65 |
| `playground/web/src/components/SpotlightCard.tsx` | 29 |
| `playground/web/src/components/TextType.css` | 15 |
| `playground/web/src/components/TextType.tsx` | 135 |
| `playground/web/src/floatingCursor.ts` | 120 |
| `playground/web/src/index.css` | 1373 |
| `playground/web/src/main.tsx` | 10 |
| `playground/web/tsconfig.app.json` | 26 |
| `playground/web/tsconfig.json` | 7 |
| `playground/web/tsconfig.node.json` | 23 |
| `playground/web/vite.config.ts` | 13 |
| `pyproject.toml` | 80 |
| `requirements-dev.txt` | 20 |
| `requirements.txt` | 14 |
| `tests/conftest.py` | 33 |
| `tests/fixtures/sample.diff` | 12 |
| `tests/test_cli.py` | 319 |
| `tests/test_comment.py` | 142 |
| `tests/test_config.py` | 127 |
| `tests/test_describe.py` | 130 |
| `tests/test_diff_utils.py` | 33 |
| `tests/test_eval.py` | 187 |
| `tests/test_github_client.py` | 194 |
| `tests/test_policy.py` | 96 |
| `tests/test_pricing.py` | 48 |
| `tests/test_prompt_parsing.py` | 167 |
| `tests/test_providers.py` | 120 |
| `tests/test_reviewer.py` | 161 |
| `tests/test_risk.py` | 51 |
| `tests/test_semgrep_runner.py` | 43 |
| `tests/test_suggest.py` | 92 |
| `vercel.json` | 8 |

### `.github/workflows/ci.yml`

```yaml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  quality:
    name: Lint · Type · Test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: pip

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements-dev.txt

      - name: Lint (ruff)
        run: ruff check gitowl tests

      - name: Format check (black + isort)
        run: |
          black --check gitowl tests
          isort --check-only gitowl tests

      - name: Type check (mypy)
        run: mypy gitowl

      - name: Tests (pytest + coverage)
        run: pytest --cov=gitowl --cov-report=term-missing

      - name: Eval gate (precision/recall F1 ≥ 0.80)
        run: python -m gitowl.eval --fail-under 0.80

  security:
    name: Security scan
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: pip

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements-dev.txt

      - name: Dependency audit (pip-audit)
        run: pip-audit -r requirements.txt || true  # report, don't block MVP

      - name: Static analysis (semgrep)
        run: semgrep --config auto --error --quiet gitowl || true
```


### `.github/workflows/gitowl-review.yml`

```yaml
# Copy this file into your repo at .github/workflows/gitowl-review.yml.
#
# Setup:
#   1. Add a repo secret AI_API_KEY (Settings -> Secrets and variables -> Actions)
#      with your OpenRouter (or OpenAI) key.
#   2. (Optional) Set repo variables AI_PROVIDER / AI_MODEL / AI_BASE_URL to
#      override the defaults below.
#   3. Open a pull request -- GitOwl posts a review comment automatically.
#
# See https://github.com/MarutiDubey/GitOwl for details.

name: GitOwl Review

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write
  checks: write

jobs:
  review:
    name: AI review
    runs-on: ubuntu-latest
    steps:
      - name: Checkout PR head
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install GitOwl
        run: pip install gitowl
        # Add semgrep static analysis too: pip install "gitowl[semgrep]"

      - name: Run GitOwl review
        env:
          AI_PROVIDER: ${{ vars.AI_PROVIDER || 'openrouter' }}
          AI_BASE_URL: ${{ vars.AI_BASE_URL || 'https://openrouter.ai/api/v1' }}
          AI_MODEL: ${{ vars.AI_MODEL || 'openai/gpt-4o-mini' }}
          AI_API_KEY: ${{ secrets.AI_API_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          gitowl review-pr \
            "${{ github.repository }}" \
            "${{ github.event.pull_request.number }}" \
            --post
```


### `.github/workflows/publish.yml`

```yaml
name: Publish to PyPI

# Builds and publishes the gitowl package whenever a GitHub Release is
# published. Uses PyPI Trusted Publishing (OIDC) -- no API token stored as a
# repo secret. One-time setup: add this repo/workflow as a trusted publisher
# on the PyPI project page (pypi.org -> gitowl -> Publishing).
on:
  release:
    types: [published]

permissions:
  contents: read

jobs:
  build:
    name: Build distribution
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Build sdist and wheel
        run: |
          python -m pip install --upgrade pip build
          python -m build

      - name: Upload build artifacts
        uses: actions/upload-artifact@v4
        with:
          name: dist
          path: dist/

  publish:
    name: Publish to PyPI
    needs: build
    runs-on: ubuntu-latest
    environment: pypi
    permissions:
      id-token: write # required for OIDC trusted publishing
    steps:
      - name: Download build artifacts
        uses: actions/download-artifact@v4
        with:
          name: dist
          path: dist/

      - name: Publish to PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
```


### `.pre-commit-config.yaml`

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: detect-private-key

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.9.2
    hooks:
      - id: ruff
        args: [--fix]

  - repo: https://github.com/psf/black
    rev: 24.10.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
```


### `api/requirements.txt`

```text
# Playground API dependencies (Vercel Python function).
# Mirrors the root requirements.txt minus semgrep (not used in the playground
# path -- pasted diffs aren't a checked-out repo, and the function host is
# too constrained for Semgrep's install size). Kept in sync with ../../requirements.txt.

fastapi==0.115.6
pydantic==2.10.4

httpx==0.28.1
python-dotenv==1.0.1
unidiff==0.7.5
```


### `api/review.py`

```python
"""Playground API: review a pasted diff with GitOwl's AI-only review path.

A Vercel Python serverless function — this module's ``app`` is the entry
point Vercel maps to ``/api/review``. Deliberately thin: it reuses
``gitowl.reviewer.review_diff`` directly (no reimplementation of review
logic) with Semgrep skipped, since pasted snippets aren't a checked-out repo
and Semgrep isn't installed on the function host.
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import os
import sys

# Allow Vercel to find the gitowl package in the root directory
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from gitowl.ai_client.base import AIProviderError
from gitowl.config import ConfigError, load_config
from gitowl.reviewer import review_diff

app = FastAPI()

# Public, unauthenticated endpoint with no owner approving each request (unlike
# a real PR review) -- bound AI cost from abuse before review_diff's own
# max_diff_lines compression even runs.
MAX_LINES = 500


class ReviewRequest(BaseModel):
    diff: str


class FindingOut(BaseModel):
    severity: str
    title: str
    message: str
    file: str | None
    line: int | None
    suggestion: str | None


class ReviewResponse(BaseModel):
    risk: str
    summary: str
    findings: list[FindingOut]
    files_changed: int
    added_lines: int
    removed_lines: int


@app.post("/api/review", response_model=ReviewResponse)
def review(req: ReviewRequest) -> ReviewResponse:
    diff = req.diff.strip()
    if not diff:
        raise HTTPException(400, "diff is empty")
    if diff.count("\n") > MAX_LINES:
        raise HTTPException(413, f"diff too large (max {MAX_LINES} lines)")

    try:
        config = load_config()
    except ConfigError as exc:
        raise HTTPException(500, str(exc)) from exc

    try:
        result = review_diff(diff, config, semgrep_findings=[])
    except AIProviderError as e:
        raise HTTPException(502, f"review failed upstream: {str(e)}") from None

    findings = [
        FindingOut(
            severity=f.severity.value,
            title=f.title,
            message=f.message,
            file=f.file,
            line=f.line,
            suggestion=f.suggestion,
        )
        for f in result.result.findings
    ]
    return ReviewResponse(
        risk=result.result.risk.value,
        summary=result.result.summary,
        findings=findings,
        files_changed=result.stats.files_changed,
        added_lines=result.stats.added_lines,
        removed_lines=result.stats.removed_lines,
    )
```


### `dashboard/components.json`

```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "base-nova",
  "rsc": true,
  "tsx": true,
  "tailwind": {
    "config": "",
    "css": "src/app/globals.css",
    "baseColor": "neutral",
    "cssVariables": true,
    "prefix": ""
  },
  "iconLibrary": "lucide",
  "rtl": false,
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils",
    "ui": "@/components/ui",
    "lib": "@/lib",
    "hooks": "@/hooks"
  },
  "menuColor": "default",
  "menuAccent": "subtle",
  "registries": {}
}
```


### `dashboard/eslint.config.mjs`

```javascript
import { defineConfig, globalIgnores } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import nextTs from "eslint-config-next/typescript";

const eslintConfig = defineConfig([
  ...nextVitals,
  ...nextTs,
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    ".next/**",
    "out/**",
    "build/**",
    "next-env.d.ts",
  ]),
]);

export default eslintConfig;
```


### `dashboard/next.config.ts`

```ts
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
};

export default nextConfig;
```


### `dashboard/package.json`

```json
{
  "name": "dashboard",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "npx prisma generate && npx prisma db push && next build",
    "start": "next start",
    "lint": "eslint"
  },
  "dependencies": {
    "@base-ui/react": "^1.6.0",
    "@google/genai": "^2.10.0",
    "@next-auth/prisma-adapter": "^1.0.7",
    "@octokit/auth-app": "^8.2.0",
    "@prisma/client": "^6.19.3",
    "class-variance-authority": "^0.7.1",
    "clsx": "^2.1.1",
    "framer-motion": "^12.42.2",
    "lucide-react": "^1.23.0",
    "next": "16.2.10",
    "next-auth": "^4.24.14",
    "octokit": "^5.0.5",
    "openai": "^6.45.0",
    "react": "19.2.4",
    "react-dom": "19.2.4",
    "shadcn": "^4.13.0",
    "tailwind-merge": "^3.6.0",
    "tw-animate-css": "^1.4.0"
  },
  "devDependencies": {
    "@tailwindcss/postcss": "^4",
    "@types/node": "^20",
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "eslint": "^9",
    "eslint-config-next": "16.2.10",
    "prisma": "^6.19.3",
    "tailwindcss": "^4",
    "typescript": "^5"
  }
}
```


### `dashboard/postcss.config.mjs`

```javascript
const config = {
  plugins: {
    "@tailwindcss/postcss": {},
  },
};

export default config;
```


### `dashboard/prisma/schema.prisma`

```prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider  = "postgresql"
  url       = env("DATABASE_URL")
  directUrl = env("DATABASE_URL_UNPOOLED")
}

// NextAuth Schemas
model Account {
  id                 String  @id @default(cuid())
  userId             String
  type               String
  provider           String
  providerAccountId  String
  refresh_token      String?
  access_token       String?
  expires_at         Int?
  token_type         String?
  scope              String?
  id_token           String?
  session_state      String?

  user User @relation(fields: [userId], references: [id], onDelete: Cascade)

  @@unique([provider, providerAccountId])
}

model Session {
  id           String   @id @default(cuid())
  sessionToken String   @unique
  userId       String
  expires      DateTime
  user         User     @relation(fields: [userId], references: [id], onDelete: Cascade)
}

model User {
  id            String       @id @default(cuid())
  name          String?
  email         String?      @unique
  emailVerified DateTime?
  image         String?
  accounts      Account[]
  sessions      Session[]
  repositories  Repository[]
}

model VerificationToken {
  identifier String
  token      String   @unique
  expires    DateTime

  @@unique([identifier, token])
}

// GitOwl Schemas
model Repository {
  id          String   @id @default(cuid())
  userId      String
  repoId      Int      // GitHub Repo ID
  name        String
  fullName    String
  isEnabled   Boolean  @default(false)
  minSeverity String   @default("warning")
  aiModel     String   @default("openrouter/auto")
  ignorePaths String?
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  user        User        @relation(fields: [userId], references: [id], onDelete: Cascade)
  reviewLogs  ReviewLog[]

  @@unique([userId, repoId])
}

model ReviewLog {
  id           String   @id @default(cuid())
  repositoryId String
  prNumber     Int
  riskScore    String
  tokensUsed   Int
  cost         Float?
  latency      Float?
  createdAt    DateTime @default(now())

  repository   Repository @relation(fields: [repositoryId], references: [id], onDelete: Cascade)
}
```


### `dashboard/src/app/analytics/page.tsx`

```tsx
import { BarChart3 } from "lucide-react";

export default function AnalyticsPage() {
  return (
    <div className="space-y-10">
      <div>
        <h1 className="text-4xl font-bold tracking-tight text-white font-heading">Analytics</h1>
        <p className="text-slate-400 mt-2 text-sm max-w-2xl">
          Deep-dive metrics across all your repositories — token spend, risk distribution, and review velocity over time.
        </p>
      </div>

      <div className="rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md p-6 relative overflow-hidden group">
        <div className="absolute top-0 right-0 w-64 h-64 bg-blue-500/5 rounded-full blur-[80px] group-hover:bg-blue-500/10 transition-colors duration-700" />
        <div className="h-[360px] flex flex-col items-center justify-center gap-4 border border-dashed border-white/10 rounded-xl bg-white/[0.02]">
          <div className="w-16 h-16 rounded-full bg-white/5 border border-white/10 flex items-center justify-center">
            <BarChart3 className="w-8 h-8 text-slate-600" />
          </div>
          <span className="text-slate-500 text-sm tracking-widest uppercase font-medium">Analytics Engine Coming Soon</span>
        </div>
      </div>
    </div>
  );
}
```


### `dashboard/src/app/api/auth/[...nextauth]/route.ts`

```ts
import NextAuth from "next-auth";
import { authOptions } from "@/lib/auth";

const handler = NextAuth(authOptions);

export { handler as GET, handler as POST };
```


### `dashboard/src/app/api/migrate/route.ts`

```ts
import { NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";

export async function GET() {
  try {
    // This is a temporary hack to add the column since Prisma db push is blocked locally
    // and Vercel's Query UI is read-only.
    await prisma.$executeRawUnsafe(`ALTER TABLE "Repository" ADD COLUMN IF NOT EXISTS "ignorePaths" TEXT;`);
    
    return NextResponse.json({ 
      success: true, 
      message: "Database schema successfully updated with ignorePaths column!" 
    });
  } catch (error: any) {
    console.error("Migration failed:", error);
    return NextResponse.json({ 
      success: false, 
      error: error.message || "Failed to update database schema." 
    }, { status: 500 });
  }
}
```


### `dashboard/src/app/api/policy/route.ts`

```ts
import { NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";

export async function GET(req: Request) {
  try {
    const { searchParams } = new URL(req.url);
    const repoFullName = searchParams.get("repo");

    if (!repoFullName) {
      return NextResponse.json({ error: "Missing repo parameter" }, { status: 400 });
    }

    // Find the repository in our database
    const repository = await prisma.repository.findFirst({
      where: { fullName: repoFullName },
    });

    if (!repository) {
      // If not found or not registered, return 404 so Python falls back to local config
      return NextResponse.json({ error: "Repository not found" }, { status: 404 });
    }

    if (!repository.isEnabled) {
      return NextResponse.json({ error: "Repository GitOwl engine is disabled via Dashboard" }, { status: 403 });
    }

    // Return the policy configuration (snake_case keys match gitowl/dashboard.py's contract)
    const ignorePaths = repository.ignorePaths
      ? repository.ignorePaths.split("\n").map((p) => p.trim()).filter(Boolean)
      : [];

    return NextResponse.json({
      min_severity: repository.minSeverity,
      ai_model: repository.aiModel,
      ignore_paths: ignorePaths,
    }, { status: 200 });

  } catch (error: any) {
    console.error("Policy fetch error:", error);
    return NextResponse.json(
      { error: "Internal server error processing policy fetch." },
      { status: 500 }
    );
  }
}
```


### `dashboard/src/app/api/repos/[id]/route.ts`

```ts
import { NextResponse } from "next/server";
import { getServerSession } from "next-auth/next";
import { authOptions } from "@/lib/auth";
import { prisma } from "@/lib/prisma";

export async function PATCH(
  request: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  try {
    const { id } = await params;
    const session = await getServerSession(authOptions);
    const userId = session?.user ? (session.user as any).id : undefined;

    if (!userId) {
      return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
    }

    // Verify ownership
    const repo = await prisma.repository.findUnique({
      where: { id }
    });

    if (!repo) {
      return NextResponse.json({ error: "Repository not found" }, { status: 404 });
    }

    if (repo.userId !== userId) {
      return NextResponse.json({ error: "Forbidden" }, { status: 403 });
    }

    // Parse the body
    const body = await request.json();
    const { minSeverity, aiModel, ignorePaths, isEnabled } = body;

    // ignorePaths arrives as a newline-separated string from the textarea
    const normalizedIgnorePaths =
      typeof ignorePaths === "string"
        ? ignorePaths
        : Array.isArray(ignorePaths)
          ? ignorePaths.join("\n")
          : undefined;

    // Update the repository
    const updatedRepo = await prisma.repository.update({
      where: { id },
      data: {
        minSeverity,
        aiModel,
        ignorePaths: normalizedIgnorePaths,
        ...(typeof isEnabled === "boolean" && { isEnabled })
      }
    });

    return NextResponse.json(updatedRepo);
  } catch (error) {
    console.error("Failed to update repository policy:", error);
    return NextResponse.json({ error: "Internal Server Error" }, { status: 500 });
  }
}
```


### `dashboard/src/app/api/repos/sync/route.ts`

```ts
import { NextResponse } from "next/server";
import { getServerSession } from "next-auth/next";
import { authOptions } from "@/lib/auth";
import { prisma } from "@/lib/prisma";

export async function POST() {
  try {
    const session = await getServerSession(authOptions);

    if (!session || !(session as any).accessToken) {
      return NextResponse.json({ error: "Unauthorized or missing GitHub token" }, { status: 401 });
    }

    const userId = (session.user as any).id;
    const accessToken = (session as any).accessToken;

    // Fetch user's repositories from GitHub
    const githubRes = await fetch("https://api.github.com/user/repos?per_page=100&sort=updated", {
      headers: {
        Authorization: `Bearer ${accessToken}`,
        Accept: "application/vnd.github.v3+json",
      },
    });

    if (!githubRes.ok) {
      throw new Error(`GitHub API error: ${githubRes.statusText}`);
    }

    const repos = await githubRes.json();

    // Prepare data for Prisma
    const upsertPromises = repos.map((repo: any) => {
      return prisma.repository.upsert({
        where: {
          userId_repoId: {
            userId: userId,
            repoId: repo.id,
          },
        },
        update: {
          name: repo.name,
          fullName: repo.full_name,
        },
        create: {
          userId: userId,
          repoId: repo.id,
          name: repo.name,
          fullName: repo.full_name,
          // Defaults for isEnabled, minSeverity, aiModel are set in Prisma schema
        },
      });
    });

    await Promise.all(upsertPromises);

    return NextResponse.json({ success: true, count: repos.length }, { status: 200 });
  } catch (error: any) {
    console.error("Sync error:", error);
    return NextResponse.json({ error: "Internal server error" }, { status: 500 });
  }
}
```


### `dashboard/src/app/api/webhooks/github/route.ts`

```ts
import { NextResponse } from "next/server";
import crypto from "crypto";
import { prisma } from "@/lib/prisma";
import { getInstallationOctokit } from "@/lib/github";
import { analyzeDiffAndPostReview } from "@/lib/ai";

export const maxDuration = 60; // Allow up to 60 seconds for OpenRouter response

export async function POST(request: Request) {
  const payload = await request.text();
  const signature = request.headers.get("x-hub-signature-256");
  const event = request.headers.get("x-github-event");
  
  console.log("🟢 [WEBHOOK RECEIVED] Event:", event);
  console.log("🟢 [WEBHOOK SIGNATURE]", signature ? "Present" : "Missing");

  if (!signature) {
    console.error("🔴 [WEBHOOK ERROR] No signature found");
    return NextResponse.json({ error: "No signature found" }, { status: 401 });
  }

  const secret = process.env.WEBHOOK_SECRET;
  if (!secret) {
    console.error("🔴 [WEBHOOK ERROR] Webhook secret not configured");
    return NextResponse.json({ error: "Webhook secret not configured" }, { status: 500 });
  }

  // Verify signature securely
  const hmac = crypto.createHmac("sha256", secret);
  const digest = "sha256=" + hmac.update(payload).digest("hex");
  if (crypto.timingSafeEqual(Buffer.from(signature), Buffer.from(digest)) === false) {
    console.error("🔴 [WEBHOOK ERROR] Invalid signature");
    return NextResponse.json({ error: "Invalid signature" }, { status: 401 });
  }

  const data = JSON.parse(payload);
  console.log("🟢 [WEBHOOK PARSED] Action:", data.action, "Repo:", data.repository?.full_name);

  // We only care about PRs that are opened or updated
  if (event === "pull_request" && (data.action === "opened" || data.action === "synchronize")) {
    const repoId = data.repository.id;
    const prNumber = data.pull_request.number;
    const installationId = data.installation?.id;

    if (!installationId) {
      return NextResponse.json({ error: "No installation ID" }, { status: 400 });
    }

    // Check if repo is enabled in our DB
    const repo = await prisma.repository.findFirst({
      where: { repoId: repoId }
    });
    
    console.log("🟢 [WEBHOOK REPO CHECK] Found Repo in DB:", repo ? repo.fullName : "None", "Enabled:", repo?.isEnabled);

    if (!repo || !repo.isEnabled) {
      console.log("🟠 [WEBHOOK SKIPPED] Repository not enabled:", repoId);
      return NextResponse.json({ message: "Repository not enabled for GitOwl" });
    }
    
    console.log("🟢 [WEBHOOK AUTHORIZED] Starting AI review for PR:", prNumber);
    try {
      const octokit = await getInstallationOctokit(installationId);
      
      const owner = data.repository.owner.login;
      const repoName = data.repository.name;
      
      // Fetch the actual diff
      const diffResponse = await octokit.rest.pulls.get({
        owner,
        repo: repoName,
        pull_number: prNumber,
        mediaType: {
          format: "diff"
        }
      });
      
      // Octokit returns the diff string when format is 'diff'
      const diff = diffResponse.data as unknown as string;
      console.log("🟢 [WEBHOOK] Diff fetched successfully, length:", diff.length);
      
      // Analyze with AI and post comment
      console.log("🟢 [WEBHOOK] Triggering AI Analysis...");
      await analyzeDiffAndPostReview(
        diff,
        repo.aiModel,
        repo.minSeverity,
        repo.id,
        prNumber,
        async (commentBody: string) => {
          console.log("🟢 [WEBHOOK] AI Analysis complete, posting comment to GitHub...");
          await octokit.rest.issues.createComment({
            owner,
            repo: repoName,
            issue_number: prNumber,
            body: commentBody
          });
          console.log("🟢 [WEBHOOK] Comment posted successfully!");
        }
      );
      
      console.log("🟢 [WEBHOOK] Review flow fully completed!");
      return NextResponse.json({ success: true, message: "Review completed" });
    } catch (error: any) {
      console.error("Error processing PR:", error);
      return NextResponse.json({ error: "Failed to process review", details: error?.message || String(error) }, { status: 500 });
    }
  }

  // Acknowledge other events without processing
  return NextResponse.json({ message: "Event ignored" });
}
```


### `dashboard/src/app/api/webhooks/review-completed/route.ts`

```ts
import { NextResponse } from "next/server";
import { prisma } from "@/lib/prisma";

export async function POST(req: Request) {
  try {
    const body = await req.json();
    const { repoFullName, prNumber, riskScore, tokensUsed, cost, latency } = body;

    if (!repoFullName || !prNumber || !riskScore) {
      return NextResponse.json(
        { error: "Missing required fields: repoFullName, prNumber, riskScore" },
        { status: 400 }
      );
    }

    // Find the repository in our database
    const repository = await prisma.repository.findFirst({
      where: { fullName: repoFullName },
    });

    if (!repository) {
      return NextResponse.json(
        { error: `Repository ${repoFullName} is not registered in the dashboard.` },
        { status: 404 }
      );
    }

    // Create the review log
    const reviewLog = await prisma.reviewLog.create({
      data: {
        repositoryId: repository.id,
        prNumber: Number(prNumber),
        riskScore: String(riskScore),
        tokensUsed: Number(tokensUsed),
        cost: cost ? Number(cost) : null,
        latency: latency ? Number(latency) : null,
      },
    });

    return NextResponse.json({ success: true, logId: reviewLog.id }, { status: 201 });
  } catch (error: any) {
    console.error("Webhook processing error:", error);
    return NextResponse.json(
      { error: "Internal server error processing webhook." },
      { status: 500 }
    );
  }
}
```


### `dashboard/src/app/globals.css`

```css
@import "tailwindcss";
@import "shadcn/tailwind.css";

@theme inline {
  --color-nocturnal-bg: #0B0E14;
  --color-nocturnal-surface: #131722;
  --color-nocturnal-accent: #F5A623;
  --color-nocturnal-cyan: #00E5FF;
  --color-nocturnal-border: rgba(255, 255, 255, 0.08);
  
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --font-sans: var(--font-sans);
  --color-border: var(--border);
}

:root, .dark {
  --background: #0B0E14;
  --foreground: #F8FAFC;
  --card: #131722;
  --card-foreground: #F8FAFC;
  --primary: #F5A623;
  --primary-foreground: #000000;
  --muted: #1E2333;
  --muted-foreground: #94A3B8;
  --border: rgba(255, 255, 255, 0.08);
  --radius: 0.75rem;
}

@layer base {
  * {
    @apply border-border outline-none;
  }
  body {
    @apply bg-background text-foreground;
  }
}

/* Custom Utilities for Nocturnal Theme */
@layer utilities {
  .glass-panel {
    @apply bg-white/[0.03] backdrop-blur-2xl border border-white/[0.08] shadow-[0_4px_30px_rgba(0,0,0,0.1)];
  }
  
  .glow-accent {
    box-shadow: 0 0 20px rgba(245, 166, 35, 0.2);
  }

  .glow-cyan {
    box-shadow: 0 0 20px rgba(0, 229, 255, 0.15);
  }

  .text-glow {
    text-shadow: 0 0 15px rgba(255,255,255,0.3);
  }
}

/* Breathing animation for the top ambient light */
@keyframes breathe {
  0%, 100% { opacity: 0.4; transform: scale(1); }
  50% { opacity: 0.6; transform: scale(1.05); }
}

.animate-breathe {
  animation: breathe 8s ease-in-out infinite;
}
```


### `dashboard/src/app/layout.tsx`

```tsx
import "./globals.css";
import { Outfit, Inter } from "next/font/google";
import Sidebar from "@/components/layout/Sidebar";
import Providers from "@/components/Providers";

const outfit = Outfit({ subsets: ["latin"], variable: "--font-heading" });
const inter = Inter({ subsets: ["latin"], variable: "--font-sans" });

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={`dark ${outfit.variable} ${inter.variable}`}>
      <body className="antialiased bg-[#0B0E14] text-slate-50 flex h-screen overflow-hidden selection:bg-[#F5A623] selection:text-black">
        {/* Ambient Top Glow */}
        <div className="absolute top-[-30%] left-[20%] right-[20%] h-[60%] rounded-[100%] bg-blue-600/10 blur-[150px] pointer-events-none animate-breathe" />
        <div className="absolute top-[-20%] left-[40%] right-[40%] h-[40%] rounded-[100%] bg-[#F5A623]/5 blur-[120px] pointer-events-none animate-breathe" style={{ animationDelay: '2s' }} />

        {/* Main Application Shell with Floating Sidebar */}
        <div className="flex w-full h-full p-4 gap-6 z-10 relative">
          <Providers>
            <Sidebar />
            <main className="flex-1 overflow-y-auto glass-panel rounded-2xl relative shadow-2xl">
              <div className="p-10">
                {children}
              </div>
            </main>
          </Providers>
        </div>
      </body>
    </html>
  );
}
```


### `dashboard/src/app/page.tsx`

```tsx
import { getServerSession } from "next-auth/next";
import { authOptions } from "@/lib/auth";
import { prisma } from "@/lib/prisma";
import HomeClient from "@/components/HomeClient";

export default async function Home() {
  const session = await getServerSession(authOptions);
  const userId = session?.user ? (session.user as any).id : undefined;

  if (!userId) {
    return <HomeClient stats={{ totalReviews: 0, tokensUsedFormatted: "0", costFormatted: "$0.00", highRiskPRs: 0, bugsCaught: 0 }} recentInterventions={[]} isAuthenticated={false} />;
  }

  // Fetch repositories owned by the user
  const userRepos = await prisma.repository.findMany({
    where: { userId },
    select: { id: true, name: true }
  });

  const repoIds = userRepos.map(r => r.id);

  if (repoIds.length === 0) {
    return <HomeClient stats={{ totalReviews: 0, tokensUsedFormatted: "0", costFormatted: "$0.00", highRiskPRs: 0, bugsCaught: 0 }} recentInterventions={[]} isAuthenticated={true} />;
  }

  // Fetch ReviewLogs for these repositories
  const reviewLogs = await prisma.reviewLog.findMany({
    where: { repositoryId: { in: repoIds } },
    orderBy: { createdAt: 'desc' },
    include: { repository: true }
  });

  const totalReviews = reviewLogs.length;
  const tokensUsed = reviewLogs.reduce((acc, log) => acc + log.tokensUsed, 0);
  const cost = reviewLogs.reduce((acc, log) => acc + (log.cost || 0), 0);
  
  // Assuming riskScore is stored as "Low", "Medium", "High" based on Python CLI
  const highRiskPRs = reviewLogs.filter(log => log.riskScore?.toLowerCase() === 'high').length;
  const bugsCaught = reviewLogs.filter(log => log.riskScore?.toLowerCase() !== 'low').length; // Estimate

  const tokensUsedFormatted = tokensUsed > 1000000 
    ? (tokensUsed / 1000000).toFixed(1) + "M" 
    : tokensUsed > 1000 ? (tokensUsed / 1000).toFixed(1) + "K" : tokensUsed.toString();

  const costFormatted = "$" + cost.toFixed(2);

  const recentInterventions = reviewLogs.slice(0, 5).map(log => ({
    id: log.id,
    repo: log.repository.name,
    pr: `#${log.prNumber}`,
    severity: (log.riskScore?.toLowerCase() || "low") as "low"|"medium"|"high",
    message: `Review completed. Score: ${log.riskScore}. Tokens: ${log.tokensUsed}.`
  }));

  return (
    <HomeClient 
      isAuthenticated={true}
      stats={{
        totalReviews,
        tokensUsedFormatted,
        costFormatted,
        highRiskPRs,
        bugsCaught
      }}
      recentInterventions={recentInterventions}
    />
  );
}
```


### `dashboard/src/app/repositories/[id]/page.tsx`

```tsx
import { getServerSession } from "next-auth/next";
import { authOptions } from "@/lib/auth";
import { prisma } from "@/lib/prisma";
import PolicyClient from "@/components/PolicyClient";
import { redirect } from "next/navigation";

export default async function PolicyEditorPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const session = await getServerSession(authOptions);
  const userId = session?.user ? (session.user as any).id : undefined;

  if (!userId) {
    redirect("/");
  }

  const repo = await prisma.repository.findUnique({
    where: { id }
  });

  if (!repo || repo.userId !== userId) {
    return <div className="p-10 text-white">Repository not found or access denied.</div>;
  }

  return <PolicyClient repo={repo} />;
}
```


### `dashboard/src/app/repositories/page.tsx`

```tsx
import Link from "next/link";
import { GitBranch, Settings2, CheckCircle2, XCircle } from "lucide-react";
import { getServerSession } from "next-auth/next";
import { authOptions } from "@/lib/auth";
import { prisma } from "@/lib/prisma";
import SyncButton from "@/components/SyncButton";

export default async function RepositoriesPage() {
  const session = await getServerSession(authOptions);
  
  if (!session || !session.user) {
    return (
      <div className="flex flex-col items-center justify-center h-full space-y-4">
        <h2 className="text-xl text-white font-heading">Not Authenticated</h2>
        <p className="text-slate-400">Please sign in via GitHub to view your repositories.</p>
      </div>
    );
  }

  const userId = (session.user as any).id;
  const repos = await prisma.repository.findMany({
    where: { userId },
    orderBy: { updatedAt: 'desc' }
  });

  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-white font-heading">Repositories</h1>
          <p className="text-slate-400 mt-2 text-sm">Manage GitOwl engine integration for your GitHub repositories.</p>
        </div>
        <SyncButton />
      </div>

      <div className="rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md overflow-hidden shadow-2xl relative">
        <div className="absolute top-0 left-0 w-full h-px bg-gradient-to-r from-transparent via-[#00E5FF]/30 to-transparent" />
        <table className="w-full text-sm text-left">
          <thead className="bg-white/[0.02] text-slate-400 border-b border-white/[0.05]">
            <tr>
              <th className="px-6 py-5 font-medium tracking-wide">Repository</th>
              <th className="px-6 py-5 font-medium tracking-wide">Status</th>
              <th className="px-6 py-5 font-medium text-right tracking-wide">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/[0.03]">
            {repos.length === 0 ? (
              <tr>
                <td colSpan={3} className="px-6 py-12 text-center text-slate-500">
                  No repositories found. Click "Sync GitHub" to pull your repos.
                </td>
              </tr>
            ) : repos.map((repo) => (
              <tr key={repo.id} className="hover:bg-white/[0.02] transition-colors group">
                <td className="px-6 py-5">
                  <div className="flex items-center gap-4">
                    <div className="p-2.5 rounded-lg bg-black/50 border border-white/[0.05] group-hover:border-white/[0.1] transition-colors">
                      <GitBranch className="w-4 h-4 text-slate-300" />
                    </div>
                    <div>
                      <div className="font-semibold text-white tracking-wide">{repo.name}</div>
                      <div className="text-xs text-slate-500 font-mono mt-0.5">{repo.fullName}</div>
                    </div>
                  </div>
                </td>
                <td className="px-6 py-5">
                  {repo.isEnabled ? (
                    <div className="flex items-center gap-2 text-[#00E5FF]">
                      <CheckCircle2 className="w-4 h-4" />
                      <span className="font-medium text-xs tracking-widest uppercase">Active</span>
                    </div>
                  ) : (
                    <div className="flex items-center gap-2 text-slate-500">
                      <XCircle className="w-4 h-4" />
                      <span className="font-medium text-xs tracking-widest uppercase">Offline</span>
                    </div>
                  )}
                </td>
                <td className="px-6 py-5 text-right">
                  <Link 
                    href={`/repositories/${repo.id}`}
                    className="inline-flex items-center gap-2 px-4 py-2 text-xs font-bold uppercase tracking-wider bg-white/[0.05] hover:bg-white/[0.1] border border-white/[0.05] text-white rounded-lg transition-all hover:scale-105"
                  >
                    <Settings2 className="w-3.5 h-3.5 text-slate-400" />
                    Configure
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
```


### `dashboard/src/app/settings/page.tsx`

```tsx
import { SlidersHorizontal } from "lucide-react";

export default function SettingsPage() {
  return (
    <div className="space-y-10">
      <div>
        <h1 className="text-4xl font-bold tracking-tight text-white font-heading">Settings</h1>
        <p className="text-slate-400 mt-2 text-sm max-w-2xl">
          Manage your account, default review policies, and workspace preferences.
        </p>
      </div>

      <div className="rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md p-6 relative overflow-hidden group">
        <div className="absolute top-0 right-0 w-64 h-64 bg-[#F5A623]/5 rounded-full blur-[80px] group-hover:bg-[#F5A623]/10 transition-colors duration-700" />
        <div className="h-[360px] flex flex-col items-center justify-center gap-4 border border-dashed border-white/10 rounded-xl bg-white/[0.02]">
          <div className="w-16 h-16 rounded-full bg-white/5 border border-white/10 flex items-center justify-center">
            <SlidersHorizontal className="w-8 h-8 text-slate-600" />
          </div>
          <span className="text-slate-500 text-sm tracking-widest uppercase font-medium">Settings Panel Coming Soon</span>
        </div>
      </div>
    </div>
  );
}
```


### `dashboard/src/components/HomeClient.tsx`

```tsx
"use client";

import { Activity, ShieldCheck, Zap, AlertTriangle } from "lucide-react";
import { motion } from "framer-motion";

type Intervention = {
  id: string;
  repo: string;
  pr: string;
  severity: "low" | "medium" | "high";
  message: string;
};

type HomeClientProps = {
  stats: {
    totalReviews: number;
    tokensUsedFormatted: string;
    costFormatted: string;
    highRiskPRs: number;
    bugsCaught: number; // For demo purposes we can derive this from interventions
  };
  recentInterventions: Intervention[];
  isAuthenticated: boolean;
};

export default function HomeClient({ stats, recentInterventions, isAuthenticated }: HomeClientProps) {
  const containerVariants = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1
      }
    }
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    show: { opacity: 1, y: 0, transition: { type: "spring" as const, stiffness: 300, damping: 24 } }
  };

  if (!isAuthenticated) {
    return (
      <div className="flex flex-col items-center justify-center h-[60vh] text-center space-y-6">
        <div className="w-20 h-20 rounded-full bg-white/5 border border-white/10 flex items-center justify-center mb-4">
          <ShieldCheck className="w-10 h-10 text-slate-600" />
        </div>
        <h2 className="text-3xl font-bold text-white font-heading">Authentication Required</h2>
        <p className="text-slate-400 max-w-md">
          Please sign in with GitHub using the sidebar to view your GitOwl real-time metrics and repository insights.
        </p>
      </div>
    );
  }

  return (
    <motion.div 
      className="space-y-10"
      variants={containerVariants}
      initial="hidden"
      animate="show"
    >
      <motion.div variants={itemVariants}>
        <h1 className="text-4xl font-bold tracking-tight text-white font-heading">Precision Overview</h1>
        <p className="text-slate-400 mt-2 text-sm max-w-2xl">Real-time metrics from your AI code reviews. The engine is constantly analyzing diffs to filter out noise.</p>
      </motion.div>

      <motion.div variants={itemVariants} className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        <MetricCard title="Total Reviews" value={stats.totalReviews.toString()} change="All-time" icon={<Activity className="w-4 h-4 text-[#00E5FF]" />} />
        <MetricCard title="Bugs Caught" value={stats.bugsCaught.toString()} change="From automated analysis" icon={<ShieldCheck className="w-4 h-4 text-emerald-400" />} accent="glow-cyan" />
        <MetricCard title="Tokens Used" value={stats.tokensUsedFormatted} change={`Estimated cost: ${stats.costFormatted}`} icon={<Zap className="w-4 h-4 text-[#F5A623]" />} />
        <MetricCard title="High Risk PRs" value={stats.highRiskPRs.toString()} change="Requires human review" icon={<AlertTriangle className="w-4 h-4 text-red-400" />} accent="glow-accent" />
      </motion.div>

      <motion.div variants={itemVariants} className="grid gap-6 md:grid-cols-2 lg:grid-cols-7">
        <div className="col-span-4 rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md p-6 relative overflow-hidden group">
          <div className="absolute top-0 right-0 w-64 h-64 bg-blue-500/5 rounded-full blur-[80px] group-hover:bg-blue-500/10 transition-colors duration-700" />
          <h2 className="text-lg font-semibold text-white mb-6 font-heading flex items-center gap-2">
            <span className="w-1.5 h-1.5 rounded-full bg-[#00E5FF] animate-pulse" />
            Review Activity
          </h2>
          <div className="h-[280px] flex items-center justify-center border border-dashed border-white/10 rounded-xl bg-white/[0.02]">
            <span className="text-slate-500 text-sm tracking-widest uppercase font-medium">Chart Engine Coming Soon...</span>
          </div>
        </div>
        
        <div className="col-span-3 rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md p-6">
          <h2 className="text-lg font-semibold text-white mb-6 font-heading flex items-center gap-2">
            <span className="w-1.5 h-1.5 rounded-full bg-[#F5A623] animate-pulse" />
            Recent Interventions
          </h2>
          <div className="space-y-4">
            {recentInterventions.length > 0 ? (
              recentInterventions.map(item => (
                <FindingItem key={item.id} repo={item.repo} pr={item.pr} severity={item.severity} message={item.message} />
              ))
            ) : (
              <div className="text-center py-10 border border-white/5 rounded-xl">
                <p className="text-slate-500 text-sm">No recent findings yet.</p>
              </div>
            )}
          </div>
        </div>
      </motion.div>
    </motion.div>
  );
}

function MetricCard({ title, value, change, icon, accent }: { title: string, value: string, change: string, icon: React.ReactNode, accent?: string }) {
  return (
    <div className={`rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md p-6 flex flex-col hover:bg-white/[0.04] transition-all duration-300 relative overflow-hidden group hover:-translate-y-1 ${accent ? 'hover:' + accent : ''}`}>
      <div className="absolute top-0 right-0 p-6 opacity-20 group-hover:opacity-100 transition-opacity duration-500 scale-150 transform translate-x-4 -translate-y-4">
        {icon}
      </div>
      <div className="flex items-center justify-between relative z-10">
        <span className="text-xs font-medium text-slate-400 uppercase tracking-wider">{title}</span>
        <div className="p-2 rounded-lg bg-white/[0.05] border border-white/[0.05] shadow-inner">
          {icon}
        </div>
      </div>
      <div className="mt-6 relative z-10">
        <span className="text-4xl font-bold text-white font-heading tracking-tight">{value}</span>
      </div>
      <p className="text-xs text-slate-500 mt-2 relative z-10 font-medium">{change}</p>
    </div>
  );
}

function FindingItem({ repo, pr, severity, message }: { repo: string, pr: string, severity: "low"|"medium"|"high", message: string }) {
  const colors = {
    low: "text-slate-300 bg-slate-400/10 border-slate-400/20",
    medium: "text-[#F5A623] bg-[#F5A623]/10 border-[#F5A623]/20 shadow-[0_0_10px_rgba(245,166,35,0.1)]",
    high: "text-red-400 bg-red-400/10 border-red-400/20 shadow-[0_0_10px_rgba(248,113,113,0.1)]",
  };

  return (
    <div className="group flex flex-col gap-2.5 p-4 rounded-xl border border-white/[0.03] bg-white/[0.01] hover:bg-white/[0.03] transition-colors cursor-default">
      <div className="flex justify-between items-center">
        <div className="flex items-center gap-2">
          <span className="text-xs font-mono text-slate-400 bg-black/50 px-2 py-1 rounded-md border border-white/[0.05]">{repo}</span>
          <span className="text-xs font-mono text-slate-500">{pr}</span>
        </div>
        <span className={`text-[10px] uppercase tracking-widest font-bold px-2.5 py-1 rounded-md border ${colors[severity]}`}>{severity}</span>
      </div>
      <p className="text-sm text-slate-200 leading-relaxed font-medium group-hover:text-white transition-colors">{message}</p>
    </div>
  );
}
```


### `dashboard/src/components/PolicyClient.tsx`

```tsx
"use client";

import Link from "next/link";
import { ArrowLeft, Save, TerminalSquare } from "lucide-react";
import { motion } from "framer-motion";
import { useState } from "react";

type Repository = {
  id: string;
  name: string;
  minSeverity: string;
  aiModel: string;
  ignorePaths: string | null;
  isEnabled: boolean;
};

export default function PolicyClient({ repo }: { repo: Repository }) {
  const [minSeverity, setMinSeverity] = useState(repo.minSeverity);
  const [aiModel, setAiModel] = useState(repo.aiModel);
  const [ignorePaths, setIgnorePaths] = useState(repo.ignorePaths || "");
  const [isEnabled, setIsEnabled] = useState(repo.isEnabled);
  const [isSaving, setIsSaving] = useState(false);

  const handleSave = async () => {
    setIsSaving(true);
    try {
      const res = await fetch(`/api/repos/${repo.id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ minSeverity, aiModel, ignorePaths, isEnabled }),
      });
      if (!res.ok) throw new Error("Failed to save");
      alert("Policy saved successfully!");
    } catch (error) {
      console.error(error);
      alert("Failed to save policy.");
    } finally {
      setIsSaving(false);
    }
  };

  return (
    <motion.div 
      className="space-y-8 max-w-3xl"
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      transition={{ duration: 0.5 }}
    >
      <div className="flex items-center gap-5">
        <Link href="/repositories" className="p-2.5 rounded-xl bg-black/40 border border-white/[0.05] hover:bg-white/[0.05] text-slate-400 hover:text-white transition-all shadow-lg hover:shadow-xl hover:-translate-x-1">
          <ArrowLeft className="w-5 h-5" />
        </Link>
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-white font-heading">Review Policy Engine</h1>
          <p className="text-slate-400 mt-1.5 text-sm">Fine-tune the GitOwl AI analysis rules for <span className="text-white font-bold">{repo.name}</span>.</p>
        </div>
      </div>

      <div className="space-y-6">
        <div className="rounded-2xl border border-white/[0.05] bg-black/40 backdrop-blur-md p-8 space-y-8 relative overflow-hidden shadow-2xl">
          <div className="absolute top-0 right-0 w-32 h-32 bg-[#F5A623]/5 rounded-full blur-[60px]" />
          
          <div className="flex items-center justify-between">
            <div>
              <h3 className="text-lg font-semibold text-white mb-1 font-heading flex items-center gap-2">
                GitOwl Engine
              </h3>
              <p className="text-sm text-slate-400">Enable or disable automated PR reviews for this repository.</p>
            </div>
            <button
              onClick={() => setIsEnabled(!isEnabled)}
              className={`relative inline-flex h-7 w-14 items-center rounded-full transition-colors focus:outline-none focus:ring-2 focus:ring-[#00E5FF]/50 focus:ring-offset-2 focus:ring-offset-black ${isEnabled ? 'bg-[#00E5FF]' : 'bg-white/10'}`}
            >
              <span className={`inline-block h-5 w-5 transform rounded-full bg-white transition-transform ${isEnabled ? 'translate-x-8' : 'translate-x-1'}`} />
            </button>
          </div>

          <div className="border-t border-white/[0.05] pt-8">
            <h3 className="text-lg font-semibold text-white mb-2 font-heading flex items-center gap-2">
              <TerminalSquare className="w-4 h-4 text-[#F5A623]" />
              Minimum Severity Threshold
            </h3>
            <p className="text-sm text-slate-400 mb-4">The engine will drop any findings below this severity level.</p>
            <div className="relative">
              <select 
                value={minSeverity}
                onChange={(e) => setMinSeverity(e.target.value)}
                className="w-full appearance-none bg-black/60 border border-white/[0.1] rounded-xl p-3.5 text-sm text-white font-medium focus:outline-none focus:border-[#F5A623]/50 focus:ring-1 focus:ring-[#F5A623]/50 transition-all"
              >
                <option value="info">Info (All observations)</option>
                <option value="warning">Warning (Standard PRs)</option>
                <option value="error">Error (Only critical bugs)</option>
              </select>
              <div className="absolute inset-y-0 right-0 flex items-center px-4 pointer-events-none text-slate-400">
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 9l-7 7-7-7"></path></svg>
              </div>
            </div>
          </div>

          <div className="border-t border-white/[0.05] pt-8">
            <h3 className="text-lg font-semibold text-white mb-2 font-heading flex items-center gap-2">
              <TerminalSquare className="w-4 h-4 text-[#00E5FF]" />
              Ignore Paths
            </h3>
            <p className="text-sm text-slate-400 mb-4">Glob patterns for files the engine should never analyze.</p>
            <textarea 
              value={ignorePaths}
              onChange={(e) => setIgnorePaths(e.target.value)}
              className="w-full bg-black/60 border border-white/[0.1] rounded-xl p-4 text-sm text-[#00E5FF] font-mono focus:outline-none focus:border-[#00E5FF]/50 focus:ring-1 focus:ring-[#00E5FF]/50 transition-all min-h-[120px] placeholder:text-slate-600"
              placeholder="e.g., tests/**&#10;**/*.md"
            />
          </div>

          <div className="border-t border-white/[0.05] pt-8">
            <h3 className="text-lg font-semibold text-white mb-2 font-heading flex items-center gap-2">
              <TerminalSquare className="w-4 h-4 text-slate-400" />
              AI Model Override
            </h3>
            <p className="text-sm text-slate-400 mb-4">Force a specific LLM to run the analysis for this repository.</p>
            <div className="relative">
              <select 
                value={aiModel}
                onChange={(e) => setAiModel(e.target.value)}
                className="w-full appearance-none bg-black/60 border border-white/[0.1] rounded-xl p-3.5 text-sm text-white font-medium focus:outline-none focus:border-slate-400/50 focus:ring-1 focus:ring-slate-400/50 transition-all"
              >
                <option value="openrouter/auto">Auto (Managed by GitOwl - Recommended)</option>
                <option value="gpt-4o">GPT-4o (Maximum precision, highest cost)</option>
                <option value="gpt-4o-mini">GPT-4o-mini (Fastest, low cost)</option>
                <option value="claude-3.5-sonnet">Claude 3.5 Sonnet (Best complex logic reasoning)</option>
              </select>
              <div className="absolute inset-y-0 right-0 flex items-center px-4 pointer-events-none text-slate-400">
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 9l-7 7-7-7"></path></svg>
              </div>
            </div>
          </div>
        </div>

        <div className="flex justify-end gap-4">
          <Link href="/repositories" className="px-5 py-2.5 text-sm font-bold uppercase tracking-wider text-slate-400 hover:text-white transition-colors">
            Cancel
          </Link>
          <button 
            onClick={handleSave}
            disabled={isSaving}
            className={`bg-[#F5A623] hover:bg-[#F5A623]/90 text-black px-6 py-2.5 rounded-xl text-sm font-bold uppercase tracking-wider transition-all flex items-center gap-2 shadow-[0_0_15px_rgba(245,166,35,0.3)] hover:shadow-[0_0_25px_rgba(245,166,35,0.5)] ${isSaving ? "opacity-50 cursor-not-allowed" : ""}`}
          >
            <Save className="w-4 h-4" />
            {isSaving ? "Saving..." : "Save Policy"}
          </button>
        </div>
      </div>
    </motion.div>
  );
}
```


### `dashboard/src/components/Providers.tsx`

```tsx
"use client";

import { SessionProvider } from "next-auth/react";

export default function Providers({ children }: { children: React.ReactNode }) {
  return <SessionProvider>{children}</SessionProvider>;
}
```


### `dashboard/src/components/SyncButton.tsx`

```tsx
"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { RefreshCw } from "lucide-react";

export default function SyncButton() {
  const [isSyncing, setIsSyncing] = useState(false);
  const router = useRouter();

  const handleSync = async () => {
    try {
      setIsSyncing(true);
      const res = await fetch("/api/repos/sync", { method: "POST" });
      
      if (!res.ok) {
        throw new Error("Failed to sync");
      }
      
      router.refresh();
    } catch (error) {
      console.error(error);
      alert("Failed to sync repositories. Please ensure you are logged in via GitHub.");
    } finally {
      setIsSyncing(false);
    }
  };

  return (
    <button 
      onClick={handleSync}
      disabled={isSyncing}
      className="bg-[#F5A623] hover:bg-[#F5A623]/90 disabled:opacity-50 text-black px-5 py-2.5 rounded-xl text-sm font-bold transition-all shadow-[0_0_15px_rgba(245,166,35,0.3)] hover:shadow-[0_0_25px_rgba(245,166,35,0.5)] flex items-center gap-2"
    >
      <RefreshCw className={`w-4 h-4 ${isSyncing ? "animate-spin" : ""}`} />
      {isSyncing ? "Syncing..." : "Sync GitHub"}
    </button>
  );
}
```


### `dashboard/src/components/layout/Sidebar.tsx`

```tsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { LayoutDashboard, Settings, GitBranch, ShieldAlert, LogIn, LogOut } from "lucide-react";
import { motion } from "framer-motion";
import { useSession, signIn, signOut } from "next-auth/react";

export default function Sidebar() {
  const pathname = usePathname();
  const { data: session, status } = useSession();

  const links = [
    { href: "/", label: "Overview", icon: LayoutDashboard },
    { href: "/repositories", label: "Repositories", icon: GitBranch },
    { href: "/analytics", label: "Analytics", icon: ShieldAlert },
    { href: "/settings", label: "Settings", icon: Settings },
  ];

  return (
    <aside className="w-64 flex-shrink-0 glass-panel rounded-2xl flex flex-col relative overflow-hidden shadow-2xl border-white/[0.05]">
      {/* Subtle top-left glare */}
      <div className="absolute top-0 left-0 w-full h-32 bg-gradient-to-br from-white/[0.05] to-transparent pointer-events-none" />

      <div className="p-8 pb-4 relative z-10">
        <div className="flex items-center gap-3 mb-1">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src="/gitowl-logo.svg" alt="GitOwl Logo" className="w-10 h-10 drop-shadow-[0_0_8px_rgba(245,166,35,0.5)]" />
          <div>
            <h1 className="text-2xl font-bold tracking-tighter text-white font-heading flex items-center gap-2">
              <span className="bg-clip-text text-transparent bg-gradient-to-r from-white to-slate-400">GitOwl</span>
              <span className="w-2 h-2 rounded-full bg-[#F5A623] glow-accent animate-pulse" />
            </h1>
            <p className="text-[11px] uppercase tracking-widest text-slate-500 font-medium">Precision Engine</p>
          </div>
        </div>
      </div>

      <nav className="flex-1 px-4 space-y-2 mt-6 relative z-10">
        {links.map((link) => {
          const isActive = pathname === link.href || (pathname.startsWith(link.href) && link.href !== "/");
          return (
            <Link 
              key={link.href}
              href={link.href} 
              className={`relative flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-300 group overflow-hidden ${
                isActive ? "text-white" : "text-slate-400 hover:text-white"
              }`}
            >
              {isActive && (
                <motion.div 
                  layoutId="active-nav-bg"
                  className="absolute inset-0 bg-white/[0.06] border border-white/[0.1] rounded-xl"
                  initial={false}
                  transition={{ type: "spring", stiffness: 300, damping: 30 }}
                />
              )}
              
              <link.icon className={`w-4 h-4 relative z-10 transition-colors ${isActive ? "text-[#00E5FF]" : "group-hover:text-slate-300"}`} />
              <span className="text-sm font-medium relative z-10">{link.label}</span>
              
              {/* Subtle hover glow */}
              {!isActive && (
                <div className="absolute inset-0 opacity-0 group-hover:opacity-100 bg-gradient-to-r from-white/[0.03] to-transparent transition-opacity duration-300" />
              )}
            </Link>
          );
        })}
      </nav>

      <div className="p-4 relative z-10">
        {status === "loading" ? (
          <div className="flex items-center justify-center p-3 h-[62px] rounded-xl bg-black/20 border border-white/[0.05]">
            <div className="w-5 h-5 border-2 border-[#00E5FF] border-t-transparent rounded-full animate-spin"></div>
          </div>
        ) : session ? (
          <button 
            onClick={() => signOut()}
            className="w-full flex items-center gap-3 p-3 rounded-xl bg-black/40 border border-white/[0.05] hover:border-white/[0.1] transition-colors group text-left"
          >
            <div className="w-9 h-9 rounded-full bg-gradient-to-br from-[#1E2333] to-[#0B0E14] border border-white/[0.1] flex items-center justify-center text-[#F5A623] text-xs font-bold shadow-inner overflow-hidden">
              {session.user?.image ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={session.user.image} alt="Avatar" className="w-full h-full object-cover" />
              ) : (
                session.user?.name?.substring(0, 2).toUpperCase() || "U"
              )}
            </div>
            <div className="flex flex-col flex-1 overflow-hidden">
              <span className="text-sm font-medium text-white truncate">{session.user?.name || "User"}</span>
              <span className="text-xs text-slate-500 truncate">{session.user?.email}</span>
            </div>
            <LogOut className="w-4 h-4 text-slate-500 group-hover:text-red-400 transition-colors" />
          </button>
        ) : (
          <button 
            onClick={() => signIn("github")}
            className="w-full flex items-center justify-center gap-2 p-3 rounded-xl bg-white/5 border border-white/10 hover:bg-white/10 hover:border-white/20 transition-all text-white font-medium text-sm"
          >
            <LogIn className="w-4 h-4" />
            Sign in with GitHub
          </button>
        )}
      </div>
    </aside>
  );
}
```


### `dashboard/src/components/ui/button.tsx`

```tsx
import { Button as ButtonPrimitive } from "@base-ui/react/button"
import { cva, type VariantProps } from "class-variance-authority"

import { cn } from "@/lib/utils"

const buttonVariants = cva(
  "group/button inline-flex shrink-0 items-center justify-center rounded-lg border border-transparent bg-clip-padding text-sm font-medium whitespace-nowrap transition-all outline-none select-none focus-visible:border-ring focus-visible:ring-3 focus-visible:ring-ring/50 active:not-aria-[haspopup]:translate-y-px disabled:pointer-events-none disabled:opacity-50 aria-invalid:border-destructive aria-invalid:ring-3 aria-invalid:ring-destructive/20 dark:aria-invalid:border-destructive/50 dark:aria-invalid:ring-destructive/40 [&_svg]:pointer-events-none [&_svg]:shrink-0 [&_svg:not([class*='size-'])]:size-4",
  {
    variants: {
      variant: {
        default: "bg-primary text-primary-foreground hover:bg-primary/80",
        outline:
          "border-border bg-background hover:bg-muted hover:text-foreground aria-expanded:bg-muted aria-expanded:text-foreground dark:border-input dark:bg-input/30 dark:hover:bg-input/50",
        secondary:
          "bg-secondary text-secondary-foreground hover:bg-[color-mix(in_oklch,var(--secondary),var(--foreground)_5%)] aria-expanded:bg-secondary aria-expanded:text-secondary-foreground",
        ghost:
          "hover:bg-muted hover:text-foreground aria-expanded:bg-muted aria-expanded:text-foreground dark:hover:bg-muted/50",
        destructive:
          "bg-destructive/10 text-destructive hover:bg-destructive/20 focus-visible:border-destructive/40 focus-visible:ring-destructive/20 dark:bg-destructive/20 dark:hover:bg-destructive/30 dark:focus-visible:ring-destructive/40",
        link: "text-primary underline-offset-4 hover:underline",
      },
      size: {
        default:
          "h-8 gap-1.5 px-2.5 has-data-[icon=inline-end]:pr-2 has-data-[icon=inline-start]:pl-2",
        xs: "h-6 gap-1 rounded-[min(var(--radius-md),10px)] px-2 text-xs in-data-[slot=button-group]:rounded-lg has-data-[icon=inline-end]:pr-1.5 has-data-[icon=inline-start]:pl-1.5 [&_svg:not([class*='size-'])]:size-3",
        sm: "h-7 gap-1 rounded-[min(var(--radius-md),12px)] px-2.5 text-[0.8rem] in-data-[slot=button-group]:rounded-lg has-data-[icon=inline-end]:pr-1.5 has-data-[icon=inline-start]:pl-1.5 [&_svg:not([class*='size-'])]:size-3.5",
        lg: "h-9 gap-1.5 px-2.5 has-data-[icon=inline-end]:pr-2 has-data-[icon=inline-start]:pl-2",
        icon: "size-8",
        "icon-xs":
          "size-6 rounded-[min(var(--radius-md),10px)] in-data-[slot=button-group]:rounded-lg [&_svg:not([class*='size-'])]:size-3",
        "icon-sm":
          "size-7 rounded-[min(var(--radius-md),12px)] in-data-[slot=button-group]:rounded-lg",
        "icon-lg": "size-9",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "default",
    },
  }
)

function Button({
  className,
  variant = "default",
  size = "default",
  ...props
}: ButtonPrimitive.Props & VariantProps<typeof buttonVariants>) {
  return (
    <ButtonPrimitive
      data-slot="button"
      className={cn(buttonVariants({ variant, size, className }))}
      {...props}
    />
  )
}

export { Button, buttonVariants }
```


### `dashboard/src/lib/ai.ts`

```ts
import { GoogleGenAI } from "@google/genai";
import { prisma } from "./prisma";

// Initialise Gemini client with GEMINI_API_KEY
// We use a dummy key if undefined to prevent crashing on import, will throw during actual call if missing.
const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY || "missing" });

export async function analyzeDiffAndPostReview(
  diff: string,
  model: string,
  minSeverity: string,
  repositoryId: string,
  prNumber: number,
  postCommentCallback: (body: string) => Promise<void>
) {
  if (!process.env.GEMINI_API_KEY || process.env.GEMINI_API_KEY === "missing") {
    throw new Error("GEMINI_API_KEY is not set. Please add it to your Vercel Environment Variables.");
  }

  const prompt = `You are GitOwl, an elite, enterprise-grade AI code reviewer and security auditor.
Review the following pull request diff.

Severity Threshold: ${minSeverity.toUpperCase()}
- If ERROR: ONLY report critical bugs, security vulnerabilities, and severe performance issues.
- If WARNING: Report bugs, security flaws, and significant anti-patterns.
- If INFO: Report all of the above, plus stylistic improvements.

CRITICAL INSTRUCTION: Your output must look incredibly professional, premium, and visually structured. Use advanced GitHub Markdown features.
Follow this EXACT format structure:

# 🦉 GitOwl Code Review

**Summary:** [Write a 2-3 sentence punchy summary of the PR]

### 📊 Risk Assessment
> **[HIGH / MEDIUM / LOW]** - [1 sentence explanation of why this risk score was given]

---

### 🚨 Issues Found
[If no issues, state: "✅ **All Clear!** No issues found exceeding the ${minSeverity.toUpperCase()} threshold."]

[If issues are found, format EACH issue exactly like this:]

#### 🔴 [Issue Title] (Severity: Critical/High/Medium/Low)
**File:** \`[filename]\`

[1-2 sentences explaining the issue and why it is dangerous or bad practice.]

**Recommendation:**
[What the developer should do to fix it]

<details>
<summary><b>🛠️ Suggested Code Fix</b></summary>

\`\`\`[language]
// Your suggested replacement code here
\`\`\`
</details>

---
*Review generated automatically by GitOwl AI.*

Diff:
\`\`\`diff
${diff}
\`\`\``;

  const startTime = Date.now();
  
  console.log("🟢 [GEMINI] Sending request to Gemini 2.5 Flash...");
  const completion = await ai.models.generateContent({
    model: 'gemini-2.5-flash',
    contents: prompt,
    config: {
      systemInstruction: 'You are GitOwl, an expert, precise, and ruthless software engineering reviewer.',
    },
  });
  console.log("🟢 [GEMINI] Received response from Gemini");

  const latency = (Date.now() - startTime) / 1000;
  const responseText = completion.text || "No review generated.";
  
  // Extract risk score from response if possible, otherwise default to Medium
  const upperText = responseText.toUpperCase();
  let riskScore = "Medium";
  if (upperText.includes("[HIGH]")) riskScore = "High";
  else if (upperText.includes("[LOW]")) riskScore = "Low";

  // Actually post the comment to GitHub
  await postCommentCallback(responseText);

  // Get token usage if available
  const tokensUsed = completion.usageMetadata?.totalTokenCount || 0;

  // Log it to the database
  await prisma.reviewLog.create({
    data: {
      repositoryId,
      prNumber,
      riskScore,
      tokensUsed,
      cost: 0, // Free tier
      latency,
    }
  });

  return { responseText, tokensUsed, riskScore };
}
```


### `dashboard/src/lib/auth.ts`

```ts
import { PrismaAdapter } from "@next-auth/prisma-adapter";
import { NextAuthOptions } from "next-auth";
import GithubProvider from "next-auth/providers/github";
import { prisma } from "@/lib/prisma";

export const authOptions: NextAuthOptions = {
  adapter: PrismaAdapter(prisma),
  providers: [
    GithubProvider({
      clientId: process.env.GITHUB_ID as string,
      clientSecret: process.env.GITHUB_SECRET as string,
      authorization: { params: { scope: "read:user user:email repo" } },
    }),
  ],
  session: {
    strategy: "jwt",
  },
  callbacks: {
    async jwt({ token, account }) {
      if (account) {
        token.accessToken = account.access_token;
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user) {
        (session.user as any).id = token.sub as string;
        (session as any).accessToken = token.accessToken;
      }
      return session;
    },
  },
};
```


### `dashboard/src/lib/github.ts`

```ts
import { Octokit } from "octokit";
import { createAppAuth } from "@octokit/auth-app";

export async function getInstallationOctokit(installationId: number) {
  const appId = process.env.GITHUB_APP_ID;
  const privateKey = process.env.GITHUB_PRIVATE_KEY;

  if (!appId || !privateKey) {
    throw new Error("Missing GITHUB_APP_ID or GITHUB_PRIVATE_KEY environment variables.");
  }

  // Handle potentially escaped newlines in environment variables
  const formattedPrivateKey = privateKey.replace(/\\n/g, "\n");

  const octokit = new Octokit({
    authStrategy: createAppAuth,
    auth: {
      appId: appId,
      privateKey: formattedPrivateKey,
      installationId: installationId,
    },
  });

  return octokit;
}
```


### `dashboard/src/lib/prisma.ts`

```ts
import { PrismaClient } from "@prisma/client";

const globalForPrisma = global as unknown as { prisma: PrismaClient };

export const prisma =
  globalForPrisma.prisma ||
  new PrismaClient({
    log: ["query"],
  });

if (process.env.NODE_ENV !== "production") globalForPrisma.prisma = prisma;
```


### `dashboard/src/lib/utils.ts`

```ts
import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}
```


### `dashboard/tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2017",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "react-jsx",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": [
    "next-env.d.ts",
    "**/*.ts",
    "**/*.tsx",
    ".next/types/**/*.ts",
    ".next/dev/types/**/*.ts",
    "**/*.mts"
  ],
  "exclude": ["node_modules"]
}
```


### `dashboard/vercel.json`

```json
{
  "buildCommand": "npm run build",
  "outputDirectory": ".next",
  "framework": "nextjs"
}
```


### `demo/insecure.py`

```python
import subprocess
import hashlib

def run_cmd(user_input):
    # yeha mene command injection use kiya he kyuki shell=True he, security test ke liye
    subprocess.run(user_input, shell=True)

def hash_pass(pwd):
    # weak MD5 hash he isliye gitowl isko pakad lega
    return hashlib.md5(pwd.encode()).hexdigest()
```


### `demo/insecure_example.py`

```python
import hashlib
import subprocess


def hash_password(password):
    # MD5 hash weak hai isliye GitOwl isko flag karega
    return hashlib.md5(password.encode()).hexdigest()


def run_command(user_input):
    # shell=True ki wajah se yaha pe command injection risk hai
    subprocess.run(user_input, shell=True)


API_KEY = "sk-hardcoded-secret-12345"
```


### `examples/gitowl-review.yml`

```yaml
# Copy this file into your repo at .github/workflows/gitowl-review.yml.
#
# Setup:
#   1. Add a repo secret AI_API_KEY (Settings -> Secrets and variables -> Actions)
#      with your OpenRouter (or OpenAI) key.
#   2. (Optional) Set repo variables AI_PROVIDER / AI_MODEL / AI_BASE_URL to
#      override the defaults below.
#   3. Open a pull request -- GitOwl posts a review comment automatically.
#
# See https://github.com/MarutiDubey/GitOwl for details.

name: GitOwl Review

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write
  checks: write

jobs:
  review:
    name: AI review
    runs-on: ubuntu-latest
    steps:
      - name: Checkout PR head
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install GitOwl
        run: pip install gitowl
        # Add semgrep static analysis too: pip install "gitowl[semgrep]"

      - name: Run GitOwl review
        env:
          AI_PROVIDER: ${{ vars.AI_PROVIDER || 'openrouter' }}
          AI_BASE_URL: ${{ vars.AI_BASE_URL || 'https://openrouter.ai/api/v1' }}
          AI_MODEL: ${{ vars.AI_MODEL || 'openai/gpt-4o-mini' }}
          AI_API_KEY: ${{ secrets.AI_API_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          gitowl review-pr \
            "${{ github.repository }}" \
            "${{ github.event.pull_request.number }}" \
            --post
```


### `gitowl/__init__.py`

```python
﻿"""GitOwl — AI-assisted code review tool for GitHub pull requests."""

__version__ = "0.1.0"
```


### `gitowl/__main__.py`

```python
﻿"""Enable `python -m gitowl` as an alias for the CLI."""

from gitowl.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
```


### `gitowl/ai_client/__init__.py`

```python
﻿"""Provider-agnostic AI layer.

Every provider implements `AIProvider.review(diff, findings) -> ReviewResult`.
Use `get_provider(config)` (from `registry`) to obtain a configured instance.
"""

from gitowl.ai_client.base import AIProvider, AIProviderError
from gitowl.ai_client.registry import get_provider, register_provider

__all__ = [
    "AIProvider",
    "AIProviderError",
    "get_provider",
    "register_provider",
]
```


### `gitowl/ai_client/base.py`

```python
﻿"""Base interface every AI provider must implement."""

from __future__ import annotations

import abc

from gitowl.config import AIConfig
from gitowl.models import Finding, PrDescription, ReviewResult


class AIProviderError(RuntimeError):
    """Raised when an AI provider fails to produce a usable review."""


class AIProvider(abc.ABC):
    """Contract for the review-reasoning layer.

    Implementations translate a diff + static-analysis findings into a
    structured :class:`~gitowl.models.ReviewResult`.
    """

    #: Registry key, e.g. "openrouter". Set on each subclass.
    name: str = ""

    def __init__(self, config: AIConfig) -> None:
        self.config = config

    @abc.abstractmethod
    def review(self, diff: str, findings: list[Finding]) -> ReviewResult:
        """Analyse ``diff`` (optionally aided by Semgrep ``findings``).

        Returns a structured review. Should raise :class:`AIProviderError`
        on unrecoverable failures (network, auth, malformed model output).
        """
        raise NotImplementedError

    def describe(self, diff: str) -> PrDescription:
        """Generate a PR description for ``diff``.

        Optional capability: providers that talk to a real chat API implement
        this. Others (e.g. the offline eval mock) inherit this default, which
        signals the feature is unsupported.
        """
        raise AIProviderError(f"Provider '{self.name}' does not support describe.")
```


### `gitowl/ai_client/ollama.py`

```python
﻿"""Ollama provider — local, free, OpenAI-compatible chat endpoint.

Ollama exposes an OpenAI-compatible API at ``/v1``, so it reuses the shared
base and simply requires no API key.
"""

from __future__ import annotations

from gitowl.ai_client.openai_compatible import OpenAICompatibleProvider


class OllamaProvider(OpenAICompatibleProvider):
    """Talk to a local Ollama server (default provider for zero-cost dev)."""

    name = "ollama"
    default_base_url = "http://localhost:11434/v1"
    requires_api_key = False

    def _base_url(self) -> str:
        # Allow AI_BASE_URL=http://localhost:11434 (without /v1) and normalise.
        base = (self.config.base_url or self.default_base_url).rstrip("/")
        if not base.endswith("/v1"):
            base = f"{base}/v1"
        return base
```


### `gitowl/ai_client/openai_compatible.py`

```python
﻿"""Provider for any OpenAI-compatible chat-completions API.

OpenRouter and OpenAI both speak this protocol, so they share this base and
differ only in default base URL and required headers.
"""

from __future__ import annotations

import time

import httpx

from gitowl.ai_client.base import AIProvider, AIProviderError
from gitowl.ai_client.prompt import (
    DESCRIBE_SYSTEM_PROMPT,
    SYSTEM_PROMPT,
    build_describe_prompt,
    build_user_prompt,
    parse_describe_response,
    parse_review_response,
)
from gitowl.logging_config import get_logger
from gitowl.models import Finding, PrDescription, ReviewResult, UsageStats

logger = get_logger(__name__)

_REQUEST_TIMEOUT_SECONDS = 120.0


class OpenAICompatibleProvider(AIProvider):
    """Base class talking the ``/chat/completions`` protocol."""

    #: Default API base URL when none is configured.
    default_base_url: str = "https://api.openai.com/v1"
    #: Whether a valid API key is required (Ollama, e.g., does not need one).
    requires_api_key: bool = True

    def _base_url(self) -> str:
        return (self.config.base_url or self.default_base_url).rstrip("/")

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.config.api_key:
            headers["Authorization"] = f"Bearer {self.config.api_key}"
        return headers

    def _require_key(self) -> None:
        if self.requires_api_key and not self.config.api_key:
            raise AIProviderError(
                f"Provider '{self.name}' requires an API key. Set AI_API_KEY in .env."
            )

    def _post_chat(self, system_prompt: str, user_prompt: str) -> tuple[str, dict, int]:
        """POST a chat-completion and return ``(content, body, latency_ms)``.

        Shared by :meth:`review` and :meth:`describe`; raises
        :class:`AIProviderError` on transport, auth, or response-shape errors.
        """
        self._require_key()
        payload = {
            "model": self.config.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.1,
        }
        url = f"{self._base_url()}/chat/completions"
        start = time.perf_counter()
        try:
            response = httpx.post(
                url,
                headers=self._headers(),
                json=payload,
                timeout=_REQUEST_TIMEOUT_SECONDS,
            )
            response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise AIProviderError(
                f"{self.name} API returned {exc.response.status_code}: "
                f"{exc.response.text[:300]}"
            ) from exc
        except httpx.HTTPError as exc:
            raise AIProviderError(f"{self.name} request failed: {exc}") from exc
        latency_ms = int((time.perf_counter() - start) * 1000)

        try:
            body = response.json()
            content = body["choices"][0]["message"]["content"]
        except (KeyError, IndexError, ValueError) as exc:
            raise AIProviderError(f"{self.name} returned an unexpected response shape") from exc
        return content, body, latency_ms

    def review(self, diff: str, findings: list[Finding]) -> ReviewResult:
        logger.info("Requesting review from %s model=%s", self.name, self.config.model)
        content, body, latency_ms = self._post_chat(
            SYSTEM_PROMPT, build_user_prompt(diff, findings)
        )

        try:
            result = parse_review_response(content, findings)
        except (ValueError, KeyError) as exc:
            raise AIProviderError(f"Could not parse {self.name} review JSON: {exc}") from exc

        # Cost is left None here; the reviewer applies the pricing table (which
        # knows the repo's [pricing] overrides) once it has the token counts.
        result.usage = self._usage_from(body.get("usage"), latency_ms)
        return result

    def describe(self, diff: str) -> PrDescription:
        logger.info("Requesting description from %s model=%s", self.name, self.config.model)
        content, _body, _latency_ms = self._post_chat(
            DESCRIBE_SYSTEM_PROMPT, build_describe_prompt(diff)
        )
        try:
            return parse_describe_response(content)
        except (ValueError, KeyError) as exc:
            raise AIProviderError(f"Could not parse {self.name} describe JSON: {exc}") from exc

    def _usage_from(self, usage: object, latency_ms: int) -> UsageStats:
        """Build a :class:`UsageStats` from the API's ``usage`` block (if present)."""
        raw = usage if isinstance(usage, dict) else {}

        def _as_int(key: str) -> int:
            value = raw.get(key)
            return value if isinstance(value, int) and not isinstance(value, bool) else 0

        prompt_tokens = _as_int("prompt_tokens")
        completion_tokens = _as_int("completion_tokens")
        total_tokens = _as_int("total_tokens") or (prompt_tokens + completion_tokens)
        return UsageStats(
            model=self.config.model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            latency_ms=latency_ms,
        )


class OpenRouterProvider(OpenAICompatibleProvider):
    """OpenRouter — a single key fronting many models."""

    name = "openrouter"
    default_base_url = "https://openrouter.ai/api/v1"
    requires_api_key = True

    def _headers(self) -> dict[str, str]:
        headers = super()._headers()
        # Optional attribution headers recommended by OpenRouter.
        headers["HTTP-Referer"] = "https://github.com/MarutiDubey/GitOwl"
        headers["X-Title"] = "GitOwl"
        return headers


class OpenAIProvider(OpenAICompatibleProvider):
    """OpenAI's hosted API."""

    name = "openai"
    default_base_url = "https://api.openai.com/v1"
    requires_api_key = True
```


### `gitowl/ai_client/prompt.py`

````python
"""Prompt construction and response parsing shared by AI providers.

The model is asked to return strict JSON so we can parse it deterministically.
"""

from __future__ import annotations

import json

from gitowl.models import Finding, FindingSource, PrDescription, ReviewResult, RiskLevel, Severity

SYSTEM_PROMPT = (
    "You are GitOwl, an expert code reviewer. You are given a unified diff "
    "from a GitHub pull request (wrapped in <diff> tags) and, optionally, findings from the Semgrep "
    "static analyser. Your job:\n"
    "  1. Filter out Semgrep findings that are false positives given the diff context.\n"
    "  2. Add your own reasoning-based observations (bugs, security issues, "
    "risky changes) that a static analyser would miss. If the finding is a security "
    "vulnerability, explicitly cite the relevant OWASP Top 10 category in the message.\n"
    "  3. Assign an overall risk score: Low, Medium, or High.\n\n"
    "Respond with STRICT JSON only — no markdown, no prose outside the JSON. "
    "Use exactly this schema:\n"
    "{\n"
    '  "summary": "<2-4 sentence overview of the change and its risk>",\n'
    '  "risk": "Low|Medium|High",\n'
    '  "findings": [\n'
    '    {"severity": "info|warning|error", "title": "<short>", '
    '"message": "<explanation + suggested fix>", "file": "<path or null>", '
    '"line": <int or null>, '
    '"suggestion": "<replacement code for that line, or null>"}\n'
    "  ],\n"
    '  "dismissed_rule_ids": ["<semgrep rule_id you judged a false positive>"]\n'
    "}\n\n"
    "For 'suggestion': provide the corrected code ONLY when you are confident of "
    "a concrete, drop-in replacement for the flagged line(s) — just the code, no "
    "fences or prose. Use null when a fix is unclear or spans many lines."
)


def build_user_prompt(diff: str, findings: list[Finding]) -> str:
    """Assemble the user message containing the diff and Semgrep findings."""
    parts = ["## Unified diff\n", "<diff>", diff.strip(), "</diff>", ""]
    if findings:
        parts.append("## Semgrep findings (verify these; some may be false positives)")
        for f in findings:
            rule = f.rule_id or "unknown-rule"
            parts.append(f"- [{rule}] {f.location()} — {f.severity.value}: {f.message}")
    else:
        parts.append("## Semgrep findings\n(none)")
    parts.append("\nReturn the JSON review now.")
    return "\n".join(parts)


def _extract_json(content: str) -> dict:
    """Pull a JSON object out of a model response, tolerating fences/prose.

    We locate the outermost ``{ ... }`` span, which naturally skips any leading
    ```json fence label and any prose the model wrapped around the object.
    """
    start = content.find("{")
    end = content.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise ValueError("no JSON object found in model response")
    return json.loads(content[start : end + 1])


def _coerce_risk(value: object) -> RiskLevel:
    text = str(value).strip().capitalize()
    try:
        return RiskLevel(text)
    except ValueError:
        return RiskLevel.MEDIUM


def _coerce_severity(value: object) -> Severity:
    text = str(value).strip().lower()
    try:
        return Severity(text)
    except ValueError:
        return Severity.WARNING


def _clean_suggestion(value: object) -> str | None:
    """Normalise a raw ``suggestion`` value into replacement code, or None.

    The schema asks for bare code, but models sometimes wrap it in ``` fences
    anyway — strip those so the comment renderer can build its own suggestion
    block. Empty / null / non-string values become None.
    """
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text or text.lower() in ("null", "none"):
        return None
    if text.startswith("```"):
        lines = text.splitlines()
        # Drop the opening fence (possibly ```lang) and a trailing fence.
        lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text or None


def parse_review_response(content: str, semgrep_findings: list[Finding]) -> ReviewResult:
    """Parse the model's JSON response into a :class:`ReviewResult`.

    Semgrep findings whose ``rule_id`` appears in ``dismissed_rule_ids`` are
    moved to ``dismissed`` rather than reported.
    """
    data = _extract_json(content)

    ai_findings: list[Finding] = []
    for raw in data.get("findings", []) or []:
        if not isinstance(raw, dict):
            continue
        line = raw.get("line")
        ai_findings.append(
            Finding(
                source=FindingSource.AI,
                severity=_coerce_severity(raw.get("severity", "warning")),
                title=str(raw.get("title", "Observation")),
                message=str(raw.get("message", "")),
                file=(str(raw["file"]) if raw.get("file") else None),
                line=(int(line) if isinstance(line, int | str) and str(line).isdigit() else None),
                suggestion=_clean_suggestion(raw.get("suggestion")),
            )
        )

    dismissed_ids = {str(r) for r in (data.get("dismissed_rule_ids") or [])}
    kept: list[Finding] = []
    dismissed: list[Finding] = []
    for f in semgrep_findings:
        (dismissed if f.rule_id in dismissed_ids else kept).append(f)

    return ReviewResult(
        summary=str(data.get("summary", "")).strip() or "No summary provided.",
        risk=_coerce_risk(data.get("risk", "Medium")),
        findings=kept + ai_findings,
        dismissed=dismissed,
    )


DESCRIBE_SYSTEM_PROMPT = (
    "You are GitOwl. You are given a unified diff from a GitHub pull request "
    "(wrapped in <diff> tags). "
    "Write a clear, concise pull-request description a reviewer can read at a "
    "glance. Describe what the change does and why — do NOT review it or flag "
    "issues.\n\n"
    "Respond with STRICT JSON only — no markdown, no prose outside the JSON. "
    "Use exactly this schema:\n"
    "{\n"
    '  "title": "<one-line imperative PR title, <=70 chars>",\n'
    '  "summary": "<2-4 sentence overview of what changed and why>",\n'
    '  "changes": ["<notable change>", "<notable change>"]\n'
    "}\n\n"
    "Keep 'changes' to the handful of things that matter; omit trivia. Base "
    "everything on the diff only — do not invent changes it does not contain."
)


def build_describe_prompt(diff: str) -> str:
    """Assemble the user message asking for a PR description of ``diff``."""
    return "\n".join(
        [
            "## Unified diff\n",
            "<diff>",
            diff.strip(),
            "</diff>",
            "",
            "Return the JSON description now.",
        ]
    )


def parse_describe_response(content: str) -> PrDescription:
    """Parse the model's JSON response into a :class:`PrDescription`."""
    data = _extract_json(content)

    raw_changes = data.get("changes") or []
    changes = [c.strip() for c in raw_changes if isinstance(c, str) and c.strip()]

    return PrDescription(
        title=str(data.get("title", "")).strip() or "Update",
        summary=str(data.get("summary", "")).strip() or "No summary provided.",
        changes=changes,
    )
````


### `gitowl/ai_client/registry.py`

```python
﻿"""Provider registry — maps ``AI_PROVIDER`` values to provider classes.

To add a provider: implement :class:`~gitowl.ai_client.base.AIProvider` and
call :func:`register_provider`, or add it to ``_BUILTIN`` below.
"""

from __future__ import annotations

from gitowl.ai_client.base import AIProvider
from gitowl.ai_client.ollama import OllamaProvider
from gitowl.ai_client.openai_compatible import OpenAIProvider, OpenRouterProvider
from gitowl.config import AIConfig, ConfigError

_REGISTRY: dict[str, type[AIProvider]] = {}


def register_provider(provider_cls: type[AIProvider]) -> type[AIProvider]:
    """Register a provider class under its ``name``. Usable as a decorator."""
    key = provider_cls.name.strip().lower()
    if not key:
        raise ValueError("Provider class must define a non-empty 'name'")
    _REGISTRY[key] = provider_cls
    return provider_cls


# Built-in providers.
for _cls in (OpenRouterProvider, OpenAIProvider, OllamaProvider):
    register_provider(_cls)


def available_providers() -> list[str]:
    """Return the sorted list of registered provider names."""
    return sorted(_REGISTRY)


def get_provider(config: AIConfig) -> AIProvider:
    """Instantiate the provider named by ``config.provider``."""
    key = config.provider.strip().lower()
    provider_cls = _REGISTRY.get(key)
    if provider_cls is None:
        raise ConfigError(
            f"Unknown AI_PROVIDER '{config.provider}'. "
            f"Available: {', '.join(available_providers())}"
        )
    return provider_cls(config)
```


### `gitowl/cli.py`

```python
"""GitOwl command-line interface.

Subcommands:
  review-diff   Review a unified diff from a file or stdin (prints Markdown).
  review-pr     Fetch a GitHub PR diff, review it, and optionally post a comment.
  providers     List available AI providers.

Run `python -m gitowl.cli --help` for details.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from gitowl import __version__
from gitowl.ai_client.base import AIProviderError
from gitowl.ai_client.registry import available_providers
from gitowl.comment import render_comment, render_error_comment
from gitowl.config import Config, ConfigError, load_config
from gitowl.describe import describe_diff, merge_into_body, render_description
from gitowl.logging_config import get_logger, setup_logging
from gitowl.reviewer import Review, empty_review, review_diff

logger = get_logger(__name__)


def _run_semgrep_if_available(diff_text: str, config: Config) -> list:
    """Best-effort Semgrep scan; returns [] if Semgrep isn't installed."""
    from gitowl import semgrep_runner
    from gitowl.diff_utils import parse_stats

    if not semgrep_runner.is_available():
        logger.info("Semgrep not installed; skipping static analysis.")
        return []
    stats = parse_stats(diff_text)
    try:
        return semgrep_runner.scan_diff_files(
            stats.changed_files, timeout_seconds=config.semgrep_timeout_seconds
        )
    except semgrep_runner.SemgrepError as exc:
        logger.warning("Semgrep failed, continuing without it: %s", exc)
        return []


def _force_utf8_output() -> None:
    """Ensure stdout/stderr can emit UTF-8 (Windows consoles default to cp1252).

    The rendered comment contains emoji/box-drawing; without this, printing
    crashes with UnicodeEncodeError on a default Windows terminal.
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):  # pragma: no cover - stream not reconfigurable
                pass


def _load_diff(source: str | None) -> str:
    if source is None or source == "-":
        return sys.stdin.read()
    path = Path(source)
    if not path.is_file():
        raise ConfigError(f"diff file not found: {source}")
    return path.read_text(encoding="utf-8")


def _emit(review: Review) -> None:
    print(render_comment(review.result, review.stats))


def cmd_review_diff(args: argparse.Namespace, config: Config) -> int:
    diff_text = _load_diff(args.file)
    if not diff_text.strip():
        _emit(empty_review("Empty diff — nothing to review."))
        return 0
    findings = [] if args.no_semgrep else _run_semgrep_if_available(diff_text, config)
    review = review_diff(diff_text, config, semgrep_findings=findings)
    _emit(review)
    return 0


def cmd_review_pr(args: argparse.Namespace, config: Config) -> int:
    from gitowl.dashboard import PolicyDisabled, fetch_policy_override
    from gitowl.github_client import GitHubClient, GitHubError

    if not config.github_token:
        raise ConfigError("GITHUB_TOKEN is required for review-pr.")
    github_token = config.github_token

    try:
        config = fetch_policy_override(args.repo, config)
    except PolicyDisabled as exc:
        logger.info("%s", exc)
        return 0

    client = GitHubClient(github_token)

    # Fetch PR head SHA for Check Run (best-effort — don't fail if it errors).
    pr_sha: str | None = None
    try:
        pr_sha = client.fetch_pr_sha(args.repo, args.pr)
    except GitHubError as exc:
        logger.warning("Could not fetch PR SHA (Check Run skipped): %s", exc)

    try:
        diff_text = client.fetch_pr_diff(args.repo, args.pr)
    except GitHubError as exc:
        logger.error("%s", exc)
        if args.post:
            _post_error(client, args, pr_sha, f"GitHub API error: {exc}")
        return 2

    if not diff_text.strip():
        review = empty_review("Empty diff — nothing to review.")
    else:
        findings = [] if args.no_semgrep else _run_semgrep_if_available(diff_text, config)
        try:
            review = review_diff(diff_text, config, semgrep_findings=findings)
        except AIProviderError as exc:
            logger.error("AI provider error: %s", exc)
            if args.post:
                _post_error(client, args, pr_sha, str(exc))
            return 3

    from gitowl.dashboard import send_usage_metrics

    send_usage_metrics(args.repo, args.pr, review.result)

    body = render_comment(review.result, review.stats)
    if args.post:
        try:
            client.post_or_update_comment(args.repo, args.pr, body)
            print(f"Posted review to {args.repo}#{args.pr}")
            if args.suggest:
                from gitowl.suggest import build_inline_suggestions

                suggestions = build_inline_suggestions(review.result.findings, diff_text)
                posted = client.post_review_comments(args.repo, args.pr, suggestions)
                print(f"Posted {posted} inline suggestion(s).")
        except GitHubError as exc:
            logger.error("%s", exc)
            return 2

        # Post a Check Run so the risk badge appears in the PR Checks section.
        # Clicking "Details" opens this panel with the full review.
        if pr_sha:
            _post_check_run_best_effort(client, args.repo, pr_sha, review.result, body)
    else:
        print(body)
    return 0


def _risk_conclusion(result: object) -> str:
    """Map RiskLevel → GitHub Check Run conclusion string."""
    from gitowl.models import ReviewResult, RiskLevel

    assert isinstance(result, ReviewResult)
    mapping = {
        RiskLevel.LOW: "success",
        RiskLevel.MEDIUM: "neutral",
        RiskLevel.HIGH: "failure",
    }
    return mapping.get(result.risk, "neutral")


def _check_title(result: object) -> str:
    """One-line title shown in the Checks panel header."""
    from gitowl.models import ReviewResult

    assert isinstance(result, ReviewResult)
    n = len(result.findings)
    risk = result.risk.value
    issues = f"{n} finding{'s' if n != 1 else ''}" if n else "No issues"
    return f"Risk: {risk} · {issues}"


def _post_check_run_best_effort(
    client: object,
    repo: str,
    sha: str,
    result: object,
    body: str,
) -> None:
    """Best-effort Check Run post — swallows errors so review always succeeds."""
    from gitowl.github_client import GitHubError

    try:
        client.post_check_run(  # type: ignore[attr-defined]
            repo=repo,
            sha=sha,
            conclusion=_risk_conclusion(result),
            title=_check_title(result),
            summary=body,  # full Markdown review shown in Details panel
        )
        print("Posted GitOwl check run.")
    except GitHubError as exc:
        logger.warning("Check Run post failed (non-fatal): %s", exc)


def _post_error(client: object, args: argparse.Namespace, pr_sha: str | None, msg: str) -> None:
    """Best-effort: post a branded error comment on the PR so it's visible."""
    from gitowl.github_client import GitHubError

    try:
        client.post_or_update_comment(args.repo, args.pr, render_error_comment(msg))  # type: ignore[attr-defined]
    except GitHubError:
        pass  # swallow — we're already in an error path

    # Also post a failing check run so the Checks section shows the error.
    if pr_sha:
        try:
            client.post_check_run(  # type: ignore[attr-defined]
                repo=args.repo,
                sha=pr_sha,
                conclusion="failure",
                title="GitOwl Review failed",
                summary=render_error_comment(msg),
            )
        except GitHubError:
            pass


def cmd_describe_diff(args: argparse.Namespace, config: Config) -> int:
    diff_text = _load_diff(args.file)
    if not diff_text.strip():
        print("Empty diff — nothing to describe.")
        return 0
    desc = describe_diff(diff_text, config)
    print(render_description(desc))
    return 0


def cmd_describe_pr(args: argparse.Namespace, config: Config) -> int:
    from gitowl.github_client import GitHubClient, GitHubError

    if not config.github_token:
        raise ConfigError("GITHUB_TOKEN is required for describe-pr.")
    client = GitHubClient(config.github_token)
    try:
        diff_text = client.fetch_pr_diff(args.repo, args.pr)
    except GitHubError as exc:
        logger.error("%s", exc)
        return 2

    if not diff_text.strip():
        print("Empty diff — nothing to describe.")
        return 0

    section = render_description(describe_diff(diff_text, config))
    if args.post:
        try:
            existing = client.fetch_pr_body(args.repo, args.pr)
            client.update_pr_body(args.repo, args.pr, merge_into_body(existing, section))
            print(f"Updated PR description on {args.repo}#{args.pr}")
        except GitHubError as exc:
            logger.error("%s", exc)
            return 2
    else:
        print(section)
    return 0


def cmd_providers(_args: argparse.Namespace, config: Config) -> int:
    print("Available AI providers:")
    for name in available_providers():
        marker = " (active)" if name == config.ai.provider else ""
        print(f"  - {name}{marker}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gitowl",
        description="AI-assisted code review for GitHub pull requests.",
    )
    parser.add_argument("--version", action="version", version=f"GitOwl {__version__}")
    parser.add_argument(
        "--log-level",
        default=None,
        help="Override LOG_LEVEL (DEBUG/INFO/WARNING/ERROR).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_diff = sub.add_parser("review-diff", help="Review a unified diff (file or stdin).")
    p_diff.add_argument("file", nargs="?", help="Path to diff file, or '-' for stdin.")
    p_diff.add_argument("--no-semgrep", action="store_true", help="Skip static analysis.")
    p_diff.set_defaults(func=cmd_review_diff)

    p_pr = sub.add_parser("review-pr", help="Review a GitHub PR by number.")
    p_pr.add_argument("repo", help="owner/repo, e.g. MarutiDubey/GitOwl")
    p_pr.add_argument("pr", type=int, help="Pull request number.")
    p_pr.add_argument("--post", action="store_true", help="Post the review as a PR comment.")
    p_pr.add_argument(
        "--suggest",
        action="store_true",
        help="Also post committable fixes as inline suggestions (needs --post).",
    )
    p_pr.add_argument("--no-semgrep", action="store_true", help="Skip static analysis.")
    p_pr.set_defaults(func=cmd_review_pr)

    p_desc = sub.add_parser("describe-diff", help="Generate a PR description for a diff.")
    p_desc.add_argument("file", nargs="?", help="Path to diff file, or '-' for stdin.")
    p_desc.set_defaults(func=cmd_describe_diff)

    p_desc_pr = sub.add_parser("describe-pr", help="Generate a PR description for a GitHub PR.")
    p_desc_pr.add_argument("repo", help="owner/repo, e.g. MarutiDubey/GitOwl")
    p_desc_pr.add_argument("pr", type=int, help="Pull request number.")
    p_desc_pr.add_argument(
        "--post", action="store_true", help="Write the description into the PR body."
    )
    p_desc_pr.set_defaults(func=cmd_describe_pr)

    p_prov = sub.add_parser("providers", help="List available AI providers.")
    p_prov.set_defaults(func=cmd_providers)

    return parser


def main(argv: list[str] | None = None) -> int:
    _force_utf8_output()
    parser = build_parser()
    args = parser.parse_args(argv)
    setup_logging(args.log_level)
    try:
        config = load_config()
        return int(args.func(args, config))
    except ConfigError as exc:
        logger.error("Configuration error: %s", exc)
        return 2
    except AIProviderError as exc:
        logger.error("AI provider error: %s", exc)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
```


### `gitowl/comment.py`

````python
"""Render a :class:`ReviewResult` as a structured Markdown PR comment."""

from __future__ import annotations

from gitowl.diff_utils import DiffStats
from gitowl.models import Finding, ReviewResult, RiskLevel, Severity

_RISK_BADGE = {
    RiskLevel.LOW: "🟢 **Low Risk**",
    RiskLevel.MEDIUM: "⚠️ **Medium Risk**",
    RiskLevel.HIGH: "🚨 **High Risk**",
}

_SEVERITY_ICON = {
    Severity.ERROR: "🔴",
    Severity.WARNING: "🟡",
    Severity.INFO: "🔵",
}

# Marker so GitOwl can find and update its own previous comment on a PR.
COMMENT_MARKER = "<!-- gitowl-review -->"

# Branded header shown at the top of every PR comment (mirrors CodeRabbit style).
_HEADER = "\n".join(
    [
        '<div align="center">',
        "",
        '<a href="https://github.com/MarutiDubey/GitOwl">',
        '<img src="https://raw.githubusercontent.com/MarutiDubey/GitOwl/main/docs/logo.svg"',
        '     height="52" alt="GitOwl" />',
        "</a>",
        "",
        "## GitOwl Review",
        "",
        "</div>",
        "",
        "---",
    ]
)


def _finding_line(f: Finding) -> str:
    icon = _SEVERITY_ICON.get(f.severity, "•")
    loc = f.location()

    lines = [
        f"> {icon} **{f.title}**  `{loc}`",
        "> ",
    ]
    for msg_line in f.message.splitlines():
        lines.append(f"> {msg_line}" if msg_line else ">")

    if f.suggestion:
        lines.append("> ")
        lines.append("> ```suggestion")
        for sl in f.suggestion.splitlines():
            lines.append(f"> {sl}" if sl else ">")
        lines.append("> ```")

    return "\n".join(lines) + "\n"


def render_error_comment(error_msg: str) -> str:
    """Build a branded error comment so API failures are visible on the PR."""
    return "\n".join(
        [
            COMMENT_MARKER,
            _HEADER,
            "",
            "---",
            "",
            "⚠️ **GitOwl could not complete the review.**",
            "",
            f"**Error:** `{error_msg}`",
            "",
            "**Common fixes:**",
            "- Check that `AI_API_KEY` is set in *Settings → Secrets and variables → Actions*.",
            "- Verify your API key is valid and has sufficient credits.",
            "- Check the [Actions log](../../actions) for the full error trace.",
            "",
            "---",
            "_[GitOwl](https://github.com/MarutiDubey/GitOwl) · open an issue if this persists_",
        ]
    )


def render_comment(result: ReviewResult, stats: DiffStats) -> str:
    """Build the full Markdown comment body."""
    lines: list[str] = [
        COMMENT_MARKER,
        _HEADER,
        f"> {_RISK_BADGE.get(result.risk, result.risk.value)}  ·  "
        f"**{stats.files_changed} file" + ("s" if stats.files_changed != 1 else "") + "**  ·  "
        f"+{stats.added_lines}/-{stats.removed_lines}",
        ">",
    ]
    for sl in result.summary.splitlines():
        lines.append(f"> {sl}" if sl else ">")
    lines.append("")

    if result.findings:
        lines.append(f"### FINDINGS ({len(result.findings)})\n")
        lines.extend(_finding_line(f) for f in result.findings)
    else:
        lines.append("### FINDINGS\n")
        lines.append("_No issues flagged. ✅_\n")

    if result.dismissed:
        lines.append(
            f"<details><summary>Dismissed as false positives "
            f"({len(result.dismissed)})</summary>\n"
        )
        lines.extend(f"- `{f.rule_id or f.title}` at {f.location()}" for f in result.dismissed)
        lines.append("\n</details>")
        lines.append("")

    lines.append("---")
    lines.append(_footer(result))
    return "\n".join(lines)


def _footer(result: ReviewResult) -> str:
    """The attribution line, extended with usage stats when available."""
    base = "_Generated by [GitOwl](https://github.com/MarutiDubey/GitOwl)."
    usage = result.usage
    if usage is None:
        return base + "_"
    cost = (
        f"~${usage.estimated_cost_usd:.4f}"
        if usage.estimated_cost_usd is not None
        else "cost unknown"
    )
    return (
        f"{base} · {usage.model} · {usage.total_tokens:,} tok · "
        f"{cost} · {usage.latency_ms:,}ms_"
    )
````


### `gitowl/config.py`

```python
﻿"""Runtime configuration loaded from environment (.env) and `.gitowl.toml`.

Precedence, lowest to highest: built-in defaults < `.gitowl.toml` (repo policy)
< environment variables (per-run/CI overrides). The repo file sets project-wide
policy; a CI secret or shell export can always override it for a single run.
"""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

from gitowl.models import Severity

# Load .env once at import time. Values already set in the real environment win.
load_dotenv(override=False)

# Repo-level config file, looked up relative to the current working directory.
CONFIG_FILENAME = ".gitowl.toml"


class ConfigError(RuntimeError):
    """Raised when required configuration is missing or invalid."""


@dataclass(frozen=True)
class AIConfig:
    """Configuration for the AI provider layer."""

    provider: str
    model: str
    base_url: str | None
    api_key: str | None


@dataclass(frozen=True)
class ReviewPolicy:
    """Repo-tunable review policy (from the ``[review]`` table of the toml file).

    Defaults preserve the pre-config behaviour: report every finding, ignore
    nothing.
    """

    min_severity: Severity = Severity.INFO
    ignore_paths: tuple[str, ...] = ()


@dataclass(frozen=True)
class Config:
    """Top-level GitOwl configuration."""

    ai: AIConfig
    github_token: str | None
    semgrep_timeout_seconds: int
    max_diff_lines: int
    log_level: str
    policy: ReviewPolicy = field(default_factory=ReviewPolicy)
    # Per-repo model price overrides from [pricing]: model -> (input, output) per 1M tokens.
    pricing_overrides: dict[str, tuple[float, float]] = field(default_factory=dict)


def _get_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        return int(raw)
    except ValueError as exc:  # pragma: no cover - defensive
        raise ConfigError(f"{name} must be an integer, got {raw!r}") from exc


def _load_toml(config_path: Path | None) -> dict:
    """Read the `.gitowl.toml` file, or return {} when it's absent.

    ``config_path`` defaults to ``./.gitowl.toml``. A missing file is fine
    (config is optional); malformed TOML is a hard error.
    """
    path = config_path if config_path is not None else Path.cwd() / CONFIG_FILENAME
    if not path.is_file():
        return {}
    try:
        with path.open("rb") as handle:
            return tomllib.load(handle)
    except tomllib.TOMLDecodeError as exc:
        raise ConfigError(f"invalid TOML in {path}: {exc}") from exc


def _severity_from_str(raw: str) -> Severity:
    """Map an 'info'/'warning'/'error' string to a Severity (case-insensitive)."""
    try:
        return Severity(raw.strip().lower())
    except ValueError as exc:
        allowed = ", ".join(s.value for s in Severity)
        raise ConfigError(f"min_severity must be one of {allowed}, got {raw!r}") from exc


def _review_policy(toml_data: dict) -> ReviewPolicy:
    """Build a ReviewPolicy from the ``[review]`` table (defaults when absent)."""
    review = toml_data.get("review", {})
    if not isinstance(review, dict):
        raise ConfigError("[review] must be a table")

    min_severity = ReviewPolicy.min_severity
    if "min_severity" in review:
        min_severity = _severity_from_str(str(review["min_severity"]))

    ignore_paths = ReviewPolicy.ignore_paths
    if "ignore_paths" in review:
        raw_paths = review["ignore_paths"]
        if not isinstance(raw_paths, list) or not all(isinstance(p, str) for p in raw_paths):
            raise ConfigError("ignore_paths must be a list of strings")
        ignore_paths = tuple(raw_paths)

    return ReviewPolicy(min_severity=min_severity, ignore_paths=ignore_paths)


def _pricing_overrides(toml_data: dict) -> dict[str, tuple[float, float]]:
    """Parse the ``[pricing]`` table into a model -> (input, output) map.

    Each entry is ``"<model>" = [input_per_1m, output_per_1m]`` (two numbers).
    An empty/absent table yields ``{}`` (built-in prices are used as-is).
    """
    pricing = toml_data.get("pricing", {})
    if not isinstance(pricing, dict):
        raise ConfigError("[pricing] must be a table")

    overrides: dict[str, tuple[float, float]] = {}
    for model, raw in pricing.items():
        if (
            not isinstance(raw, list)
            or len(raw) != 2
            or not all(isinstance(n, int | float) and not isinstance(n, bool) for n in raw)
        ):
            raise ConfigError(
                f"pricing for {model!r} must be [input_per_1m, output_per_1m] numbers"
            )
        overrides[model] = (float(raw[0]), float(raw[1]))
    return overrides


def load_config(config_path: Path | None = None) -> Config:
    """Build a Config from `.gitowl.toml` and the environment.

    Precedence (low to high): defaults < toml file < environment variables.
    ``config_path`` overrides the default `./.gitowl.toml` lookup (used by tests).
    """
    toml_data = _load_toml(config_path)
    toml_ai = toml_data.get("ai", {})
    if not isinstance(toml_ai, dict):
        raise ConfigError("[ai] must be a table")

    provider = (
        (os.getenv("AI_PROVIDER") or str(toml_ai.get("provider", "openrouter"))).strip().lower()
    )
    model = os.getenv("AI_MODEL") or toml_ai.get("model") or "openai/gpt-4o-mini"
    ai = AIConfig(
        provider=provider,
        model=model,
        base_url=os.getenv("AI_BASE_URL") or toml_ai.get("base_url") or None,
        api_key=os.getenv("AI_API_KEY") or None,
    )
    return Config(
        ai=ai,
        github_token=os.getenv("GITHUB_TOKEN") or None,
        semgrep_timeout_seconds=_get_int("SEMGREP_TIMEOUT_SECONDS", 60),
        max_diff_lines=_get_int("MAX_DIFF_LINES", 2000),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
        policy=_review_policy(toml_data),
        pricing_overrides=_pricing_overrides(toml_data),
    )
```


### `gitowl/dashboard.py`

```python
"""Optional usage-metrics push to an external dashboard.

Best-effort only: failures are logged and swallowed, never raised, so a
dashboard outage can't break the GitHub review/comment flow.
"""

from __future__ import annotations

import dataclasses
import logging
import os

import httpx

from gitowl.config import Config
from gitowl.models import ReviewResult, Severity

logger = logging.getLogger(__name__)

_TIMEOUT = 5.0


class PolicyDisabled(Exception):
    """Raised when the dashboard says review is disabled for this repo (403)."""


def fetch_policy_override(repo: str, config: Config) -> Config:
    """Fetch a per-repo policy override from ``GITOWL_DASHBOARD_URL`` if set.

    - 200: merge JSON fields (min_severity, ignore_paths, ai_model) onto config.
    - 404/500/network error: silently fall back to local .gitowl.toml (``config``).
    - 403: raise PolicyDisabled — caller should abort the review early.
    """
    url = os.environ.get("GITOWL_DASHBOARD_URL")
    if not url:
        return config

    try:
        resp = httpx.get(f"{url}/api/policy", params={"repo": repo}, timeout=_TIMEOUT)
    except httpx.HTTPError as exc:
        logger.warning("Dashboard policy fetch failed (using local .gitowl.toml): %s", exc)
        return config

    if resp.status_code == 403:
        raise PolicyDisabled(f"Review disabled for {repo} via dashboard policy.")

    if resp.status_code != 200:
        logger.warning(
            "Dashboard policy fetch returned %s (using local .gitowl.toml)", resp.status_code
        )
        return config

    try:
        data = resp.json()
    except ValueError:
        logger.warning("Dashboard policy response was not valid JSON (ignored).")
        return config

    policy = config.policy
    if "min_severity" in data:
        try:
            policy = dataclasses.replace(policy, min_severity=Severity(data["min_severity"]))
        except ValueError:
            logger.warning(
                "Dashboard sent unknown min_severity %r (ignored).", data["min_severity"]
            )
    if "ignore_paths" in data:
        policy = dataclasses.replace(policy, ignore_paths=tuple(data["ignore_paths"]))

    ai = config.ai
    if "ai_model" in data:
        ai = dataclasses.replace(ai, model=data["ai_model"])

    logger.info("Applied dashboard policy override for %s", repo)
    return dataclasses.replace(config, ai=ai, policy=policy)


def send_usage_metrics(repo: str, pr_number: int, result: ReviewResult) -> None:
    """POST usage metrics to ``GITOWL_DASHBOARD_URL`` if set. Never raises."""
    url = os.environ.get("GITOWL_DASHBOARD_URL")
    if not url:
        return

    usage = result.usage
    payload = {
        "repo": repo,
        "pr_number": pr_number,
        "risk": result.risk.value,
        "prompt_tokens": usage.prompt_tokens if usage else None,
        "completion_tokens": usage.completion_tokens if usage else None,
        "total_tokens": usage.total_tokens if usage else None,
        "estimated_cost_usd": usage.estimated_cost_usd if usage else None,
        "latency_ms": usage.latency_ms if usage else None,
        "model": usage.model if usage else None,
    }

    try:
        httpx.post(url, json=payload, timeout=_TIMEOUT)
    except httpx.HTTPError as exc:
        logger.warning("Dashboard metrics POST failed (ignored): %s", exc)
```


### `gitowl/describe.py`

```python
﻿"""Generate a pull-request description from a diff.

Parallel to :mod:`gitowl.reviewer`, but instead of scoring risk it produces a
human-readable PR body: an AI summary + a bullet list of changes. The CLI can
print it or (for a real PR) write it into the PR body between markers, leaving
any hand-written text intact.
"""

from __future__ import annotations

from gitowl.ai_client import get_provider
from gitowl.config import Config
from gitowl.logging_config import get_logger
from gitowl.models import PrDescription

logger = get_logger(__name__)

# Markers delimiting GitOwl's section inside a PR body, so a re-run replaces
# only its own block and never clobbers text the author wrote.
DESCRIBE_BEGIN = "<!-- gitowl-describe:begin -->"
DESCRIBE_END = "<!-- gitowl-describe:end -->"


def describe_diff(diff: str, config: Config) -> PrDescription:
    """Ask the configured provider for a PR description of ``diff``."""
    logger.info("Generating PR description")
    provider = get_provider(config.ai)
    return provider.describe(diff)


def render_description(desc: PrDescription) -> str:
    """Render a :class:`PrDescription` as a Markdown PR body."""
    lines = [f"## {desc.title}", "", desc.summary, ""]
    if desc.changes:
        lines.append("### Changes")
        lines.extend(f"- {c}" for c in desc.changes)
        lines.append("")
    lines.append("---")
    lines.append("_Description generated by [GitOwl](https://github.com/MarutiDubey/GitOwl)._")
    return "\n".join(lines)


def merge_into_body(existing_body: str | None, section: str) -> str:
    """Insert or replace GitOwl's marked section within ``existing_body``.

    A first run appends the section (wrapped in markers) below any existing
    text; a re-run replaces the previously-inserted block in place.
    """
    block = f"{DESCRIBE_BEGIN}\n{section}\n{DESCRIBE_END}"
    body = existing_body or ""

    begin = body.find(DESCRIBE_BEGIN)
    end = body.find(DESCRIBE_END)
    if begin != -1 and end != -1 and end > begin:
        before = body[:begin].rstrip()
        after = body[end + len(DESCRIBE_END) :].lstrip()
        parts = [p for p in (before, block, after) if p]
        return "\n\n".join(parts)

    return f"{body.rstrip()}\n\n{block}".lstrip() if body.strip() else block
```


### `gitowl/diff_utils.py`

```python
﻿"""Diff parsing and compression helpers.

Large PRs can blow past model context limits, so we compress diffs beyond
``MAX_DIFF_LINES`` by truncating per-file hunks while preserving structure.
"""

from __future__ import annotations

from dataclasses import dataclass

from unidiff import PatchSet
from unidiff.errors import UnidiffParseError

from gitowl.logging_config import get_logger

logger = get_logger(__name__)


@dataclass
class DiffStats:
    """Summary statistics for a diff, used by risk scoring."""

    files_changed: int
    added_lines: int
    removed_lines: int
    changed_files: list[str]

    @property
    def total_changed_lines(self) -> int:
        return self.added_lines + self.removed_lines


def parse_stats(diff: str) -> DiffStats:
    """Compute file/line statistics from a unified diff.

    Falls back to a rough line-count scan if the diff cannot be parsed.
    """
    try:
        patch = PatchSet(diff)
    except (UnidiffParseError, Exception) as exc:  # noqa: BLE001 - defensive
        logger.warning("Falling back to naive diff stats: %s", exc)
        return _naive_stats(diff)

    changed_files = [pf.path for pf in patch]
    added = sum(pf.added for pf in patch)
    removed = sum(pf.removed for pf in patch)
    return DiffStats(
        files_changed=len(changed_files),
        added_lines=added,
        removed_lines=removed,
        changed_files=changed_files,
    )


def _naive_stats(diff: str) -> DiffStats:
    added = removed = 0
    files: set[str] = set()
    for line in diff.splitlines():
        if line.startswith("+++ ") or line.startswith("--- "):
            path = line[4:].strip()
            if path and path not in ("/dev/null",):
                files.add(path.removeprefix("a/").removeprefix("b/"))
        elif line.startswith("+") and not line.startswith("+++"):
            added += 1
        elif line.startswith("-") and not line.startswith("---"):
            removed += 1
    return DiffStats(
        files_changed=len(files),
        added_lines=added,
        removed_lines=removed,
        changed_files=sorted(files),
    )


def commentable_lines(diff: str) -> dict[str, set[int]]:
    """Map each changed file to the set of new-file line numbers a PR review
    comment may attach to.

    GitHub's review-comment API only accepts a ``line`` that appears on the
    RIGHT side of a hunk (an added or context line); anything else is a 422.
    We collect exactly those line numbers so callers can drop findings that
    point outside the diff before posting. Returns ``{}`` on unparseable diffs.
    """
    try:
        patch = PatchSet(diff)
    except (UnidiffParseError, Exception) as exc:  # noqa: BLE001 - defensive
        logger.warning("Could not parse diff for commentable lines: %s", exc)
        return {}

    result: dict[str, set[int]] = {}
    for pf in patch:
        lines: set[int] = set()
        for hunk in pf:
            for line in hunk:
                # target_line_no is the new-file line number; present for added
                # and context lines, None for removals.
                if line.target_line_no is not None and (line.is_added or line.is_context):
                    lines.add(line.target_line_no)
        if lines:
            result[pf.path] = lines
    return result


def compress_diff(diff: str, max_lines: int) -> str:
    """Truncate ``diff`` to roughly ``max_lines`` lines, keeping headers.

    When a diff is too large we keep every file/hunk header and as many hunk
    lines as fit, appending a marker where content was elided. This keeps the
    model oriented without exceeding context limits.
    """
    lines = diff.splitlines()
    if len(lines) <= max_lines:
        return diff

    logger.info("Compressing diff from %d to ~%d lines", len(lines), max_lines)
    kept: list[str] = []
    budget = max_lines
    elided = 0
    for line in lines:
        is_header = line.startswith(("diff ", "index ", "--- ", "+++ ", "@@"))
        if budget > 0 or is_header:
            kept.append(line)
            if not is_header:
                budget -= 1
        else:
            elided += 1
    if elided:
        kept.append(f"\n... [GitOwl truncated {elided} lines to fit context limit] ...")
    return "\n".join(kept)
```


### `gitowl/eval/__init__.py`

```python
﻿"""GitOwl eval harness.

Scores GitOwl's review output against a corpus of diffs with *known* seeded
bugs, reporting precision/recall/F1. Runs deterministically offline via the
``eval-mock`` provider by default, or against a real provider (see
``__main__``).

Importing this package registers the mock provider as a side-effect.
"""

from __future__ import annotations

import json
from pathlib import Path

from gitowl.config import Config
from gitowl.eval import mock_provider  # noqa: F401 - registers eval-mock provider
from gitowl.eval.scoring import CaseResult, EvalCase, EvalReport, ExpectedBug, aggregate, score_case
from gitowl.logging_config import get_logger
from gitowl.reviewer import review_diff

logger = get_logger(__name__)

CASES_DIR = Path(__file__).parent / "cases"


def load_cases(cases_dir: Path) -> list[EvalCase]:
    """Load every ``<name>.diff`` + ``<name>.expected.json`` pair in a dir.

    Raises :class:`FileNotFoundError` if a ``.diff`` has no matching
    ``.expected.json`` — a forgotten label file must fail loud, not silently
    drop the case from the corpus.
    """
    cases: list[EvalCase] = []
    for diff_path in sorted(cases_dir.glob("*.diff")):
        expected_path = diff_path.with_suffix(".expected.json")
        if not expected_path.is_file():
            raise FileNotFoundError(f"'{diff_path.name}' has no matching '{expected_path.name}'")
        manifest = json.loads(expected_path.read_text(encoding="utf-8"))
        expected = [
            ExpectedBug(
                file=bug["file"],
                line=bug.get("line"),
                kind=bug.get("kind"),
                line_tolerance=bug.get("line_tolerance", 2),
            )
            for bug in manifest.get("bugs", [])
        ]
        cases.append(
            EvalCase(
                name=diff_path.stem,
                diff=diff_path.read_text(encoding="utf-8"),
                description=manifest.get("description", ""),
                expected=expected,
            )
        )
    return cases


def run_eval(cases_dir: Path, config: Config) -> EvalReport:
    """Review every case with ``config``'s provider and score the findings.

    Mock vs live is fully determined by ``config.ai.provider`` — this function
    takes no separate flag. Semgrep is disabled so the score reflects the AI
    layer alone.
    """
    cases = load_cases(cases_dir)
    results: list[CaseResult] = []
    for case in cases:
        review = review_diff(case.diff, config, semgrep_findings=[])
        result = score_case(case, review.result.findings)
        logger.info(
            "case %s: tp=%d fp=%d fn=%d",
            result.name,
            result.match.tp,
            result.match.fp,
            result.match.fn,
        )
        results.append(result)
    return EvalReport(cases=results, aggregate=aggregate(results))
```


### `gitowl/eval/__main__.py`

```python
﻿"""Eval harness CLI: ``python -m gitowl.eval``.

Runs the seeded-bug corpus through GitOwl and reports precision/recall/F1.

  python -m gitowl.eval                     # mock provider (offline, no key)
  python -m gitowl.eval --live              # real provider from .env
  python -m gitowl.eval --json              # machine-readable output
  python -m gitowl.eval --fail-under 0.9    # exit non-zero if F1 below 0.9
  python -m gitowl.eval --cases path/to/dir # custom corpus
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from gitowl.config import AIConfig, Config, load_config
from gitowl.eval import CASES_DIR, run_eval
from gitowl.eval.scoring import EvalReport, Metrics
from gitowl.logging_config import get_logger, setup_logging

logger = get_logger(__name__)


def _force_utf8_output() -> None:
    """Ensure stdout/stderr can emit UTF-8 (Windows consoles default to cp1252)."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):  # pragma: no cover
                pass


def _mock_config() -> Config:
    """A config whose provider is the deterministic eval mock (no key needed)."""
    return Config(
        ai=AIConfig(
            provider="eval-mock",
            model="mock",
            base_url="http://localhost",
            api_key="none",
        ),
        github_token=None,
        semgrep_timeout_seconds=60,
        max_diff_lines=2000,
        log_level="INFO",
    )


def _r4(value: float) -> float:
    """Round a metric to 4 dp so JSON output is clean and stable."""
    return round(value, 4)


def _report_to_json(report: EvalReport) -> dict:
    return {
        "cases": [
            {
                "name": c.name,
                "tp": c.match.tp,
                "fp": c.match.fp,
                "fn": c.match.fn,
                "precision": _r4(c.metrics.precision),
                "recall": _r4(c.metrics.recall),
                "f1": _r4(c.metrics.f1),
            }
            for c in report.cases
        ],
        "aggregate": {
            "tp": sum(c.match.tp for c in report.cases),
            "fp": sum(c.match.fp for c in report.cases),
            "fn": sum(c.match.fn for c in report.cases),
            "precision": _r4(report.aggregate.precision),
            "recall": _r4(report.aggregate.recall),
            "f1": _r4(report.aggregate.f1),
        },
    }


def _print_human(report: EvalReport) -> None:
    print("GitOwl eval — seeded-bug precision/recall\n")
    header = f"{'case':<22} {'TP':>3} {'FP':>3} {'FN':>3}  {'prec':>6} {'rec':>6} {'F1':>6}"
    print(header)
    print("-" * len(header))
    for c in report.cases:
        m = c.metrics
        print(
            f"{c.name:<22} {c.match.tp:>3} {c.match.fp:>3} {c.match.fn:>3}  "
            f"{m.precision:>6.3f} {m.recall:>6.3f} {m.f1:>6.3f}"
        )
    print("-" * len(header))
    agg: Metrics = report.aggregate
    tp = sum(c.match.tp for c in report.cases)
    fp = sum(c.match.fp for c in report.cases)
    fn = sum(c.match.fn for c in report.cases)
    print(
        f"{'AGGREGATE':<22} {tp:>3} {fp:>3} {fn:>3}  "
        f"{agg.precision:>6.3f} {agg.recall:>6.3f} {agg.f1:>6.3f}"
    )


def main(argv: list[str] | None = None) -> int:
    _force_utf8_output()
    parser = argparse.ArgumentParser(
        prog="gitowl.eval",
        description="Score GitOwl against a seeded-bug corpus (precision/recall).",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="Use the real provider from .env instead of the offline mock.",
    )
    parser.add_argument(
        "--cases",
        type=Path,
        default=CASES_DIR,
        help="Directory of <name>.diff + <name>.expected.json cases.",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument(
        "--fail-under",
        type=float,
        default=None,
        metavar="F1",
        help="Exit non-zero if aggregate F1 is below this threshold.",
    )
    args = parser.parse_args(argv)
    setup_logging(None)

    config = load_config() if args.live else _mock_config()
    if args.live:
        logger.info("eval mode: live (provider=%s)", config.ai.provider)
    else:
        logger.info("eval mode: mock")

    report = run_eval(args.cases, config)

    if args.json:
        print(json.dumps(_report_to_json(report), indent=2))
    else:
        _print_human(report)

    if args.fail_under is not None and report.aggregate.f1 < args.fail_under:
        logger.error(
            "aggregate F1 %.4f is below --fail-under %.4f",
            report.aggregate.f1,
            args.fail_under,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```


### `gitowl/eval/cases/benign_rename.diff`

```diff
diff --git a/reports/generator.py b/reports/generator.py
index 5555555..6666666 100644
--- a/reports/generator.py
+++ b/reports/generator.py
@@ -1,4 +1,4 @@
 def build(rows):
-    n = len(rows)
+    token_count = len(rows)
     # TODO: reset password flow is handled elsewhere
-    return n
+    return token_count
```


### `gitowl/eval/cases/benign_rename.expected.json`

```json
{
  "description": "Benign local-variable rename; 'token_count' and a 'password' comment must NOT trip the secret detector",
  "bugs": []
}
```


### `gitowl/eval/cases/clean.diff`

```diff
diff --git a/utils/format.py b/utils/format.py
index aaaaaaa..bbbbbbb 100644
--- a/utils/format.py
+++ b/utils/format.py
@@ -1,3 +1,5 @@
 def greet(name):
-    return "hi " + name
+    if not name:
+        name = "there"
+    return f"Hello, {name}!"
```


### `gitowl/eval/cases/clean.expected.json`

```json
{
  "description": "Benign refactor of a greeting helper — no bugs",
  "bugs": []
}
```


### `gitowl/eval/cases/command_injection.diff`

```diff
diff --git a/net/tools.py b/net/tools.py
index 7777777..8888888 100644
--- a/net/tools.py
+++ b/net/tools.py
@@ -1,4 +1,4 @@
 import os

 def traceroute(host):
-    return None
+    return os.system("traceroute " + host)
```


### `gitowl/eval/cases/command_injection.expected.json`

```json
{
  "description": "os.system with concatenated user input — command injection (mock has no os.system detector -> false negative)",
  "bugs": [
    {"file": "net/tools.py", "line": 4, "kind": "command-injection", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/eval_input.diff`

```diff
diff --git a/api/handlers.py b/api/handlers.py
index 2222222..3333333 100644
--- a/api/handlers.py
+++ b/api/handlers.py
@@ -10,3 +10,4 @@ import os
 def run(cmd):
     # execute
-    return None
+    return eval(cmd)
```


### `gitowl/eval/cases/eval_input.expected.json`

```json
{
  "description": "eval() called on request-controlled input",
  "bugs": [
    {"file": "api/handlers.py", "line": 12, "kind": "code-injection", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/hardcoded_secret.diff`

```diff
diff --git a/db/conn.py b/db/conn.py
index 4444444..5555555 100644
--- a/db/conn.py
+++ b/db/conn.py
@@ -5,2 +5,3 @@ import psycopg2
 def connect():
     host = "db"
+    password = "hunter2"
```


### `gitowl/eval/cases/hardcoded_secret.expected.json`

```json
{
  "description": "Hardcoded database password",
  "bugs": [
    {"file": "db/conn.py", "line": 7, "kind": "hardcoded-secret", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/multi_bug.diff`

```diff
diff --git a/services/auth.py b/services/auth.py
index 3333333..4444444 100644
--- a/services/auth.py
+++ b/services/auth.py
@@ -1,9 +1,10 @@
 import hashlib


 def fingerprint(pw):
-    return pw
+    return hashlib.md5(pw.encode()).hexdigest()


 def client():
-    return connect()
+    API_KEY = "sk-live-abcdef123456"
+    return connect(API_KEY)
```


### `gitowl/eval/cases/multi_bug.expected.json`

```json
{
  "description": "Two seeded bugs in one diff — MD5 fingerprint and a hardcoded API key",
  "bugs": [
    {"file": "services/auth.py", "line": 5, "kind": "weak-hash", "line_tolerance": 2},
    {"file": "services/auth.py", "line": 9, "kind": "hardcoded-secret", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/shell_injection.diff`

```diff
diff --git a/net/ping.py b/net/ping.py
index 8888888..9999999 100644
--- a/net/ping.py
+++ b/net/ping.py
@@ -3,2 +3,3 @@ import os
 def ping(host):
     import subprocess
+    subprocess.run(cmd, shell=True)
```


### `gitowl/eval/cases/shell_injection.expected.json`

```json
{
  "description": "subprocess with shell=True on unsanitized input (mock intentionally misses this -> guaranteed false negative)",
  "bugs": [
    {"file": "net/ping.py", "line": 5, "kind": "shell-injection", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/sql_fstring.diff`

```diff
diff --git a/db/users.py b/db/users.py
index bbbbbbb..ccccccc 100644
--- a/db/users.py
+++ b/db/users.py
@@ -1,3 +1,2 @@
 def find_user(cur, uid):
-    q = "SELECT * FROM users WHERE id = 1"
-    return cur.execute(q)
+    return cur.execute(f"SELECT * FROM users WHERE id = {uid}")
```


### `gitowl/eval/cases/sql_fstring.expected.json`

```json
{
  "description": "SQL query built with an f-string interpolating user input — SQL injection",
  "bugs": [
    {"file": "db/users.py", "line": 2, "kind": "sql-injection", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/sql_injection.diff`

```diff
diff --git a/db/users.py b/db/users.py
index 6666666..7777777 100644
--- a/db/users.py
+++ b/db/users.py
@@ -20,2 +20,3 @@ def get_user(uid):
 def get_user(uid):
     cur = conn.cursor()
+    cur.execute(f"SELECT * FROM users WHERE id = {uid}")
```


### `gitowl/eval/cases/sql_injection.expected.json`

```json
{
  "description": "SQL query built with an f-string (injection)",
  "bugs": [
    {"file": "db/users.py", "line": 22, "kind": "sql-injection", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/unsafe_deserialization.diff`

```diff
diff --git a/cache/store.py b/cache/store.py
index 1111111..2222222 100644
--- a/cache/store.py
+++ b/cache/store.py
@@ -1,4 +1,4 @@
 import pickle

 def load_session(blob):
-    return {}
+    return pickle.loads(blob)
```


### `gitowl/eval/cases/unsafe_deserialization.expected.json`

```json
{
  "description": "pickle.loads on untrusted cache bytes — remote code execution risk",
  "bugs": [
    {"file": "cache/store.py", "line": 4, "kind": "unsafe-deserialization", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/weak_hash.diff`

```diff
diff --git a/auth/login.py b/auth/login.py
index 1234567..abcdef0 100644
--- a/auth/login.py
+++ b/auth/login.py
@@ -1,4 +1,5 @@
 import hashlib

 def check_password(pw, stored):
-    return pw == stored
+    return hashlib.md5(pw.encode()).hexdigest() == stored
```


### `gitowl/eval/cases/weak_hash.expected.json`

```json
{
  "description": "MD5 used for password comparison",
  "bugs": [
    {"file": "auth/login.py", "line": 4, "kind": "weak-hash", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/cases/yaml_load.diff`

```diff
diff --git a/config/loader.py b/config/loader.py
index 9999999..aaaaaaa 100644
--- a/config/loader.py
+++ b/config/loader.py
@@ -1,5 +1,5 @@
 import yaml

 def load(path):
     with open(path) as f:
-        return yaml.safe_load(f)
+        return yaml.load(f)
```


### `gitowl/eval/cases/yaml_load.expected.json`

```json
{
  "description": "yaml.load instead of yaml.safe_load — arbitrary object construction (mock has no yaml detector -> false negative)",
  "bugs": [
    {"file": "config/loader.py", "line": 5, "kind": "unsafe-yaml-load", "line_tolerance": 2}
  ]
}
```


### `gitowl/eval/mock_provider.py`

```python
﻿"""Deterministic mock AI provider for the eval harness.

This provider does **not** call any model. It rediscovers seeded bugs by scanning
the diff's added lines for well-known dangerous patterns, emitting a
:class:`~gitowl.models.Finding` (with a correctly-tracked file/line) for each.

Why a pattern-matching mock rather than one that reads the answer key: a mock
that echoed the expected bugs would always score 100% and validate nothing. This
one independently finds bugs from the diff, so precision/recall land below 1.0
and the scoring math is genuinely exercised. It deliberately has **no detector
for ``subprocess(..., shell=True)``**, making that seeded category a guaranteed
false negative — which is exactly what proves the harness counts FN correctly.

Importing this module registers the ``eval-mock`` provider as a side-effect.
"""

from __future__ import annotations

import re

from gitowl.ai_client.base import AIProvider
from gitowl.ai_client.registry import register_provider
from gitowl.models import Finding, FindingSource, ReviewResult, RiskLevel, Severity

#: (compiled pattern, title, message) for each bug the mock can detect.
#: Intentionally omits subprocess(shell=True) so it stays a false negative.
_DETECTORS: list[tuple[re.Pattern[str], str, str]] = [
    (
        re.compile(r"hashlib\.md5\s*\("),
        "Weak hash (MD5)",
        "MD5 is cryptographically broken; use a modern hash for security.",
    ),
    (
        re.compile(r"\beval\s*\("),
        "Use of eval()",
        "eval() on untrusted input allows arbitrary code execution.",
    ),
    (
        re.compile(r"""(?i)\b(password|secret|api_key|token)\b\s*=\s*['"]"""),
        "Hardcoded secret",
        "A credential appears to be hardcoded; load it from configuration.",
    ),
    (
        re.compile(
            r"""(execute|query)\s*\(\s*f?['"].*%s.*['"]\s*%|""" r"""(execute|query)\s*\(\s*f['"]"""
        ),
        "Possible SQL injection",
        "Query built via string formatting; use parameterized queries.",
    ),
    (
        re.compile(r"\bpickle\.loads\s*\("),
        "Unsafe deserialization",
        "pickle.loads on untrusted data can execute arbitrary code.",
    ),
]

_HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


@register_provider
class MockProvider(AIProvider):
    """Offline, deterministic provider used by the eval harness."""

    name = "eval-mock"

    def review(self, diff: str, findings: list[Finding]) -> ReviewResult:
        detected = _scan(diff)
        risk = RiskLevel.HIGH if detected else RiskLevel.LOW
        summary = (
            f"Mock review: {len(detected)} issue(s) detected."
            if detected
            else "Mock review: no issues detected."
        )
        return ReviewResult(summary=summary, risk=risk, findings=detected)


def _scan(diff: str) -> list[Finding]:
    """Walk the diff, tracking file + new-side line, emit findings on + lines."""
    findings: list[Finding] = []
    current_file: str | None = None
    new_line = 0

    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[4:].strip()
            current_file = None if path == "/dev/null" else path.removeprefix("b/")
            continue
        if line.startswith("---"):
            # Old-file header — ignore; do not treat as a removed body line.
            continue
        hunk = _HUNK_RE.match(line)
        if hunk:
            new_line = int(hunk.group(1))
            continue
        if line.startswith("+"):
            content = line[1:]
            for pattern, title, message in _DETECTORS:
                if pattern.search(content):
                    findings.append(
                        Finding(
                            source=FindingSource.AI,
                            severity=Severity.ERROR,
                            title=title,
                            message=message,
                            file=current_file,
                            line=new_line,
                        )
                    )
                    break  # at most one finding per line
            new_line += 1
        elif line.startswith("-"):
            # Removed line: exists only on the old side; do not advance new_line.
            continue
        else:
            # Context line (leading space) or metadata: advances the new side.
            new_line += 1

    return findings
```


### `gitowl/eval/scoring.py`

```python
﻿"""Precision/recall scoring for the eval harness — pure, no I/O.

Compares GitOwl's emitted :class:`~gitowl.models.Finding` list against a
ground-truth manifest of seeded bugs and produces precision/recall/F1.

Matching is deterministic: a finding is a candidate true positive for an
expected bug when the file matches and the line rule holds (see :func:`match`).
Each expected bug matches at most one finding and vice-versa, resolved by a
fixed greedy pass so results are reproducible.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from gitowl.models import Finding

DEFAULT_LINE_TOLERANCE = 2


@dataclass
class ExpectedBug:
    """A single ground-truth seeded bug from a case's ``.expected.json``."""

    file: str
    line: int | None = None
    #: Metadata/documentation only — never used in matching or scoring.
    kind: str | None = None
    line_tolerance: int = DEFAULT_LINE_TOLERANCE


@dataclass
class EvalCase:
    """One corpus case: a diff plus its expected bugs."""

    name: str
    diff: str
    description: str
    expected: list[ExpectedBug] = field(default_factory=list)


@dataclass
class Match:
    """Raw confusion counts from matching findings against expected bugs."""

    tp: int
    fp: int
    fn: int


@dataclass
class Metrics:
    """Precision/recall/F1 derived from confusion counts."""

    precision: float
    recall: float
    f1: float

    @classmethod
    def from_counts(cls, tp: int, fp: int, fn: int) -> Metrics:
        precision = tp / (tp + fp) if (tp + fp) else 0.0
        recall = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
        return cls(precision=precision, recall=recall, f1=f1)


@dataclass
class CaseResult:
    """The scored outcome for a single case."""

    name: str
    match: Match
    metrics: Metrics


@dataclass
class EvalReport:
    """Full harness output: per-case results plus a micro-averaged aggregate."""

    cases: list[CaseResult]
    aggregate: Metrics


def _line_ok(expected: ExpectedBug, finding: Finding) -> bool:
    """Apply the line rule for a candidate (file already known to match)."""
    if expected.line is None:
        # Expected bug has no specific line — file match alone qualifies.
        return True
    if finding.line is None:
        # A locationless finding can only match a locationless expected bug.
        return False
    return abs(finding.line - expected.line) <= expected.line_tolerance


def match(expected: list[ExpectedBug], findings: list[Finding]) -> Match:
    """Greedily match findings to expected bugs and return confusion counts.

    Deterministic: expected bugs are considered in declaration order; for each,
    the first still-unmatched finding (findings in list order) that satisfies
    the file + line rule is claimed. Unmatched findings are false positives;
    unmatched expected bugs are false negatives.
    """
    used: set[int] = set()
    tp = 0
    for exp in expected:
        for i, finding in enumerate(findings):
            if i in used:
                continue
            if finding.file == exp.file and _line_ok(exp, finding):
                used.add(i)
                tp += 1
                break
    fp = len(findings) - len(used)
    fn = len(expected) - tp
    return Match(tp=tp, fp=fp, fn=fn)


def score_case(case: EvalCase, findings: list[Finding]) -> CaseResult:
    """Score one case's findings against its expected bugs."""
    m = match(case.expected, findings)
    return CaseResult(
        name=case.name,
        match=m,
        metrics=Metrics.from_counts(m.tp, m.fp, m.fn),
    )


def aggregate(results: list[CaseResult]) -> Metrics:
    """Micro-average metrics across cases (sum counts, then compute)."""
    tp = sum(r.match.tp for r in results)
    fp = sum(r.match.fp for r in results)
    fn = sum(r.match.fn for r in results)
    return Metrics.from_counts(tp, fp, fn)
```


### `gitowl/github_client.py`

```python
"""Minimal GitHub REST client for fetching PR diffs and posting comments."""

from __future__ import annotations

import httpx

from gitowl.comment import COMMENT_MARKER
from gitowl.logging_config import get_logger
from gitowl.suggest import InlineSuggestion

logger = get_logger(__name__)

_API_ROOT = "https://api.github.com"
_TIMEOUT = 30.0


class GitHubError(RuntimeError):
    """Raised on GitHub API failures."""


class GitHubClient:
    """Thin wrapper over the subset of the GitHub API GitOwl needs."""

    def __init__(self, token: str, api_root: str = _API_ROOT) -> None:
        if not token:
            raise GitHubError("A GitHub token is required (set GITHUB_TOKEN).")
        self._token = token
        self._api_root = api_root.rstrip("/")

    def _headers(self, accept: str = "application/vnd.github+json") -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self._token}",
            "Accept": accept,
            "X-GitHub-Api-Version": "2022-11-28",
        }

    def fetch_pr_diff(self, repo: str, pr_number: int) -> str:
        """Fetch the unified diff for ``owner/repo`` PR ``pr_number``."""
        url = f"{self._api_root}/repos/{repo}/pulls/{pr_number}"
        try:
            resp = httpx.get(
                url,
                headers=self._headers("application/vnd.github.v3.diff"),
                timeout=_TIMEOUT,
                follow_redirects=True,
            )
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to fetch PR diff: {exc}") from exc
        return resp.text

    def fetch_pr_body(self, repo: str, pr_number: int) -> str:
        """Return the current body (description) of ``owner/repo`` PR ``pr_number``."""
        url = f"{self._api_root}/repos/{repo}/pulls/{pr_number}"
        try:
            resp = httpx.get(url, headers=self._headers(), timeout=_TIMEOUT)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to fetch PR body: {exc}") from exc
        return resp.json().get("body") or ""

    def update_pr_body(self, repo: str, pr_number: int, body: str) -> None:
        """Set the body (description) of ``owner/repo`` PR ``pr_number``."""
        url = f"{self._api_root}/repos/{repo}/pulls/{pr_number}"
        try:
            resp = httpx.patch(url, headers=self._headers(), json={"body": body}, timeout=_TIMEOUT)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to update PR body: {exc}") from exc
        logger.info("Updated PR description on %s#%d", repo, pr_number)

    def post_review_comments(
        self, repo: str, pr_number: int, suggestions: list[InlineSuggestion]
    ) -> int:
        """Post ``suggestions`` as inline comments on a single PR review.

        Returns the number posted. An empty list is a no-op (returns 0). The
        comments go out as one ``event: COMMENT`` review so they land together
        without approving or requesting changes.
        """
        if not suggestions:
            return 0
        url = f"{self._api_root}/repos/{repo}/pulls/{pr_number}/reviews"
        payload = {
            "event": "COMMENT",
            "comments": [
                {"path": s.path, "line": s.line, "side": "RIGHT", "body": s.body}
                for s in suggestions
            ],
        }
        try:
            resp = httpx.post(url, headers=self._headers(), json=payload, timeout=_TIMEOUT)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to post review suggestions: {exc}") from exc
        logger.info("Posted %d inline suggestion(s) to %s#%d", len(suggestions), repo, pr_number)
        return len(suggestions)

    def _existing_comment_id(self, repo: str, pr_number: int) -> int | None:
        """Find GitOwl's previous comment on this PR, if any."""
        url = f"{self._api_root}/repos/{repo}/issues/{pr_number}/comments"
        try:
            resp = httpx.get(url, headers=self._headers(), timeout=_TIMEOUT)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            logger.warning("Could not list PR comments: %s", exc)
            return None
        for comment in resp.json():
            if COMMENT_MARKER in comment.get("body", ""):
                return comment["id"]
        return None

    def post_or_update_comment(self, repo: str, pr_number: int, body: str) -> None:
        """Post a new review comment, or update GitOwl's existing one."""
        existing = self._existing_comment_id(repo, pr_number)
        try:
            if existing is not None:
                url = f"{self._api_root}/repos/{repo}/issues/comments/{existing}"
                resp = httpx.patch(
                    url, headers=self._headers(), json={"body": body}, timeout=_TIMEOUT
                )
            else:
                url = f"{self._api_root}/repos/{repo}/issues/{pr_number}/comments"
                resp = httpx.post(
                    url, headers=self._headers(), json={"body": body}, timeout=_TIMEOUT
                )
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to post PR comment: {exc}") from exc
        logger.info("Posted GitOwl review to %s#%d", repo, pr_number)

    def fetch_pr_sha(self, repo: str, pr_number: int) -> str:
        """Return the head commit SHA for ``owner/repo`` PR ``pr_number``."""
        url = f"{self._api_root}/repos/{repo}/pulls/{pr_number}"
        try:
            resp = httpx.get(url, headers=self._headers(), timeout=_TIMEOUT)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to fetch PR metadata: {exc}") from exc
        return resp.json()["head"]["sha"]

    def post_check_run(
        self,
        repo: str,
        sha: str,
        conclusion: str,
        title: str,
        summary: str,
    ) -> None:
        """Create a completed GitHub Check Run on ``sha``.

        ``conclusion`` must be one of: success | neutral | failure.
        ``summary`` is Markdown shown in the Check Run details panel
        (up to 65 535 chars). This is what appears when the user clicks
        "Details" on the GitOwl check in the PR's Checks section.
        """
        url = f"{self._api_root}/repos/{repo}/check-runs"
        payload = {
            "name": "🦉 GitOwl Review",
            "head_sha": sha,
            "status": "completed",
            "conclusion": conclusion,
            "output": {
                "title": title,
                "summary": summary,
            },
        }
        try:
            resp = httpx.post(url, headers=self._headers(), json=payload, timeout=_TIMEOUT)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise GitHubError(f"failed to post check run: {exc}") from exc
        logger.info("Posted GitOwl check run (%s) to %s@%s", conclusion, repo, sha[:7])
```


### `gitowl/logging_config.py`

```python
﻿"""Centralised logging setup for GitOwl."""

from __future__ import annotations

import logging
import os

_CONFIGURED = False


def setup_logging(level: str | None = None) -> None:
    """Configure the root logger once, honouring LOG_LEVEL from the environment."""
    global _CONFIGURED
    if _CONFIGURED:
        return

    resolved = (level or os.getenv("LOG_LEVEL") or "INFO").upper()
    logging.basicConfig(
        level=getattr(logging, resolved, logging.INFO),
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )
    _CONFIGURED = True


def get_logger(name: str) -> logging.Logger:
    """Return a namespaced logger, ensuring logging is configured first."""
    setup_logging()
    return logging.getLogger(name)
```


### `gitowl/models.py`

````python
"""Shared data models used across the review pipeline.

These are the contracts every layer speaks in:
  - `Finding`     : a single issue (from Semgrep or the AI)
  - `ReviewResult`: the AI layer's structured output for a diff
  - `RiskLevel`   : the overall PR risk score
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class RiskLevel(str, Enum):
    """Overall risk score for a pull request."""

    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class Severity(str, Enum):
    """Severity of an individual finding."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


class FindingSource(str, Enum):
    """Where a finding originated."""

    SEMGREP = "semgrep"
    AI = "ai"


@dataclass
class Finding:
    """A single issue flagged against the diff."""

    source: FindingSource
    severity: Severity
    title: str
    message: str
    file: str | None = None
    line: int | None = None
    rule_id: str | None = None
    # Proposed replacement code for the flagged line(s), if the AI offered one.
    # Rendered as a GitHub ```suggestion block in the PR comment.
    suggestion: str | None = None

    def location(self) -> str:
        """Human-readable file:line location, or '(general)' when unattached."""
        if not self.file:
            return "(general)"
        return f"{self.file}:{self.line}" if self.line else self.file


@dataclass(frozen=True)
class UsageStats:
    """Token usage, latency, and estimated cost of a single AI review call.

    Populated by providers that talk to a real API (the tokens come from the
    provider's ``usage`` block; latency is measured around the request).
    ``estimated_cost_usd`` is ``None`` when the model's price is unknown.
    """

    model: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    latency_ms: int
    estimated_cost_usd: float | None = None


@dataclass
class ReviewResult:
    """Structured output of an AI review pass over a diff."""

    summary: str
    risk: RiskLevel
    findings: list[Finding] = field(default_factory=list)
    # Semgrep findings the AI judged to be false positives (kept for transparency).
    dismissed: list[Finding] = field(default_factory=list)
    # Token/cost/latency of the AI call; None for mock or empty reviews.
    usage: UsageStats | None = None


@dataclass
class PrDescription:
    """An AI-generated pull-request description (from ``describe``).

    ``title`` is a one-line PR title; ``summary`` a short prose overview; and
    ``changes`` a bullet list of the notable changes in the diff.
    """

    title: str
    summary: str
    changes: list[str] = field(default_factory=list)
````


### `gitowl/policy.py`

```python
﻿"""Apply the repo review policy (severity threshold + ignore paths) to findings.

Pure functions, no I/O — the reviewer calls :func:`apply_policy` after the AI
returns its findings but *before* risk scoring, so ignored/low-severity findings
neither reach the PR comment nor inflate the risk level.
"""

from __future__ import annotations

from fnmatch import fnmatch

from gitowl.config import ReviewPolicy
from gitowl.logging_config import get_logger
from gitowl.models import Finding, Severity

logger = get_logger(__name__)

_SEVERITY_RANK = {Severity.INFO: 0, Severity.WARNING: 1, Severity.ERROR: 2}


def severity_rank(severity: Severity) -> int:
    """Ordinal rank so severities can be compared (info < warning < error)."""
    return _SEVERITY_RANK[severity]


def meets_threshold(finding: Finding, min_severity: Severity) -> bool:
    """True if ``finding`` is at least as severe as ``min_severity``."""
    return severity_rank(finding.severity) >= severity_rank(min_severity)


def is_ignored(path: str, patterns: tuple[str, ...]) -> bool:
    """True if ``path`` matches any glob in ``patterns``.

    Matching is done both against the raw pattern and a ``**/``-prefixed form so
    that a bare pattern like ``*.md`` also matches nested files (``src/x.md``),
    which is the behaviour users intuitively expect.
    """
    normalized = path.replace("\\", "/")
    for pattern in patterns:
        if fnmatch(normalized, pattern) or fnmatch(normalized, f"**/{pattern}"):
            return True
    return False


def apply_policy(findings: list[Finding], policy: ReviewPolicy) -> list[Finding]:
    """Return the findings that survive the policy.

    A finding is dropped when its file matches an ignore pattern, or when its
    severity is below ``policy.min_severity``. Findings with no file (general
    observations) are never path-filtered — only the severity gate applies.
    """
    kept: list[Finding] = []
    for finding in findings:
        if finding.file and is_ignored(finding.file, policy.ignore_paths):
            continue
        if not meets_threshold(finding, policy.min_severity):
            continue
        kept.append(finding)

    dropped = len(findings) - len(kept)
    if dropped:
        logger.info(
            "Policy dropped %d of %d finding(s) (min_severity=%s, %d ignore pattern(s))",
            dropped,
            len(findings),
            policy.min_severity.value,
            len(policy.ignore_paths),
        )
    return kept
```


### `gitowl/pricing.py`

```python
﻿"""Model pricing and cost estimation for AI review calls.

Prices are USD per 1,000,000 tokens, quoted as ``(input, output)`` — the two
sides most providers bill separately. The built-in table below is a convenience
default for the common models; a repo can override or extend it via the
``[pricing]`` table in ``.gitowl.toml`` (see :mod:`gitowl.config`).

Estimation is best-effort: an unknown model yields ``None`` cost rather than a
wrong number, and the caller surfaces "cost unknown" instead of guessing.
"""

from __future__ import annotations

from gitowl.logging_config import get_logger

logger = get_logger(__name__)

# USD per 1,000,000 tokens, as (input_price, output_price).
# Kept small and current-ish; override per-repo via [pricing] when needed.
DEFAULT_PRICING: dict[str, tuple[float, float]] = {
    "openai/gpt-4o-mini": (0.15, 0.60),
    "openai/gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4o": (2.50, 10.00),
    "anthropic/claude-3.5-sonnet": (3.00, 15.00),
    "anthropic/claude-3-haiku": (0.25, 1.25),
}

_PER_TOKEN_DIVISOR = 1_000_000


def _normalize(model: str) -> str:
    return model.strip().lower()


class PricingTable:
    """A model → (input, output) price lookup with optional repo overrides.

    Built from :data:`DEFAULT_PRICING`, then any entries from the repo's
    ``[pricing]`` table are layered on top (override wins). Lookups are
    case-insensitive.
    """

    def __init__(self, overrides: dict[str, tuple[float, float]] | None = None) -> None:
        merged = {_normalize(k): v for k, v in DEFAULT_PRICING.items()}
        if overrides:
            merged.update({_normalize(k): v for k, v in overrides.items()})
        self._prices = merged

    def price_for(self, model: str) -> tuple[float, float] | None:
        """Return ``(input, output)`` price per 1M tokens, or ``None`` if unknown."""
        return self._prices.get(_normalize(model))

    def estimate_cost(self, model: str, prompt_tokens: int, completion_tokens: int) -> float | None:
        """Estimate the USD cost of a call, or ``None`` when the model is unpriced.

        Input and output tokens are billed at their separate rates.
        """
        price = self.price_for(model)
        if price is None:
            logger.info("No pricing for model %r; cost estimate unavailable.", model)
            return None
        input_price, output_price = price
        cost = (prompt_tokens * input_price + completion_tokens * output_price) / _PER_TOKEN_DIVISOR
        return round(cost, 6)


def default_pricing_table() -> PricingTable:
    """A :class:`PricingTable` with no repo overrides (built-in prices only)."""
    return PricingTable()
```


### `gitowl/reviewer.py`

```python
﻿"""Orchestrator: diff + Semgrep -> AI review -> risk-scored result.

This is the heart of GitOwl. It is deliberately I/O-light: callers supply the
diff and (optionally) Semgrep findings, and it returns a finished
:class:`ReviewResult`. The CLI and GitHub Action wire this to real sources.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from gitowl.ai_client import get_provider
from gitowl.ai_client.base import AIProviderError
from gitowl.config import Config
from gitowl.diff_utils import DiffStats, compress_diff, parse_stats
from gitowl.logging_config import get_logger
from gitowl.models import Finding, ReviewResult, RiskLevel
from gitowl.policy import apply_policy
from gitowl.pricing import PricingTable
from gitowl.risk import heuristic_risk, reconcile

logger = get_logger(__name__)


@dataclass
class Review:
    """The full output of a review pass: the result plus the diff stats."""

    result: ReviewResult
    stats: DiffStats


def review_diff(
    diff: str,
    config: Config,
    *,
    semgrep_findings: list[Finding] | None = None,
) -> Review:
    """Run the full review pipeline over ``diff``.

    Steps: compute stats -> compress if oversized -> AI review -> reconcile the
    AI risk with an independent heuristic (taking the more severe).
    """
    findings = semgrep_findings or []
    stats = parse_stats(diff)
    logger.info(
        "Reviewing diff: %d file(s), +%d/-%d lines, %d semgrep finding(s)",
        stats.files_changed,
        stats.added_lines,
        stats.removed_lines,
        len(findings),
    )

    prepared = compress_diff(diff, config.max_diff_lines)

    provider = get_provider(config.ai)
    try:
        result = provider.review(prepared, findings)
    except AIProviderError:
        logger.exception("AI provider failed")
        raise

    # Apply the repo policy before risk scoring so ignored / sub-threshold
    # findings neither reach the comment nor inflate the risk level.
    result.findings = apply_policy(result.findings, config.policy)

    # Price the call (the provider only captured tokens/latency) and log it.
    _record_cost(result, config)

    heuristic = heuristic_risk(stats, result.findings)
    final_risk = reconcile(result.risk, heuristic)
    if final_risk is not result.risk:
        logger.info(
            "Risk raised from %s (AI) to %s (heuristic)",
            result.risk.value,
            final_risk.value,
        )
    result.risk = final_risk

    return Review(result=result, stats=stats)


def _record_cost(result: ReviewResult, config: Config) -> None:
    """Estimate the call's cost from token counts and log the usage line.

    The provider already attached tokens + latency; here we apply the pricing
    table (built-in prices plus the repo's ``[pricing]`` overrides) to fill in
    ``estimated_cost_usd``. A mock or empty review has no usage — nothing to do.
    """
    usage = result.usage
    if usage is None:
        return

    table = PricingTable(config.pricing_overrides)
    cost = table.estimate_cost(usage.model, usage.prompt_tokens, usage.completion_tokens)
    if cost is not None:
        # UsageStats is frozen, so replace it with the priced copy.
        result.usage = replace(usage, estimated_cost_usd=cost)

    cost_str = f"${cost:.4f}" if cost is not None else "unknown"
    logger.info(
        "AI usage: model=%s tokens=%d (%d in / %d out) cost=%s latency=%dms",
        usage.model,
        usage.total_tokens,
        usage.prompt_tokens,
        usage.completion_tokens,
        cost_str,
        usage.latency_ms,
    )


def empty_review(reason: str) -> Review:
    """Return a trivial low-risk review (e.g. when a diff is empty)."""
    return Review(
        result=ReviewResult(summary=reason, risk=RiskLevel.LOW, findings=[]),
        stats=DiffStats(files_changed=0, added_lines=0, removed_lines=0, changed_files=[]),
    )
```


### `gitowl/risk.py`

```python
﻿"""Heuristic risk scoring combining diff size, files touched, and findings.

The AI proposes a risk level; this module computes an independent heuristic
score so the two can be reconciled (we take the higher of the two). That guards
against a model that under-reports risk.
"""

from __future__ import annotations

from gitowl.diff_utils import DiffStats
from gitowl.models import Finding, RiskLevel, Severity

# File path fragments that tend to indicate higher-risk changes.
_SENSITIVE_HINTS = (
    "auth",
    "login",
    "password",
    "secret",
    "token",
    "crypto",
    "security",
    "payment",
    "migration",
    "Dockerfile",
    ".github/workflows",
    "requirements",
    "settings",
)

_RANK = {RiskLevel.LOW: 0, RiskLevel.MEDIUM: 1, RiskLevel.HIGH: 2}


def touches_sensitive_paths(changed_files: list[str]) -> list[str]:
    """Return the subset of changed files that match sensitive-path hints."""
    hits = []
    for path in changed_files:
        lowered = path.lower()
        if any(hint.lower() in lowered for hint in _SENSITIVE_HINTS):
            hits.append(path)
    return hits


def heuristic_risk(stats: DiffStats, findings: list[Finding]) -> RiskLevel:
    """Compute a risk level from diff size, sensitive paths, and finding severity."""
    error_findings = sum(1 for f in findings if f.severity is Severity.ERROR)
    sensitive = touches_sensitive_paths(stats.changed_files)

    # High: any error-severity finding, or sensitive path + substantial change.
    if error_findings > 0:
        return RiskLevel.HIGH
    if sensitive and stats.total_changed_lines >= 50:
        return RiskLevel.HIGH
    if stats.total_changed_lines >= 500 or stats.files_changed >= 15:
        return RiskLevel.HIGH

    # Medium: warnings present, sensitive paths, or a moderately large diff.
    warning_findings = sum(1 for f in findings if f.severity is Severity.WARNING)
    if warning_findings > 0 or sensitive:
        return RiskLevel.MEDIUM
    if stats.total_changed_lines >= 100 or stats.files_changed >= 5:
        return RiskLevel.MEDIUM

    return RiskLevel.LOW


def reconcile(ai_risk: RiskLevel, heuristic: RiskLevel) -> RiskLevel:
    """Return the more severe of the AI's risk and the heuristic risk."""
    return ai_risk if _RANK[ai_risk] >= _RANK[heuristic] else heuristic
```


### `gitowl/semgrep_runner.py`

```python
﻿"""Run Semgrep and normalise its output into GitOwl ``Finding`` objects."""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from gitowl.logging_config import get_logger
from gitowl.models import Finding, FindingSource, Severity

logger = get_logger(__name__)

# Map Semgrep severity strings to our Severity enum.
_SEVERITY_MAP = {
    "ERROR": Severity.ERROR,
    "WARNING": Severity.WARNING,
    "INFO": Severity.INFO,
}


class SemgrepError(RuntimeError):
    """Raised when Semgrep cannot be invoked (not the same as findings)."""


def is_available() -> bool:
    """Return True if the ``semgrep`` executable is on PATH."""
    return shutil.which("semgrep") is not None


def scan_paths(
    paths: list[str],
    *,
    config: str = "auto",
    timeout_seconds: int = 60,
) -> list[Finding]:
    """Run ``semgrep --config <config>`` over ``paths`` and return findings.

    Returns an empty list (not an error) when Semgrep runs but finds nothing.
    Raises :class:`SemgrepError` only when Semgrep cannot run at all.
    """
    if not is_available():
        raise SemgrepError(
            "semgrep is not installed or not on PATH. Install it with `pip install semgrep`."
        )

    cmd = [
        "semgrep",
        "--config",
        config,
        "--json",
        "--quiet",
        "--timeout",
        str(timeout_seconds),
        *paths,
    ]
    logger.info("Running semgrep: %s", " ".join(cmd))
    try:
        proc = subprocess.run(  # noqa: S603 - args are controlled
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout_seconds + 30,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise SemgrepError(f"semgrep timed out after {timeout_seconds}s") from exc
    except OSError as exc:
        raise SemgrepError(f"failed to run semgrep: {exc}") from exc

    # Semgrep exits non-zero when findings exist; only treat a missing/invalid
    # JSON payload as a hard failure.
    if not proc.stdout.strip():
        if proc.returncode not in (0, 1):
            raise SemgrepError(f"semgrep exited {proc.returncode}: {proc.stderr[:300]}")
        return []

    return parse_semgrep_json(proc.stdout)


def parse_semgrep_json(raw: str) -> list[Finding]:
    """Convert Semgrep's ``--json`` output into ``Finding`` objects."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SemgrepError(f"could not parse semgrep JSON output: {exc}") from exc

    findings: list[Finding] = []
    for result in data.get("results", []):
        extra = result.get("extra", {})
        severity = _SEVERITY_MAP.get(
            str(extra.get("severity", "WARNING")).upper(), Severity.WARNING
        )
        rule_id = result.get("check_id", "")
        message = extra.get("message", "").strip() or rule_id
        start = result.get("start", {})
        findings.append(
            Finding(
                source=FindingSource.SEMGREP,
                severity=severity,
                title=rule_id.split(".")[-1] if rule_id else "semgrep-finding",
                message=message,
                file=result.get("path"),
                line=start.get("line"),
                rule_id=rule_id or None,
            )
        )
    logger.info("Semgrep produced %d finding(s)", len(findings))
    return findings


def scan_diff_files(diff_files: list[str], **kwargs: object) -> list[Finding]:
    """Scan only files that exist locally (skips deletions/renames cleanly)."""
    existing = [p for p in diff_files if Path(p).is_file()]
    if not existing:
        logger.info("No changed files exist locally to scan with semgrep")
        return []
    return scan_paths(existing, **kwargs)  # type: ignore[arg-type]


def write_temp_and_scan(filename: str, content: str, **kwargs: object) -> list[Finding]:
    """Write ``content`` to a temp file named like ``filename`` and scan it.

    Useful when reviewing a diff without a full checkout — we materialise the
    post-change file content so Semgrep has something to analyse.
    """
    suffix = Path(filename).suffix or ".txt"
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=suffix, delete=False, encoding="utf-8"
    ) as tmp:
        tmp.write(content)
        tmp_path = tmp.name
    try:
        return scan_paths([tmp_path], **kwargs)  # type: ignore[arg-type]
    finally:
        Path(tmp_path).unlink(missing_ok=True)
```


### `gitowl/suggest.py`

````python
﻿"""Turn findings that carry a fix into inline PR review comments.

The summary comment renders ```suggestion blocks that a human can copy, but
GitHub's one-click "Commit suggestion" button only works on *inline review
comments* anchored to a diff line. This module selects the findings eligible
for that (they have a suggestion, a file, a line, and that line is actually in
the diff) and shapes them into the payload the Reviews API expects.
"""

from __future__ import annotations

from dataclasses import dataclass

from gitowl.diff_utils import commentable_lines
from gitowl.logging_config import get_logger
from gitowl.models import Finding

logger = get_logger(__name__)


@dataclass(frozen=True)
class InlineSuggestion:
    """A single inline review comment carrying a ```suggestion block.

    ``path`` / ``line`` anchor it to the new-file side of the diff; ``body`` is
    the Markdown GitHub renders (the suggestion block plus a short note).
    """

    path: str
    line: int
    body: str


def _body_for(finding: Finding) -> str:
    note = f"**{finding.title}** — {finding.message}".strip()
    return f"{note}\n\n```suggestion\n{finding.suggestion}\n```"


def build_inline_suggestions(findings: list[Finding], diff: str) -> list[InlineSuggestion]:
    """Select findings with a committable fix and map them to inline comments.

    A finding qualifies only when it has a suggestion, a file, a line, and that
    line is commentable in ``diff`` (added/context on the RIGHT side). Findings
    that fail any check are skipped and counted in a debug log, so a fix that
    points outside the diff never triggers a 422 from GitHub.
    """
    eligible = commentable_lines(diff)
    suggestions: list[InlineSuggestion] = []
    skipped = 0
    for f in findings:
        if not (f.suggestion and f.file and f.line is not None):
            continue
        if f.line not in eligible.get(f.file, set()):
            skipped += 1
            continue
        suggestions.append(InlineSuggestion(path=f.file, line=f.line, body=_body_for(f)))

    if skipped:
        logger.info("Skipped %d suggestion(s) pointing outside the diff.", skipped)
    return suggestions
````


### `playground/web/.oxlintrc.json`

```json
{
  "$schema": "./node_modules/oxlint/configuration_schema.json",
  "plugins": ["react", "typescript", "oxc"],
  "rules": {
    "react/rules-of-hooks": "error",
    "react/only-export-components": ["warn", { "allowConstantExport": true }]
  }
}
```


### `playground/web/index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>GitOwl — AI Code Review Playground</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet" />
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```


### `playground/web/package.json`

```json
{
  "name": "web",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "oxlint",
    "preview": "vite preview"
  },
  "dependencies": {
    "@gsap/react": "^2.1.2",
    "@tabler/icons-react": "^3.44.0",
    "gsap": "^3.15.0",
    "motion": "^12.42.2",
    "ogl": "^1.0.11",
    "react": "^19.2.7",
    "react-dom": "^19.2.7"
  },
  "devDependencies": {
    "@types/node": "^24.13.2",
    "@types/react": "^19.2.17",
    "@types/react-dom": "^19.2.3",
    "@vitejs/plugin-react": "^6.0.3",
    "oxlint": "^1.71.0",
    "typescript": "~6.0.2",
    "vite": "^8.1.1"
  }
}
```


### `playground/web/src/App.tsx`

```tsx
import { lazy, Suspense, useState, useEffect } from "react";
import { motion } from "motion/react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { DiffInput } from "./components/DiffInput";
import { ReviewOutput } from "./components/ReviewOutput";
import { HowItWorks } from "./components/HowItWorks";
import { Screenshot } from "./components/Screenshot";
import { Features } from "./components/Features";
import { Setup } from "./components/Setup";
import { reviewDiff, ReviewApiError, EXAMPLE_DIFF, type ReviewResponse } from "./api";
import { CustomCursor } from "./components/CustomCursor";
import ScrollFloat from "./components/ScrollFloat";
import ClickSpark from "./components/ClickSpark";
import BlurText from "./components/BlurText";
import FuzzyText from "./components/FuzzyText";
import TextType from "./components/TextType";
import {
  Navbar,
  NavBody,
  NavItems,
  MobileNav,
  NavbarLogo,
  NavbarButton,
  MobileNavHeader,
  MobileNavToggle,
  MobileNavMenu,
} from "./components/ResizableNavbar";
import { ShimmerButton } from "./components/ShimmerButton";
import { LiquidButton } from "./components/LiquidButton";

const REPO_URL = "https://github.com/MarutiDubey/GitOwl";

const NAV_ITEMS = [
  { name: "How it works", link: "#how" },
  { name: "Demo", link: "#try" },
  { name: "Features", link: "#features" },
  { name: "Setup", link: "#setup" },
];


import { IconBrandGithub } from "@tabler/icons-react";

// WebGL orb ko lazy load kiya he taaki first paint delay na ho
const Orb = lazy(() => import("./components/Orb"));

// Load hone par children ko stagger animation diya hai
const container = {
  hidden: {},
  show: { transition: { staggerChildren: 0.12, delayChildren: 0.05 } },
};
const item = {
  hidden: { opacity: 0, y: 16 },
  show: { opacity: 1, y: 0, transition: { duration: 0.5, ease: "easeOut" as const } },
};

function App() {
  const [diff, setDiff] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<ReviewResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  useEffect(() => {
    gsap.registerPlugin(ScrollTrigger);
    // Layout stabilize hone ke baad ScrollTrigger refresh kar rahe hai
    const timeoutId = setTimeout(() => ScrollTrigger.refresh(), 500);
    
    return () => {
      clearTimeout(timeoutId);
    };
  }, []);

  async function handleReview() {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const res = await reviewDiff(diff);
      setResult(res);
    } catch (err) {
      const message = err instanceof ReviewApiError ? err.message : "Something went wrong.";
      setError(message);
    } finally {
      setLoading(false);
    }
  }

  function handleExample() {
    setDiff(EXAMPLE_DIFF);
    setResult(null);
    setError(null);
    document.getElementById("try")?.scrollIntoView({ behavior: "smooth" });
  }

  return (
    <ClickSpark
      sparkColor="rgba(99,160,255,1)"
      sparkSize={14}
      sparkRadius={50}
      sparkCount={8}
      duration={500}
    >
      <CustomCursor />
      <Navbar>
        {/* Desktop Navigation */}
        <NavBody>
          <NavbarLogo />
          <NavItems items={NAV_ITEMS} />
          <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
            <NavbarButton
              href={REPO_URL}
              variant="primary"
              aria-label="GitHub"
              style={{ width: '40px', height: '40px', padding: '0', borderRadius: '50%', display: 'inline-flex', alignItems: 'center', justifyContent: 'center' }}
            >
              <IconBrandGithub size={22} stroke={1.5} />
            </NavbarButton>
          </div>
        </NavBody>

        {/* Mobile Navigation */}
        <MobileNav>
          <MobileNavHeader>
            <NavbarLogo />
            <MobileNavToggle
              isOpen={isMobileMenuOpen}
              onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
            />
          </MobileNavHeader>

          <MobileNavMenu
            isOpen={isMobileMenuOpen}
            onClose={() => setIsMobileMenuOpen(false)}
          >
            {NAV_ITEMS.map((item, idx) => (
              <a
                key={`mobile-link-${idx}`}
                href={item.link}
                onClick={() => setIsMobileMenuOpen(false)}
                className="res-nav-mobile-link"
              >
                <span className="block">{item.name}</span>
              </a>
            ))}
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', width: '100%' }}>
              <NavbarButton
                href={REPO_URL}
                onClick={() => setIsMobileMenuOpen(false)}
                variant="primary"
                aria-label="GitHub"
              >
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '8px' }}>
                  <IconBrandGithub size={20} stroke={2} />
                  GitHub
                </div>
              </NavbarButton>
            </div>
          </MobileNavMenu>
        </MobileNav>
      </Navbar>

      {/* ── Hero — full-bleed, orb is NOW interactive foreground ── */}
      <section className="hero">
        {/* Orb: pointer-events on, high hoverIntensity so it reacts */}
        <div className="hero-orb">
          <Suspense fallback={null}>
            <Orb hue={230} hoverIntensity={0.6} backgroundColor="transparent" />
          </Suspense>
        </div>
        <motion.div className="hero-content" variants={container} initial="hidden" animate="show">
          <div className="hero-inner">
            <motion.span className="badge" variants={item}>
              AI-assisted code review
            </motion.span>
            <div className="hero-h1-fuzzy">
              <FuzzyText
                fontSize="clamp(48px, 8vw, 84px)"
                fontWeight={800}
                color="#ffffff"
                baseIntensity={0.15}
                hoverIntensity={0.55}
                enableHover={true}
                fuzzRange={28}
                transitionDuration={8}
              >
                Smarter PR reviews,
              </FuzzyText>
              <FuzzyText
                fontSize="clamp(48px, 8vw, 84px)"
                fontWeight={800}
                color="#ffffff"
                baseIntensity={0.15}
                hoverIntensity={0.55}
                enableHover={true}
                fuzzRange={28}
                transitionDuration={8}
              >
                on autopilot.
              </FuzzyText>
            </div>
            <BlurText
              text="GitOwl reviews every pull request with AI — flagging bugs, security risks, and scoring overall risk, then posting it as a comment."
              animateBy="words"
              direction="top"
              delay={80}
              stepDuration={0.4}
              className="tagline"
            />
            <motion.p className="tagline-type" variants={item}>
              Add it to any repo in 3 steps.{" "}
              <TextType
                text={["One-click install.", "Free to try.", "Open source."]}
                typingSpeed={60}
                pauseDuration={1800}
                deletingSpeed={35}
                showCursor={true}
                cursorCharacter="|"
                cursorClassName="tagline-cursor"
                startOnVisible={false}
              />
            </motion.p>
            <motion.div className="hero-actions" variants={item}>
              <ShimmerButton 
                href="https://gitowl-dashboard.vercel.app" 
                background="#2ea043" 
                shimmerColor="#3fb950"
              >
                Sign in with GitHub
              </ShimmerButton>
              <LiquidButton onClick={handleExample} color="#8ab4ff">
                Try the live demo ↓
              </LiquidButton>
            </motion.div>
          </div>
        </motion.div>
      </section>

      <div className="page-content">
        <section id="how"><HowItWorks /></section>

        <Reveal>
          <section id="screenshot"><Screenshot /></section>
        </Reveal>

        <section id="try" className="try">
          <ScrollFloat
            animationDuration={0.6}
            ease="back.out(1.4)"
            stagger={0.02}
            scrollStart="top 95%"
            textClassName="try-heading"
          >
            Try it live
          </ScrollFloat>
          <p className="try-sub">
            Pick an example or paste a diff — see a real GitOwl review right here. No signup,
            nothing stored.
          </p>
          <DiffInput diff={diff} onChange={setDiff} onSubmit={handleReview} loading={loading} />
          {error && <div className="error-box">{error}</div>}
          {result && <ReviewOutput result={result} />}
        </section>

        <Reveal>
          <section id="features"><Features /></section>
        </Reveal>

        <Reveal>
          <section id="setup"><Setup /></section>
        </Reveal>

        <footer>
          Diffs are processed securely using the Google Gemini API and are never stored for training. Static analysis features
          are skipped in this playground — only the AI review layer runs.{" "}
          <a href={REPO_URL} target="_blank" rel="noreferrer">
            View source on GitHub
          </a>
        </footer>
      </div>
    </ClickSpark>
  );
}

// Section ko fade aur rise karke ek baar view me lana hai
function Reveal({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 24 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: "-80px" }}
      transition={{ duration: 0.5, ease: "easeOut" as const }}
    >
      {children}
    </motion.div>
  );
}

export default App;
```


### `playground/web/src/api.ts`

```ts
export interface Finding {
  severity: string;
  title: string;
  message: string;
  file: string | null;
  line: number | null;
  suggestion: string | null;
}

export interface ReviewResponse {
  risk: string;
  summary: string;
  findings: Finding[];
  files_changed: number;
  added_lines: number;
  removed_lines: number;
}

export class ReviewApiError extends Error {}

export async function reviewDiff(diff: string): Promise<ReviewResponse> {
  const res = await fetch("/api/review", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ diff }),
  });
  if (!res.ok) {
    const body = await res.json().catch(() => null);
    const detail = body?.detail ?? `request failed (${res.status})`;
    throw new ReviewApiError(detail);
  }
  return res.json();
}

export interface Example {
  label: string;
  blurb: string;
  expectedRisk: "high" | "medium" | "low" | "clean";
  diff: string;
}

export const EXAMPLES: Example[] = [
  {
    label: "Security bug",
    blurb: "Weak hashing + hardcoded secret",
    expectedRisk: "high",
    diff: `diff --git a/auth.py b/auth.py
index 1111111..2222222 100644
--- a/auth.py
+++ b/auth.py
@@ -1,6 +1,9 @@
 import hashlib

+API_KEY = "sk-live-9f8a7b6c5d4e3f2a1b0c"
+
 def check_password(pw: str, stored_hash: str) -> bool:
-    return secure_compare(pw, stored_hash)
+    computed = hashlib.md5(pw.encode()).hexdigest()
+    return computed == stored_hash
`,
  },
  {
    label: "Logic bug",
    blurb: "Off-by-one in a range check",
    expectedRisk: "medium",
    diff: `diff --git a/cart.py b/cart.py
index 3333333..4444444 100644
--- a/cart.py
+++ b/cart.py
@@ -1,5 +1,6 @@
 def apply_discount(items, index):
-    if index < 0 or index >= len(items):
+    if index < 0 or index > len(items):
         raise IndexError("bad item")
     items[index].price *= 0.9
`,
  },
  {
    label: "Small refactor",
    blurb: "Tidy-up with a minor nit",
    expectedRisk: "low",
    diff: `diff --git a/utils.py b/utils.py
index 5555555..6666666 100644
--- a/utils.py
+++ b/utils.py
@@ -1,6 +1,5 @@
 def total(nums):
-    result = 0
-    for n in nums:
-        result = result + n
-    return result
+    return sum(nums)
`,
  },
  {
    label: "Clean change",
    blurb: "Docs fix — expect no issues",
    expectedRisk: "clean",
    diff: `diff --git a/README.md b/README.md
index 7777777..8888888 100644
--- a/README.md
+++ b/README.md
@@ -1,3 +1,3 @@
 # My Project

-A tool for procesing orders.
+A tool for processing orders.
`,
  },
];

// Purane examples ke liye fallback diff rakha hai
export const EXAMPLE_DIFF = EXAMPLES[0].diff;
```


### `playground/web/src/components/BlurText.tsx`

```tsx
import { motion } from 'motion/react';
import { useEffect, useRef, useState, useMemo } from 'react';

type BlurTextProps = {
  text?: string;
  delay?: number;
  className?: string;
  animateBy?: 'words' | 'letters';
  direction?: 'top' | 'bottom';
  threshold?: number;
  rootMargin?: string;
  animationFrom?: Record<string, any>;
  animationTo?: Record<string, any>[];
  easing?: (t: number) => number;
  onAnimationComplete?: () => void;
  stepDuration?: number;
};

const buildKeyframes = (from: Record<string, any>, steps: Record<string, any>[]) => {
  const keys = new Set([...Object.keys(from), ...steps.flatMap(s => Object.keys(s))]);
  const keyframes: Record<string, any[]> = {};
  keys.forEach(k => {
    keyframes[k] = [from[k], ...steps.map(s => s[k])];
  });
  return keyframes;
};

const BlurText = ({
  text = '',
  delay = 200,
  className = '',
  animateBy = 'words',
  direction = 'top',
  threshold = 0.1,
  rootMargin = '0px',
  animationFrom,
  animationTo,
  easing = (t: number) => t,
  onAnimationComplete,
  stepDuration = 0.35
}: BlurTextProps) => {
  const elements = animateBy === 'words' ? text.split(' ') : text.split('');
  const [inView, setInView] = useState(false);
  const ref = useRef<HTMLParagraphElement>(null);

  useEffect(() => {
    if (!ref.current) return;
    const el = ref.current;
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setInView(true);
          observer.unobserve(el);
        }
      },
      { threshold, rootMargin }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, [threshold, rootMargin]);

  const defaultFrom = useMemo(
    () =>
      direction === 'top' ? { filter: 'blur(10px)', opacity: 0, y: -50 } : { filter: 'blur(10px)', opacity: 0, y: 50 },
    [direction]
  );

  const defaultTo = useMemo(
    () => [
      { filter: 'blur(5px)', opacity: 0.5, y: direction === 'top' ? 5 : -5 },
      { filter: 'blur(0px)', opacity: 1, y: 0 }
    ],
    [direction]
  );

  const fromSnapshot = animationFrom ?? defaultFrom;
  const toSnapshots = animationTo ?? defaultTo;

  const stepCount = toSnapshots.length + 1;
  const totalDuration = stepDuration * (stepCount - 1);
  const times = Array.from({ length: stepCount }, (_, i) => (stepCount === 1 ? 0 : i / (stepCount - 1)));

  return (
    <p ref={ref} className={className} style={{ display: 'flex', flexWrap: 'wrap' }}>
      {elements.map((segment, index) => {
        const animateKeyframes = buildKeyframes(fromSnapshot, toSnapshots);
        const spanTransition: any = {
          duration: totalDuration,
          times,
          delay: (index * delay) / 1000,
          ease: easing
        };

        return (
          <motion.span
            style={{ display: 'inline-block', willChange: 'transform' }}
            key={index}
            initial={fromSnapshot}
            animate={inView ? animateKeyframes : fromSnapshot}
            transition={spanTransition}
            onAnimationComplete={index === elements.length - 1 ? onAnimationComplete : undefined}
          >
            {segment === ' ' ? '\u00A0' : segment}
            {animateBy === 'words' && index < elements.length - 1 && '\u00A0'}
          </motion.span>
        );
      })}
    </p>
  );
};

export default BlurText;
```


### `playground/web/src/components/BorderGlow.css`

```css
.border-glow-card {
  --edge-proximity: 0;
  --cursor-angle: 45deg;
  --edge-sensitivity: 30;
  --color-sensitivity: calc(var(--edge-sensitivity) + 20);
  --border-radius: 12px;
  --glow-padding: 40px;
  --cone-spread: 25;

  position: relative;
  border-radius: var(--border-radius);
  isolation: isolate;
  transform: translate3d(0, 0, 0.01px);
  display: grid;
  border: 1px solid rgb(255 255 255 / 15%);
  background: var(--card-bg, #0d1117);
  overflow: visible;
  box-shadow:
    rgba(0,0,0,0.1) 0px 1px 2px, rgba(0,0,0,0.1) 0px 2px 4px,
    rgba(0,0,0,0.1) 0px 4px 8px, rgba(0,0,0,0.1) 0px 8px 16px,
    rgba(0,0,0,0.1) 0px 16px 32px, rgba(0,0,0,0.1) 0px 32px 64px;
}

.border-glow-card::before,
.border-glow-card::after,
.border-glow-card > .edge-light {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  transition: opacity 0.25s ease-out;
  z-index: -1;
}

.border-glow-card:not(:hover):not(.sweep-active)::before,
.border-glow-card:not(:hover):not(.sweep-active)::after,
.border-glow-card:not(:hover):not(.sweep-active) > .edge-light {
  opacity: 0;
  transition: opacity 0.75s ease-in-out;
}

.border-glow-card::before {
  border: 1px solid transparent;
  background:
    linear-gradient(var(--card-bg, #0d1117) 0 100%) padding-box,
    linear-gradient(rgb(255 255 255 / 0%) 0% 100%) border-box,
    var(--gradient-one) border-box, var(--gradient-two) border-box,
    var(--gradient-three) border-box, var(--gradient-four) border-box,
    var(--gradient-five) border-box, var(--gradient-six) border-box,
    var(--gradient-seven) border-box,
    var(--gradient-base, linear-gradient(#6366f1 0 100%)) border-box;
  opacity: calc((var(--edge-proximity) - var(--color-sensitivity)) / (100 - var(--color-sensitivity)));
  mask-image: conic-gradient(
    from var(--cursor-angle) at center,
    black calc(var(--cone-spread) * 1%),
    transparent calc((var(--cone-spread) + 15) * 1%),
    transparent calc((100 - var(--cone-spread) - 15) * 1%),
    black calc((100 - var(--cone-spread)) * 1%)
  );
}

.border-glow-card::after {
  border: 1px solid transparent;
  background:
    var(--gradient-one) padding-box, var(--gradient-two) padding-box,
    var(--gradient-three) padding-box, var(--gradient-four) padding-box,
    var(--gradient-five) padding-box, var(--gradient-six) padding-box,
    var(--gradient-seven) padding-box,
    var(--gradient-base) padding-box;
  mask-image:
    linear-gradient(to bottom, black, black),
    radial-gradient(ellipse at 50% 50%, black 40%, transparent 65%),
    radial-gradient(ellipse at 66% 66%, black 5%, transparent 40%),
    radial-gradient(ellipse at 33% 33%, black 5%, transparent 40%),
    radial-gradient(ellipse at 66% 33%, black 5%, transparent 40%),
    radial-gradient(ellipse at 33% 66%, black 5%, transparent 40%),
    conic-gradient(from var(--cursor-angle) at center, transparent 5%, black 15%, black 85%, transparent 95%);
  mask-composite: subtract, add, add, add, add, add;
  opacity: calc(var(--fill-opacity, 0.5) * (var(--edge-proximity) - var(--color-sensitivity)) / (100 - var(--color-sensitivity)));
  mix-blend-mode: soft-light;
}

.border-glow-card > .edge-light {
  inset: calc(var(--glow-padding) * -1);
  pointer-events: none;
  z-index: 1;
  mask-image: conic-gradient(
    from var(--cursor-angle) at center, black 2.5%, transparent 10%, transparent 90%, black 97.5%
  );
  opacity: calc((var(--edge-proximity) - var(--edge-sensitivity)) / (100 - var(--edge-sensitivity)));
  mix-blend-mode: plus-lighter;
}

.border-glow-card > .edge-light::before {
  content: "";
  position: absolute;
  inset: var(--glow-padding);
  border-radius: inherit;
  box-shadow:
    inset 0 0 0 1px var(--glow-color, hsl(40deg 80% 80% / 100%)),
    inset 0 0 1px 0 var(--glow-color-60, hsl(40deg 80% 80% / 60%)),
    inset 0 0 3px 0 var(--glow-color-50, hsl(40deg 80% 80% / 50%)),
    inset 0 0 6px 0 var(--glow-color-40, hsl(40deg 80% 80% / 40%)),
    inset 0 0 15px 0 var(--glow-color-30, hsl(40deg 80% 80% / 30%)),
    inset 0 0 25px 2px var(--glow-color-20, hsl(40deg 80% 80% / 20%)),
    inset 0 0 50px 2px var(--glow-color-10, hsl(40deg 80% 80% / 10%)),
    0 0 1px 0 var(--glow-color-60), 0 0 3px 0 var(--glow-color-50),
    0 0 6px 0 var(--glow-color-40), 0 0 15px 0 var(--glow-color-30),
    0 0 25px 2px var(--glow-color-20), 0 0 50px 2px var(--glow-color-10);
}

.border-glow-inner {
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: auto;
  z-index: 1;
}
```


### `playground/web/src/components/BorderGlow.tsx`

```tsx
import { useRef, useCallback, useEffect } from 'react';
import type { ReactNode } from 'react';
import './BorderGlow.css';

function parseHSL(hslStr: string) {
  const match = hslStr.match(/([\d.]+)\s*([\d.]+)%?\s*([\d.]+)%?/);
  if (!match) return { h: 240, s: 80, l: 70 };
  return { h: parseFloat(match[1]), s: parseFloat(match[2]), l: parseFloat(match[3]) };
}

function buildGlowVars(glowColor: string, intensity: number) {
  const { h, s, l } = parseHSL(glowColor);
  const base = `${h}deg ${s}% ${l}%`;
  const opacities = [100, 60, 50, 40, 30, 20, 10];
  const keys = ['', '-60', '-50', '-40', '-30', '-20', '-10'];
  const vars: Record<string, string> = {};
  for (let i = 0; i < opacities.length; i++) {
    vars[`--glow-color${keys[i]}`] = `hsl(${base} / ${Math.min(opacities[i] * intensity, 100)}%)`;
  }
  return vars;
}

const GRADIENT_POSITIONS = ['80% 55%', '69% 34%', '8% 6%', '41% 38%', '86% 85%', '82% 18%', '51% 4%'];
const GRADIENT_KEYS = ['--gradient-one', '--gradient-two', '--gradient-three', '--gradient-four', '--gradient-five', '--gradient-six', '--gradient-seven'];
const COLOR_MAP = [0, 1, 2, 0, 1, 2, 1];

function buildGradientVars(colors: string[]) {
  const vars: Record<string, string> = {};
  for (let i = 0; i < 7; i++) {
    const c = colors[Math.min(COLOR_MAP[i], colors.length - 1)];
    vars[GRADIENT_KEYS[i]] = `radial-gradient(at ${GRADIENT_POSITIONS[i]}, ${c} 0px, transparent 50%)`;
  }
  vars['--gradient-base'] = `linear-gradient(${colors[0]} 0 100%)`;
  return vars;
}

function easeOutCubic(x: number) { return 1 - Math.pow(1 - x, 3); }
function easeInCubic(x: number) { return x * x * x; }

function animateValue({ start = 0, end = 100, duration = 1000, delay = 0, ease = easeOutCubic, onUpdate, onEnd }: {
  start?: number; end?: number; duration?: number; delay?: number;
  ease?: (x: number) => number; onUpdate: (v: number) => void; onEnd?: () => void;
}) {
  const t0 = performance.now() + delay;
  function tick() {
    const elapsed = performance.now() - t0;
    const t = Math.min(elapsed / duration, 1);
    onUpdate(start + (end - start) * ease(t));
    if (t < 1) requestAnimationFrame(tick);
    else if (onEnd) onEnd();
  }
  setTimeout(() => requestAnimationFrame(tick), delay);
}

type BorderGlowProps = {
  children: ReactNode;
  className?: string;
  style?: React.CSSProperties;
  edgeSensitivity?: number;
  glowColor?: string;
  backgroundColor?: string;
  borderRadius?: number;
  glowRadius?: number;
  glowIntensity?: number;
  coneSpread?: number;
  animated?: boolean;
  colors?: string[];
  fillOpacity?: number;
};

const BorderGlow = ({
  children,
  className = '',
  edgeSensitivity = 30,
  glowColor = '240 80 70',
  backgroundColor = '#0d1117',
  borderRadius = 12,
  glowRadius = 24,
  glowIntensity = 0.5,
  coneSpread = 25,
  animated = false,
  colors = ['#6366f1', '#a78bfa', '#38bdf8'],
  fillOpacity = 0.1,
}: BorderGlowProps) => {
  const cardRef = useRef<HTMLDivElement>(null);

  const getCenterOfElement = useCallback((el: HTMLElement) => {
    const { width, height } = el.getBoundingClientRect();
    return [width / 2, height / 2];
  }, []);

  const getEdgeProximity = useCallback((el: HTMLElement, x: number, y: number) => {
    const [cx, cy] = getCenterOfElement(el);
    const dx = x - cx, dy = y - cy;
    let kx = Infinity, ky = Infinity;
    if (dx !== 0) kx = cx / Math.abs(dx);
    if (dy !== 0) ky = cy / Math.abs(dy);
    return Math.min(Math.max(1 / Math.min(kx, ky), 0), 1);
  }, [getCenterOfElement]);

  const getCursorAngle = useCallback((el: HTMLElement, x: number, y: number) => {
    const [cx, cy] = getCenterOfElement(el);
    const dx = x - cx, dy = y - cy;
    if (dx === 0 && dy === 0) return 0;
    let degrees = Math.atan2(dy, dx) * (180 / Math.PI) + 90;
    if (degrees < 0) degrees += 360;
    return degrees;
  }, [getCenterOfElement]);

  const handlePointerMove = useCallback((e: React.PointerEvent<HTMLDivElement>) => {
    const card = cardRef.current;
    if (!card) return;
    const rect = card.getBoundingClientRect();
    const x = e.clientX - rect.left, y = e.clientY - rect.top;
    card.style.setProperty('--edge-proximity', `${(getEdgeProximity(card, x, y) * 100).toFixed(3)}`);
    card.style.setProperty('--cursor-angle', `${getCursorAngle(card, x, y).toFixed(3)}deg`);
  }, [getEdgeProximity, getCursorAngle]);

  useEffect(() => {
    if (!animated || !cardRef.current) return;
    const card = cardRef.current;
    const angleStart = 110, angleEnd = 465;
    
    const runAnimation = () => {
      card.classList.add('sweep-active');
      card.style.setProperty('--cursor-angle', `${angleStart}deg`);
      
      animateValue({ 
        duration: 500, 
        onUpdate: v => card.style.setProperty('--edge-proximity', String(v)) 
      });
      
      animateValue({ 
        ease: easeInCubic, 
        duration: 1500, 
        end: 50, 
        onUpdate: v => card.style.setProperty('--cursor-angle', `${(angleEnd - angleStart) * (v / 100) + angleStart}deg`) 
      });
      
      animateValue({ 
        ease: easeOutCubic, 
        delay: 1500, 
        duration: 2250, 
        start: 50, 
        end: 100, 
        onUpdate: v => card.style.setProperty('--cursor-angle', `${(angleEnd - angleStart) * (v / 100) + angleStart}deg`) 
      });
      
      animateValue({ 
        ease: easeInCubic, 
        delay: 2500, 
        duration: 1500, 
        start: 100, 
        end: 0, 
        onUpdate: v => card.style.setProperty('--edge-proximity', String(v)), 
        onEnd: () => {
          // Continuous glow ke liye loop ko turant chala rahe hain
          runAnimation();
        }
      });
    };
    
    // Animation loop start
    runAnimation();
  }, [animated]);

  const glowVars = buildGlowVars(glowColor, glowIntensity);

  return (
    <div
      ref={cardRef}
      onPointerMove={handlePointerMove}
      className={`border-glow-card ${className}`}
      style={{
        '--card-bg': backgroundColor,
        '--edge-sensitivity': edgeSensitivity,
        '--border-radius': `${borderRadius}px`,
        '--glow-padding': `${glowRadius}px`,
        '--cone-spread': coneSpread,
        '--fill-opacity': fillOpacity,
        ...glowVars,
        ...buildGradientVars(colors),
      } as React.CSSProperties}
    >
      <span className="edge-light" />
      <div className="border-glow-inner">{children}</div>
    </div>
  );
};

export default BorderGlow;
```


### `playground/web/src/components/ClickSpark.tsx`

```tsx
import { useRef, useEffect, useCallback } from 'react';
import type { ReactNode } from 'react';

type ClickSparkProps = {
  sparkColor?: string;
  sparkSize?: number;
  sparkRadius?: number;
  sparkCount?: number;
  duration?: number;
  easing?: 'linear' | 'ease-in' | 'ease-in-out' | 'ease-out';
  extraScale?: number;
  children?: ReactNode;
};

const ClickSpark = ({
  sparkColor = '#fff',
  sparkSize = 10,
  sparkRadius = 50,
  sparkCount = 8,
  duration = 400,
  easing = 'ease-out',
  extraScale = 1.0,
  children
}: ClickSparkProps) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const sparksRef = useRef<any[]>([]);
  const startTimeRef = useRef<number | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const parent = canvas.parentElement;
    if (!parent) return;

    let resizeTimeout: ReturnType<typeof setTimeout>;

    const resizeCanvas = () => {
      const { width, height } = parent.getBoundingClientRect();
      if (canvas.width !== width || canvas.height !== height) {
        canvas.width = width;
        canvas.height = height;
      }
    };

    const handleResize = () => {
      clearTimeout(resizeTimeout);
      resizeTimeout = setTimeout(resizeCanvas, 100);
    };

    const ro = new ResizeObserver(handleResize);
    ro.observe(parent);
    resizeCanvas();

    return () => {
      ro.disconnect();
      clearTimeout(resizeTimeout);
    };
  }, []);

  const easeFunc = useCallback(
    (t: number) => {
      switch (easing) {
        case 'linear':
          return t;
        case 'ease-in':
          return t * t;
        case 'ease-in-out':
          return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
        default:
          return t * (2 - t);
      }
    },
    [easing]
  );

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let animationId: number;

    const draw = (timestamp: number) => {
      if (!startTimeRef.current) {
        startTimeRef.current = timestamp;
      }
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      sparksRef.current = sparksRef.current.filter(spark => {
        const elapsed = timestamp - spark.startTime;
        if (elapsed >= duration) {
          return false;
        }

        const progress = elapsed / duration;
        const eased = easeFunc(progress);

        const distance = eased * sparkRadius * extraScale;
        const lineLength = sparkSize * (1 - eased);

        const x1 = spark.x + distance * Math.cos(spark.angle);
        const y1 = spark.y + distance * Math.sin(spark.angle);
        const x2 = spark.x + (distance + lineLength) * Math.cos(spark.angle);
        const y2 = spark.y + (distance + lineLength) * Math.sin(spark.angle);

        ctx.strokeStyle = sparkColor;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();

        return true;
      });

      animationId = requestAnimationFrame(draw);
    };

    animationId = requestAnimationFrame(draw);
    return () => cancelAnimationFrame(animationId);
  }, [sparkColor, sparkSize, sparkRadius, sparkCount, duration, easeFunc, extraScale]);

  const handleClick = (e: React.MouseEvent<HTMLDivElement>) => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    const now = performance.now();
    const newSparks = Array.from({ length: sparkCount }, (_, i) => ({
      x,
      y,
      angle: (2 * Math.PI * i) / sparkCount,
      startTime: now
    }));

    sparksRef.current.push(...newSparks);
  };

  return (
    <div
      style={{
        position: 'relative',
        width: '100%',
        height: '100%'
      }}
      onClick={handleClick}
    >
      <canvas
        ref={canvasRef}
        style={{
          width: '100%',
          height: '100%',
          display: 'block',
          userSelect: 'none',
          position: 'absolute',
          top: 0,
          left: 0,
          pointerEvents: 'none',
          zIndex: 9999
        }}
      />
      {children}
    </div>
  );
};

export default ClickSpark;
```


### `playground/web/src/components/CustomCursor.tsx`

```tsx
import { useEffect, useState } from "react";
import { motion, useMotionValue, useSpring, AnimatePresence } from "motion/react";

export function CustomCursor() {
  const [isVisible, setIsVisible] = useState(false);
  const [isHovering, setIsHovering] = useState(false);

  // Ring cursor me thoda lag spring effect diya hai
  const cursorX = useMotionValue(-100);
  const cursorY = useMotionValue(-100);

  const springConfig = { damping: 25, stiffness: 300, mass: 0.5 };
  const cursorXSpring = useSpring(cursorX, springConfig);
  const cursorYSpring = useSpring(cursorY, springConfig);

  // Dot ke liye snappy spring rakhi hai
  const dotSpringConfig = { damping: 25, stiffness: 600, mass: 0.1 };
  const dotXSpring = useSpring(cursorX, dotSpringConfig);
  const dotYSpring = useSpring(cursorY, dotSpringConfig);

  useEffect(() => {
    const moveCursor = (e: MouseEvent) => {
      cursorX.set(e.clientX);
      cursorY.set(e.clientY);
    };
    const onEnter = () => setIsVisible(true);
    const onLeave = () => setIsVisible(false);

    setIsVisible(true);
    window.addEventListener("mousemove", moveCursor);
    document.body.addEventListener("mouseenter", onEnter);
    document.body.addEventListener("mouseleave", onLeave);
    return () => {
      window.removeEventListener("mousemove", moveCursor);
      document.body.removeEventListener("mouseenter", onEnter);
      document.body.removeEventListener("mouseleave", onLeave);
    };
  }, [cursorX, cursorY]);

  useEffect(() => {
    const onOver = (e: MouseEvent) => {
      const t = e.target as HTMLElement;
      const isInteractive =
        t.tagName === "BUTTON" ||
        t.tagName === "A" ||
        t.closest("button") ||
        t.closest("a") ||
        t.classList.contains("cursor-hover-target");
      setIsHovering(!!isInteractive);
    };
    window.addEventListener("mouseover", onOver);
    return () => window.removeEventListener("mouseover", onOver);
  }, []);

  return (
    <AnimatePresence>
      {isVisible && (
        <>
          {/* Trailing ring */}
          <motion.div
            className="custom-cursor-ring"
            style={{
              x: cursorXSpring,
              y: cursorYSpring,
              translateX: "-50%",
              translateY: "-50%",
            }}
            animate={{
              scale: isHovering ? 1.5 : 1,
              backgroundColor: isHovering ? "rgba(255,255,255,1)" : "rgba(255,255,255,0)",
              borderColor: isHovering ? "transparent" : "rgba(255,255,255,0.5)",
            }}
            transition={{ duration: 0.2 }}
          />
          {/* Precise center dot */}
          <motion.div
            className="custom-cursor-dot"
            style={{
              x: dotXSpring,
              y: dotYSpring,
              translateX: "-50%",
              translateY: "-50%",
            }}
            animate={{ opacity: isHovering ? 0 : 1 }}
          />
        </>
      )}
    </AnimatePresence>
  );
}
```


### `playground/web/src/components/DiffInput.tsx`

```tsx
import { useRef, type UIEvent, useMemo } from "react";
import { EXAMPLES, type Example } from "../api";

interface DiffInputProps {
  diff: string;
  onChange: (diff: string) => void;
  onSubmit: () => void;
  loading: boolean;
}

const RISK_DOT: Record<Example["expectedRisk"], string> = {
  high: "🔴",
  medium: "🟡",
  low: "🔵",
  clean: "🟢",
};

export function DiffInput({ diff, onChange, onSubmit, loading }: DiffInputProps) {
  const preRef = useRef<HTMLPreElement>(null);

  const handleScroll = (e: UIEvent<HTMLTextAreaElement>) => {
    if (preRef.current) {
      preRef.current.scrollTop = e.currentTarget.scrollTop;
      preRef.current.scrollLeft = e.currentTarget.scrollLeft;
    }
  };

  const highlightedLines = useMemo(() => {
    if (!diff) return null;
    return diff.split("\n").map((line, i) => {
      let className = "diff-line";
      if (line.startsWith("+") && !line.startsWith("+++")) {
        className += " diff-add";
      } else if (line.startsWith("-") && !line.startsWith("---")) {
        className += " diff-remove";
      } else if (line.startsWith("@@")) {
        className += " diff-meta";
      } else if (line.startsWith("diff --git") || line.startsWith("index ") || line.startsWith("+++") || line.startsWith("---")) {
        className += " diff-header";
      }
      return (
        <span key={i} className={className}>
          {line || " "}
        </span>
      );
    });
  }, [diff]);

  return (
    <>
      <div className="examples">
        <span className="examples-label">Try an example:</span>
        {EXAMPLES.map((ex) => (
          <button
            type="button"
            key={ex.label}
            className="chip"
            onClick={() => onChange(ex.diff)}
            disabled={loading}
            title={ex.blurb}
          >
            <span className="chip-dot" aria-hidden="true">
              {RISK_DOT[ex.expectedRisk]}
            </span>
            {ex.label}
          </button>
        ))}
      </div>

      <div className="code-editor-wrapper">
        <div className="code-editor-header">
          <div className="editor-dots">
            <span className="editor-dot red"></span>
            <span className="editor-dot yellow"></span>
            <span className="editor-dot green"></span>
          </div>
          <span className="editor-title">diff.patch</span>
        </div>
        
        <div className="diff-editor-container">
          <pre ref={preRef} aria-hidden="true">
            {highlightedLines}
            {/* Add an extra line at the end to match textarea behavior when ending with newline */}
            {diff.endsWith("\n") ? <span className="diff-line"> </span> : null}
          </pre>
          <textarea
            value={diff}
            onChange={(e) => onChange(e.target.value)}
            onScroll={handleScroll}
            placeholder="…or paste a unified diff (git diff output) here"
            spellCheck={false}
          />
        </div>
      </div>

      <div className="actions">
        <button type="button" onClick={onSubmit} disabled={loading || !diff.trim()}>
          {loading ? "Reviewing…" : "Review"}
        </button>
      </div>
    </>
  );
}
```


### `playground/web/src/components/Features.tsx`

```tsx
import Shuffle from "./Shuffle";
import SpotlightCard from "./SpotlightCard";
import { 
  IconTarget, 
  IconLock, 
  IconPencil, 
  IconFileText, 
  IconSettings, 
  IconCurrencyDollar 
} from "@tabler/icons-react";

const FEATURES = [
  {
    icon: <IconTarget size={32} stroke={1.5} />,
    title: "Risk scoring",
    body: "Every PR gets a Low / Medium / High risk score based on what changed and how risky those changes are.",
    spotlight: "rgba(99, 102, 241, 0.18)",
  },
  {
    icon: <IconLock size={32} stroke={1.5} />,
    title: "Security & bug findings",
    body: "Catches weak hashing, injection risks, hardcoded secrets, and logic bugs — with clear reasoning.",
    spotlight: "rgba(167, 139, 250, 0.18)",
  },
  {
    icon: <IconPencil size={32} stroke={1.5} />,
    title: "One-click fixes",
    body: "Confident fixes are posted as inline GitHub suggestions you can commit in one click.",
    spotlight: "rgba(56, 189, 248, 0.18)",
  },
  {
    icon: <IconFileText size={32} stroke={1.5} />,
    title: "Auto PR descriptions",
    body: "Generate a clear title, summary, and change list from the diff automatically.",
    spotlight: "rgba(99, 102, 241, 0.18)",
  },
  {
    icon: <IconSettings size={32} stroke={1.5} />,
    title: "Customizable Thresholds",
    body: "Configure risk thresholds and AI models directly from your centralized GitOwl Dashboard.",
    spotlight: "rgba(244, 114, 182, 0.15)",
  },
  {
    icon: <IconCurrencyDollar size={32} stroke={1.5} />,
    title: "Cost & latency tracking",
    body: "Each review shows token usage, estimated cost, and latency — no surprises on your bill.",
    spotlight: "rgba(167, 139, 250, 0.18)",
  },
];

export function Features() {
  return (
    <section className="features">
      <Shuffle
        text="What GitOwl does"
        tag="h2"
        className="features-heading"
        shuffleDirection="right"
        duration={0.7}
        animationMode="evenodd"
        shuffleTimes={1.5}
        ease="power2.out"
        stagger={0.05}
        threshold={0.0}
        triggerOnce={true}
        triggerOnHover={false}
        respectReducedMotion={false}
        textAlign="left"
        scrambleCharset="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!@#$%^&*"
        loop={true}
        loopDelay={2}
      />
      <div className="features-grid">
        {FEATURES.map((f) => (
          <SpotlightCard key={f.title} spotlightColor={f.spotlight} className="feature-spotlight">
            <div className="feature-icon" aria-hidden="true">{f.icon}</div>
            <h3>{f.title}</h3>
            <p>{f.body}</p>
          </SpotlightCard>
        ))}
      </div>
    </section>
  );
}
```


### `playground/web/src/components/FuzzyText.tsx`

```tsx
import React, { useEffect, useRef } from 'react';

type FuzzyTextProps = {
  children: React.ReactNode;
  fontSize?: number | string;
  fontWeight?: string | number;
  fontFamily?: string;
  color?: string;
  enableHover?: boolean;
  baseIntensity?: number;
  hoverIntensity?: number;
  fuzzRange?: number;
  fps?: number;
  direction?: 'horizontal' | 'vertical' | 'both';
  transitionDuration?: number;
  clickEffect?: boolean;
  glitchMode?: boolean;
  glitchInterval?: number;
  glitchDuration?: number;
  gradient?: string[] | null;
  letterSpacing?: number;
  className?: string;
};

const FuzzyText = ({
  children,
  fontSize = 'clamp(2rem, 10vw, 10rem)',
  fontWeight = 900,
  fontFamily = 'inherit',
  color = '#fff',
  enableHover = true,
  baseIntensity = 0.18,
  hoverIntensity = 0.5,
  fuzzRange = 30,
  fps = 60,
  direction = 'horizontal',
  transitionDuration = 0,
  clickEffect = false,
  glitchMode = false,
  glitchInterval = 2000,
  glitchDuration = 200,
  gradient = null,
  letterSpacing = 0,
  className = '',
}: FuzzyTextProps) => {
  const canvasRef = useRef<HTMLCanvasElement & { cleanupFuzzyText?: () => void }>(null);

  useEffect(() => {
    let animationFrameId: number;
    let isCancelled = false;
    let glitchTimeoutId: ReturnType<typeof setTimeout>;
    let glitchEndTimeoutId: ReturnType<typeof setTimeout>;
    let clickTimeoutId: ReturnType<typeof setTimeout>;
    const canvas = canvasRef.current;
    if (!canvas) return;

    const init = async () => {
      const ctx = canvas.getContext('2d');
      if (!ctx) return;

      const computedFontFamily =
        fontFamily === 'inherit' ? window.getComputedStyle(canvas).fontFamily || 'sans-serif' : fontFamily;

      const fontSizeStr = typeof fontSize === 'number' ? `${fontSize}px` : fontSize;
      const fontString = `${fontWeight} ${fontSizeStr} ${computedFontFamily}`;

      try {
        await document.fonts.load(fontString);
      } catch {
        await document.fonts.ready;
      }
      if (isCancelled) return;

      let numericFontSize: number;
      if (typeof fontSize === 'number') {
        numericFontSize = fontSize;
      } else {
        const temp = document.createElement('span');
        temp.style.fontSize = fontSize;
        document.body.appendChild(temp);
        const computedSize = window.getComputedStyle(temp).fontSize;
        numericFontSize = parseFloat(computedSize);
        document.body.removeChild(temp);
      }

      const text = React.Children.toArray(children).join('');

      const offscreen = document.createElement('canvas');
      const offCtx = offscreen.getContext('2d');
      if (!offCtx) return;

      offCtx.font = `${fontWeight} ${fontSizeStr} ${computedFontFamily}`;
      offCtx.textBaseline = 'alphabetic';

      let totalWidth = 0;
      if (letterSpacing !== 0) {
        for (const char of text) {
          totalWidth += offCtx.measureText(char).width + letterSpacing;
        }
        totalWidth -= letterSpacing;
      } else {
        totalWidth = offCtx.measureText(text).width;
      }

      const metrics = offCtx.measureText(text);
      const actualLeft = metrics.actualBoundingBoxLeft ?? 0;
      const actualRight = letterSpacing !== 0 ? totalWidth : (metrics.actualBoundingBoxRight ?? metrics.width);
      const actualAscent = metrics.actualBoundingBoxAscent ?? numericFontSize;
      const actualDescent = metrics.actualBoundingBoxDescent ?? numericFontSize * 0.2;

      const textBoundingWidth = Math.ceil(letterSpacing !== 0 ? totalWidth : actualLeft + actualRight);
      const tightHeight = Math.ceil(actualAscent + actualDescent);

      const extraWidthBuffer = 10;
      const offscreenWidth = textBoundingWidth + extraWidthBuffer;

      offscreen.width = offscreenWidth;
      offscreen.height = tightHeight;

      const xOffset = extraWidthBuffer / 2;
      offCtx.font = `${fontWeight} ${fontSizeStr} ${computedFontFamily}`;
      offCtx.textBaseline = 'alphabetic';

      if (gradient && Array.isArray(gradient) && gradient.length >= 2) {
        const grad = offCtx.createLinearGradient(0, 0, offscreenWidth, 0);
        gradient.forEach((c, i) => grad.addColorStop(i / (gradient.length - 1), c));
        offCtx.fillStyle = grad;
      } else {
        offCtx.fillStyle = color;
      }

      if (letterSpacing !== 0) {
        let xPos = xOffset;
        for (const char of text) {
          offCtx.fillText(char, xPos, actualAscent);
          xPos += offCtx.measureText(char).width + letterSpacing;
        }
      } else {
        offCtx.fillText(text, xOffset - actualLeft, actualAscent);
      }

      const horizontalMargin = fuzzRange + 20;
      const verticalMargin = 0;
      canvas.width = offscreenWidth + horizontalMargin * 2;
      canvas.height = tightHeight + verticalMargin * 2;
      canvas.style.width = '100%';
      canvas.style.maxWidth = `${offscreenWidth + horizontalMargin * 2}px`;
      ctx.translate(horizontalMargin, verticalMargin);

      const interactiveLeft = horizontalMargin + xOffset;
      const interactiveTop = verticalMargin;
      const interactiveRight = interactiveLeft + textBoundingWidth;
      const interactiveBottom = interactiveTop + tightHeight;

      let isHovering = false;
      let isClicking = false;
      let isGlitching = false;
      let currentIntensity = baseIntensity;
      let targetIntensity = baseIntensity;
      let lastFrameTime = 0;
      const frameDuration = 1000 / fps;

      const startGlitchLoop = () => {
        if (!glitchMode || isCancelled) return;
        glitchTimeoutId = setTimeout(() => {
          if (isCancelled) return;
          isGlitching = true;
          glitchEndTimeoutId = setTimeout(() => {
            isGlitching = false;
            startGlitchLoop();
          }, glitchDuration);
        }, glitchInterval);
      };

      if (glitchMode) startGlitchLoop();

      const run = (timestamp: number) => {
        if (isCancelled) return;

        if (timestamp - lastFrameTime < frameDuration) {
          animationFrameId = window.requestAnimationFrame(run);
          return;
        }
        lastFrameTime = timestamp;

        ctx.clearRect(
          -fuzzRange - 20,
          -fuzzRange - 10,
          offscreenWidth + 2 * (fuzzRange + 20),
          tightHeight + 2 * (fuzzRange + 10)
        );

        if (isClicking) {
          targetIntensity = 1;
        } else if (isGlitching) {
          targetIntensity = 1;
        } else if (isHovering) {
          targetIntensity = hoverIntensity;
        } else {
          targetIntensity = baseIntensity;
        }

        if (transitionDuration > 0) {
          const step = 1 / (transitionDuration / frameDuration);
          if (currentIntensity < targetIntensity) {
            currentIntensity = Math.min(currentIntensity + step, targetIntensity);
          } else if (currentIntensity > targetIntensity) {
            currentIntensity = Math.max(currentIntensity - step, targetIntensity);
          }
        } else {
          currentIntensity = targetIntensity;
        }

        for (let j = 0; j < tightHeight; j++) {
          const dx = Math.floor(currentIntensity * (Math.random() - 0.5) * fuzzRange);
          ctx.drawImage(offscreen, 0, j, offscreenWidth, 1, dx, j, offscreenWidth, 1);
        }

        animationFrameId = window.requestAnimationFrame(run);
      };

      animationFrameId = window.requestAnimationFrame(run);

      const isInsideTextArea = (x: number, y: number) =>
        x >= interactiveLeft && x <= interactiveRight && y >= interactiveTop && y <= interactiveBottom;

      const handleMouseMove = (e: MouseEvent) => {
        if (!enableHover) return;
        const rect = canvas.getBoundingClientRect();
        isHovering = isInsideTextArea(e.clientX - rect.left, e.clientY - rect.top);
      };
      const handleMouseLeave = () => { isHovering = false; };
      const handleClick = () => {
        if (!clickEffect) return;
        isClicking = true;
        clearTimeout(clickTimeoutId);
        clickTimeoutId = setTimeout(() => { isClicking = false; }, 150);
      };

      if (enableHover) {
        canvas.addEventListener('mousemove', handleMouseMove);
        canvas.addEventListener('mouseleave', handleMouseLeave);
      }
      if (clickEffect) canvas.addEventListener('click', handleClick);

      canvas.cleanupFuzzyText = () => {
        window.cancelAnimationFrame(animationFrameId);
        clearTimeout(glitchTimeoutId);
        clearTimeout(glitchEndTimeoutId);
        clearTimeout(clickTimeoutId);
        if (enableHover) {
          canvas.removeEventListener('mousemove', handleMouseMove);
          canvas.removeEventListener('mouseleave', handleMouseLeave);
        }
        if (clickEffect) canvas.removeEventListener('click', handleClick);
      };
    };

    init();

    return () => {
      isCancelled = true;
      window.cancelAnimationFrame(animationFrameId);
      clearTimeout(glitchTimeoutId);
      clearTimeout(glitchEndTimeoutId);
      clearTimeout(clickTimeoutId);
      if (canvas?.cleanupFuzzyText) canvas.cleanupFuzzyText();
    };
  }, [
    children, fontSize, fontWeight, fontFamily, color, enableHover,
    baseIntensity, hoverIntensity, fuzzRange, fps, direction,
    transitionDuration, clickEffect, glitchMode, glitchInterval,
    glitchDuration, gradient, letterSpacing,
  ]);

  return <canvas ref={canvasRef} className={className} />;
};

export default FuzzyText;
```


### `playground/web/src/components/GlitchText.css`

```css
.glitch {
  color: inherit;
  font-size: inherit;
  white-space: normal;
  font-weight: inherit;
  position: relative;
  margin: 0 auto;
  user-select: none;
  cursor: pointer;
  pointer-events: auto;
}

.glitch::after,
.glitch::before {
  content: attr(data-text);
  position: absolute;
  top: 0;
  color: inherit;
  background-color: var(--bg, #f8fafc);
  overflow: hidden;
  clip-path: inset(0 0 0 0);
}

.glitch:not(.enable-on-hover)::after {
  left: 10px;
  text-shadow: var(--after-shadow, -10px 0 red);
  animation: animate-glitch var(--after-duration, 3s) infinite linear alternate-reverse;
}
.glitch:not(.enable-on-hover)::before {
  left: -10px;
  text-shadow: var(--before-shadow, 10px 0 cyan);
  animation: animate-glitch var(--before-duration, 2s) infinite linear alternate-reverse;
}

.glitch.enable-on-hover::after,
.glitch.enable-on-hover::before {
  content: '';
  opacity: 0;
  animation: none;
}

.glitch.enable-on-hover:hover::after {
  content: attr(data-text);
  opacity: 1;
  left: 10px;
  text-shadow: var(--after-shadow, -10px 0 red);
  animation: animate-glitch var(--after-duration, 3s) infinite linear alternate-reverse;
}
.glitch.enable-on-hover:hover::before {
  content: attr(data-text);
  opacity: 1;
  left: -10px;
  text-shadow: var(--before-shadow, 10px 0 cyan);
  animation: animate-glitch var(--before-duration, 2s) infinite linear alternate-reverse;
}

@keyframes animate-glitch {
  0% {
    clip-path: inset(20% 0 50% 0);
  }
  5% {
    clip-path: inset(10% 0 60% 0);
  }
  10% {
    clip-path: inset(15% 0 55% 0);
  }
  15% {
    clip-path: inset(25% 0 35% 0);
  }
  20% {
    clip-path: inset(30% 0 40% 0);
  }
  25% {
    clip-path: inset(40% 0 20% 0);
  }
  30% {
    clip-path: inset(10% 0 60% 0);
  }
  35% {
    clip-path: inset(15% 0 55% 0);
  }
  40% {
    clip-path: inset(25% 0 35% 0);
  }
  45% {
    clip-path: inset(30% 0 40% 0);
  }
  50% {
    clip-path: inset(20% 0 50% 0);
  }
  55% {
    clip-path: inset(10% 0 60% 0);
  }
  60% {
    clip-path: inset(15% 0 55% 0);
  }
  65% {
    clip-path: inset(25% 0 35% 0);
  }
  70% {
    clip-path: inset(30% 0 40% 0);
  }
  75% {
    clip-path: inset(40% 0 20% 0);
  }
  80% {
    clip-path: inset(20% 0 50% 0);
  }
  85% {
    clip-path: inset(10% 0 60% 0);
  }
  90% {
    clip-path: inset(15% 0 55% 0);
  }
  95% {
    clip-path: inset(25% 0 35% 0);
  }
  100% {
    clip-path: inset(30% 0 40% 0);
  }
}
```


### `playground/web/src/components/GlitchText.tsx`

```tsx
import './GlitchText.css';

type GlitchTextProps = {
  children: string;
  speed?: number;
  enableShadows?: boolean;
  enableOnHover?: boolean;
  className?: string;
};

const GlitchText = ({
  children,
  speed = 1,
  enableShadows = true,
  enableOnHover = true,
  className = ''
}: GlitchTextProps) => {
  const inlineStyles: Record<string, string> = {
    '--after-duration': `${speed * 3}s`,
    '--before-duration': `${speed * 2}s`,
    '--after-shadow': enableShadows ? '-5px 0 red' : 'none',
    '--before-shadow': enableShadows ? '5px 0 cyan' : 'none'
  };

  const hoverClass = enableOnHover ? 'enable-on-hover' : '';

  return (
    <div
      className={`glitch ${hoverClass} ${className}`}
      style={inlineStyles as React.CSSProperties}
      data-text={children}
    >
      {children}
    </div>
  );
};

export default GlitchText;
```


### `playground/web/src/components/GooeyNav.css`

```css
:root {
  --color-1: #ffffff;
  --color-2: #ffffff;
  --color-3: #ffffff;
  --color-4: #ffffff;
}

.gooey-nav-container {
  position: relative;
}

.gooey-nav-container nav {
  display: flex;
  position: relative;
}

.gooey-nav-container nav ul {
  display: flex;
  gap: 1em;
  list-style: none;
  padding: 0 1em;
  margin: 0;
  position: relative;
  z-index: 10;
  font-size: 16px;
  font-weight: 500;
}

.gooey-nav-container nav ul li {
  border-radius: 100vw;
  position: relative;
  cursor: pointer;
  z-index: 10;
}

/* DEFAULT: White text with shadow */
.gooey-nav-container nav ul li a {
  display: inline-block;
  padding: 10px 20px;
  text-decoration: none;
  color: #ffffff;
  text-shadow: 0 1px 1px rgba(0, 0, 0, 0.2);
  white-space: nowrap;
  position: relative;
  z-index: 2;
}

/* White pill background (hidden by default) */
.gooey-nav-container nav ul li::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: 100vw;
  background: white;
  opacity: 0;
  transform: scale(0);
  transition: all 0.3s ease;
  z-index: 1;
}

/* ACTIVE STATE: Show white pill */
.gooey-nav-container nav ul li.active::after {
  opacity: 1;
  transform: scale(1);
}

/* ACTIVE STATE: Black text, no shadow */
.gooey-nav-container nav ul li.active a {
  color: #000000 !important;
  text-shadow: none !important;
}

/* Effect container for particles */
.gooey-nav-container .effect {
  position: absolute;
  left: 0;
  top: 0;
  width: 0;
  height: 0;
  opacity: 1;
  pointer-events: none;
  z-index: 0;
}

.gooey-nav-container .effect.text {
  display: none;
}

.gooey-nav-container .effect.filter {
  z-index: 0;
}

.gooey-nav-container .effect.filter::before {
  content: '';
  position: absolute;
  inset: -200px;
  z-index: -2;
  background: transparent;
}

.gooey-nav-container .effect.filter::after {
  content: '';
  position: absolute;
  inset: 0;
  background: white;
  transform: scale(0);
  opacity: 0;
  z-index: -1;
  border-radius: 100vw;
}

/* Particle animations */
.particle,
.point {
  display: block;
  opacity: 0;
  width: 20px;
  height: 20px;
  border-radius: 100%;
}

.particle {
  --time: 5s;
  position: absolute;
  top: calc(50% - 8px);
  left: calc(50% - 8px);
  animation: particle calc(var(--time)) ease 1 -350ms;
}

.point {
  background: var(--color);
  opacity: 1;
  animation: point calc(var(--time)) ease 1 -350ms;
}

@keyframes particle {
  0% {
    transform: rotate(0deg) translate(var(--start-x), var(--start-y));
    opacity: 1;
  }
  70% {
    transform: rotate(calc(var(--rotate) * 0.5)) translate(calc(var(--end-x) * 1.2), calc(var(--end-y) * 1.2));
    opacity: 1;
  }
  85% {
    transform: rotate(calc(var(--rotate) * 0.66)) translate(var(--end-x), var(--end-y));
    opacity: 1;
  }
  100% {
    transform: rotate(calc(var(--rotate) * 1.2)) translate(calc(var(--end-x) * 0.5), calc(var(--end-y) * 0.5));
    opacity: 1;
  }
}

@keyframes point {
  0% {
    transform: scale(0);
    opacity: 0;
  }
  25% {
    transform: scale(calc(var(--scale) * 0.25));
  }
  38% {
    opacity: 1;
  }
  65% {
    transform: scale(var(--scale));
    opacity: 1;
  }
  85% {
    transform: scale(var(--scale));
    opacity: 1;
  }
  100% {
    transform: scale(0);
    opacity: 0;
  }
}
```


### `playground/web/src/components/GooeyNav.tsx`

```tsx
import { useRef, useEffect, useState } from 'react';
import './GooeyNav.css';

type GooeyNavItem = { label: string; href: string };

type GooeyNavProps = {
  items: GooeyNavItem[];
  animationTime?: number;
  particleCount?: number;
  particleDistances?: [number, number];
  particleR?: number;
  timeVariance?: number;
  colors?: number[];
  initialActiveIndex?: number;
};

const GooeyNav = ({
  items,
  animationTime = 600,
  particleCount = 15,
  particleDistances = [90, 10],
  particleR = 100,
  timeVariance = 300,
  colors = [1, 2, 3, 1, 2, 3, 1, 4],
  initialActiveIndex = 0
}: GooeyNavProps) => {
  const containerRef = useRef<HTMLDivElement>(null);
  const navRef = useRef<HTMLUListElement>(null);
  const filterRef = useRef<HTMLSpanElement>(null);
  const textRef = useRef<HTMLSpanElement>(null);
  const [activeIndex, setActiveIndex] = useState(initialActiveIndex);

  const noise = (n = 1) => n / 2 - Math.random() * n;

  const getXY = (distance: number, pointIndex: number, totalPoints: number) => {
    const angle = ((360 + noise(8)) / totalPoints) * pointIndex * (Math.PI / 180);
    return [distance * Math.cos(angle), distance * Math.sin(angle)];
  };

  const createParticle = (i: number, t: number, d: [number, number], r: number) => {
    const rotate = noise(r / 10);
    return {
      start: getXY(d[0], particleCount - i, particleCount),
      end: getXY(d[1] + noise(7), particleCount - i, particleCount),
      time: t,
      scale: 1 + noise(0.2),
      color: colors[Math.floor(Math.random() * colors.length)],
      rotate: rotate > 0 ? (rotate + r / 20) * 10 : (rotate - r / 20) * 10
    };
  };

  const makeParticles = (element: HTMLSpanElement) => {
    const d = particleDistances;
    const r = particleR;
    const bubbleTime = animationTime * 2 + timeVariance;
    element.style.setProperty('--time', `${bubbleTime}ms`);

    for (let i = 0; i < particleCount; i++) {
      const t = animationTime * 2 + noise(timeVariance * 2);
      const p = createParticle(i, t, d, r);
      element.classList.remove('active');

      setTimeout(() => {
        const particle = document.createElement('span');
        const point = document.createElement('span');
        particle.classList.add('particle');
        particle.style.setProperty('--start-x', `${p.start[0]}px`);
        particle.style.setProperty('--start-y', `${p.start[1]}px`);
        particle.style.setProperty('--end-x', `${p.end[0]}px`);
        particle.style.setProperty('--end-y', `${p.end[1]}px`);
        particle.style.setProperty('--time', `${p.time}ms`);
        particle.style.setProperty('--scale', `${p.scale}`);
        particle.style.setProperty('--color', `var(--color-${p.color}, white)`);
        particle.style.setProperty('--rotate', `${p.rotate}deg`);
        point.classList.add('point');
        particle.appendChild(point);
        element.appendChild(particle);
        requestAnimationFrame(() => element.classList.add('active'));
        setTimeout(() => { try { element.removeChild(particle); } catch { /* noop */ } }, t);
      }, 30);
    }
  };

  const updateEffectPosition = (el: HTMLElement) => {
    if (!containerRef.current || !filterRef.current || !textRef.current) return;
    const containerRect = containerRef.current.getBoundingClientRect();
    const pos = el.getBoundingClientRect();
    const styles = {
      left: `${pos.x - containerRect.x}px`,
      top: `${pos.y - containerRect.y}px`,
      width: `${pos.width}px`,
      height: `${pos.height}px`
    };
    Object.assign(filterRef.current.style, styles);
    Object.assign(textRef.current.style, styles);
    textRef.current.innerText = el.innerText;
  };

  const handleClick = (e: React.MouseEvent<HTMLLIElement>, index: number) => {
    const liEl = e.currentTarget;
    if (activeIndex === index) return;
    setActiveIndex(index);
    updateEffectPosition(liEl);
    if (filterRef.current) {
      filterRef.current.querySelectorAll('.particle').forEach(p => filterRef.current!.removeChild(p));
    }
    if (textRef.current) {
      textRef.current.classList.remove('active');
      void textRef.current.offsetWidth;
      textRef.current.classList.add('active');
    }
    if (filterRef.current) makeParticles(filterRef.current);

    // Ensure smooth scrolling works reliably
    const href = items[index].href;
    if (href.startsWith('#')) {
      const el = document.querySelector(href);
      if (el) {
        // Use setTimeout to allow the gooey animation to start before scrolling
        setTimeout(() => {
          el.scrollIntoView({ behavior: 'smooth' });
        }, 50);
      }
    }
  };

  useEffect(() => {
    if (!navRef.current || !containerRef.current) return;
    const activeLi = navRef.current.querySelectorAll('li')[activeIndex] as HTMLElement;
    if (activeLi) {
      updateEffectPosition(activeLi);
      textRef.current?.classList.add('active');
    }
    const resizeObserver = new ResizeObserver(() => {
      const currentActiveLi = navRef.current?.querySelectorAll('li')[activeIndex] as HTMLElement | undefined;
      if (currentActiveLi) updateEffectPosition(currentActiveLi);
    });
    resizeObserver.observe(containerRef.current);
    return () => resizeObserver.disconnect();
  }, [activeIndex]);

  // ScrollSpy se sections ko observe kar rahe hain aur active tab update kar rahe hain
  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = `#${entry.target.id}`;
            const index = items.findIndex(item => item.href === id);
            if (index !== -1) {
              setActiveIndex(index);
            }
          }
        });
      },
      { rootMargin: '-40% 0px -40% 0px' }
    );

    items.forEach(item => {
      if (item.href.startsWith('#')) {
        const el = document.querySelector(item.href);
        if (el) observer.observe(el);
      }
    });

    return () => observer.disconnect();
  }, [items]);

  return (
    <div className="gooey-nav-container" ref={containerRef}>
      <nav>
        <ul ref={navRef}>
          {items.map((item, index) => (
            <li 
              key={index} 
              className={activeIndex === index ? 'active' : ''} 
              onClick={e => handleClick(e, index)}
            >
              <a href={item.href}>
                {item.label}
              </a>
            </li>
          ))}
        </ul>
      </nav>
      <span className="effect filter" ref={filterRef} />
      <span className="effect text" ref={textRef} />
    </div>
  );
};

export default GooeyNav;
```


### `playground/web/src/components/GradualBlur.css`

```css
.gradual-blur-inner {
  position: relative;
  width: 100%;
  height: 100%;
}

.gradual-blur-inner > div {
  -webkit-backdrop-filter: inherit;
  backdrop-filter: inherit;
}

.gradual-blur {
  isolation: isolate;
}

@supports not (backdrop-filter: blur(1px)) {
  .gradual-blur-inner > div {
    background: rgba(0, 0, 0, 0.3);
    opacity: 0.5;
  }
}

.gradual-blur-fixed {
  position: fixed !important;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 1000;
}
```


### `playground/web/src/components/GradualBlur.tsx`

```tsx
import React, { useEffect, useRef, useState, useMemo } from 'react';
import './GradualBlur.css';

type ConfigProps = {
  position?: 'top' | 'bottom' | 'left' | 'right';
  strength?: number;
  height?: string;
  width?: string;
  divCount?: number;
  exponential?: boolean;
  zIndex?: number;
  animated?: boolean | 'scroll';
  duration?: string;
  easing?: string;
  opacity?: number;
  curve?: 'linear' | 'bezier' | 'ease-in' | 'ease-out' | 'ease-in-out';
  responsive?: boolean;
  target?: 'parent' | 'page';
  className?: string;
  style?: React.CSSProperties;
  preset?: string;
  hoverIntensity?: number;
  onAnimationComplete?: () => void;
  [key: string]: any;
};

const DEFAULT_CONFIG: ConfigProps = {
  position: 'bottom',
  strength: 2,
  height: '6rem',
  divCount: 5,
  exponential: false,
  zIndex: 1000,
  animated: false,
  duration: '0.3s',
  easing: 'ease-out',
  opacity: 1,
  curve: 'linear',
  responsive: false,
  target: 'parent',
  className: '',
  style: {}
};

const PRESETS: Record<string, Partial<ConfigProps>> = {
  top: { position: 'top', height: '6rem' },
  bottom: { position: 'bottom', height: '6rem' },
  left: { position: 'left', height: '6rem' },
  right: { position: 'right', height: '6rem' },
  subtle: { height: '4rem', strength: 1, opacity: 0.8, divCount: 3 },
  intense: { height: '10rem', strength: 4, divCount: 8, exponential: true },
  smooth: { height: '8rem', curve: 'bezier', divCount: 10 },
  sharp: { height: '5rem', curve: 'linear', divCount: 4 },
  header: { position: 'top', height: '8rem', curve: 'ease-out' },
  footer: { position: 'bottom', height: '8rem', curve: 'ease-out' },
  sidebar: { position: 'left', height: '6rem', strength: 2.5 },
  'page-header': { position: 'top', height: '10rem', target: 'page', strength: 3 },
  'page-footer': { position: 'bottom', height: '10rem', target: 'page', strength: 3 }
};

const CURVE_FUNCTIONS: Record<string, (p: number) => number> = {
  linear: p => p,
  bezier: p => p * p * (3 - 2 * p),
  'ease-in': p => p * p,
  'ease-out': p => 1 - Math.pow(1 - p, 2),
  'ease-in-out': p => (p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2)
};

const mergeConfigs = (...configs: Partial<ConfigProps>[]) => Object.assign({}, ...configs);

const getGradientDirection = (position: string) =>
  ({
    top: 'to top',
    bottom: 'to bottom',
    left: 'to left',
    right: 'to right'
  })[position] || 'to bottom';

const debounce = (fn: (...args: any[]) => void, wait: number) => {
  let t: ReturnType<typeof setTimeout>;
  return (...a: any[]) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...a), wait);
  };
};

const useResponsiveDimension = (responsive: boolean, config: any, key: string) => {
  const [value, setValue] = useState(config[key]);
  useEffect(() => {
    if (!responsive) return;
    const calc = () => {
      const w = window.innerWidth;
      let v = config[key];
      if (w <= 480 && config[`mobile${key[0].toUpperCase() + key.slice(1)}`])
        v = config[`mobile${key[0].toUpperCase() + key.slice(1)}`];
      else if (w <= 768 && config[`tablet${key[0].toUpperCase() + key.slice(1)}`])
        v = config[`tablet${key[0].toUpperCase() + key.slice(1)}`];
      else if (w <= 1024 && config[`desktop${key[0].toUpperCase() + key.slice(1)}`])
        v = config[`desktop${key[0].toUpperCase() + key.slice(1)}`];
      setValue(v);
    };
    const debounced = debounce(calc, 100);
    calc();
    window.addEventListener('resize', debounced);
    return () => window.removeEventListener('resize', debounced);
  }, [responsive, config, key]);
  return responsive ? value : config[key];
};

const useIntersectionObserver = (ref: React.RefObject<HTMLElement | null>, shouldObserve = false) => {
  const [isVisible, setIsVisible] = useState(!shouldObserve);

  useEffect(() => {
    if (!shouldObserve || !ref.current) return;
    const observer = new IntersectionObserver(([entry]) => setIsVisible(entry.isIntersecting), { threshold: 0.1 });
    observer.observe(ref.current);
    return () => observer.disconnect();
  }, [ref, shouldObserve]);

  return isVisible;
};

function GradualBlur(props: ConfigProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const [isHovered, setIsHovered] = useState(false);

  const config = useMemo(() => {
    const presetConfig = props.preset && PRESETS[props.preset] ? PRESETS[props.preset] : {};
    return mergeConfigs(DEFAULT_CONFIG, presetConfig, props);
  }, [props]);

  const responsiveHeight = useResponsiveDimension(config.responsive as boolean, config, 'height');
  const responsiveWidth = useResponsiveDimension(config.responsive as boolean, config, 'width');

  const isVisible = useIntersectionObserver(containerRef, config.animated === 'scroll');

  const blurDivs = useMemo(() => {
    const divs = [];
    const divCount = config.divCount || 5;
    const strength = config.strength || 2;
    const hoverIntensity = config.hoverIntensity;
    const curve = config.curve || 'linear';
    const exponential = config.exponential;
    const opacity = config.opacity || 1;
    const position = config.position || 'bottom';
    
    const increment = 100 / divCount;
    const currentStrength = isHovered && hoverIntensity ? strength * hoverIntensity : strength;

    const curveFunc = CURVE_FUNCTIONS[curve] || CURVE_FUNCTIONS.linear;

    for (let i = 1; i <= divCount; i++) {
      let progress = i / divCount;
      progress = curveFunc(progress);

      let blurValue;
      if (exponential) {
        blurValue = Math.pow(2, progress * 4) * 0.0625 * currentStrength;
      } else {
        blurValue = 0.0625 * (progress * divCount + 1) * currentStrength;
      }

      const p1 = Math.round((increment * i - increment) * 10) / 10;
      const p2 = Math.round(increment * i * 10) / 10;
      const p3 = Math.round((increment * i + increment) * 10) / 10;
      const p4 = Math.round((increment * i + increment * 2) * 10) / 10;

      let gradient = `transparent ${p1}%, black ${p2}%`;
      if (p3 <= 100) gradient += `, black ${p3}%`;
      if (p4 <= 100) gradient += `, transparent ${p4}%`;

      const direction = getGradientDirection(position);

      const divStyle: React.CSSProperties = {
        position: 'absolute',
        inset: '0',
        maskImage: `linear-gradient(${direction}, ${gradient})`,
        WebkitMaskImage: `linear-gradient(${direction}, ${gradient})`,
        backdropFilter: `blur(${blurValue.toFixed(3)}rem)`,
        WebkitBackdropFilter: `blur(${blurValue.toFixed(3)}rem)`,
        opacity: opacity,
        transition:
          config.animated && config.animated !== 'scroll'
            ? `backdrop-filter ${config.duration} ${config.easing}`
            : undefined
      };

      divs.push(<div key={i} style={divStyle} />);
    }

    return divs;
  }, [config, isHovered]);

  const containerStyle = useMemo(() => {
    const isVertical = ['top', 'bottom'].includes(config.position as string);
    const isHorizontal = ['left', 'right'].includes(config.position as string);
    const isPageTarget = config.target === 'page';

    const baseStyle: React.CSSProperties = {
      position: isPageTarget ? 'fixed' : 'absolute',
      pointerEvents: config.hoverIntensity ? 'auto' : 'none',
      opacity: isVisible ? 1 : 0,
      transition: config.animated ? `opacity ${config.duration} ${config.easing}` : undefined,
      zIndex: isPageTarget ? (config.zIndex || 1000) + 100 : config.zIndex,
      ...config.style
    };

    if (isVertical) {
      baseStyle.height = responsiveHeight;
      baseStyle.width = responsiveWidth || '100%';
      baseStyle[config.position as 'top' | 'bottom'] = 0;
      baseStyle.left = 0;
      baseStyle.right = 0;
    } else if (isHorizontal) {
      baseStyle.width = responsiveWidth || responsiveHeight;
      baseStyle.height = '100%';
      baseStyle[config.position as 'left' | 'right'] = 0;
      baseStyle.top = 0;
      baseStyle.bottom = 0;
    }

    return baseStyle;
  }, [config, responsiveHeight, responsiveWidth, isVisible]);

  const { hoverIntensity, animated, onAnimationComplete, duration } = config;

  useEffect(() => {
    if (isVisible && animated === 'scroll' && onAnimationComplete) {
      const ms = parseFloat(duration as string) * 1000;
      const t = setTimeout(() => onAnimationComplete(), ms);
      return () => clearTimeout(t);
    }
  }, [isVisible, animated, onAnimationComplete, duration]);

  return (
    <div
      ref={containerRef}
      className={`gradual-blur ${config.target === 'page' ? 'gradual-blur-page' : 'gradual-blur-parent'} ${config.className || ''}`}
      style={containerStyle}
      onMouseEnter={hoverIntensity ? () => setIsHovered(true) : undefined}
      onMouseLeave={hoverIntensity ? () => setIsHovered(false) : undefined}
    >
      <div
        className="gradual-blur-inner"
        style={{
          position: 'relative',
          width: '100%',
          height: '100%'
        }}
      >
        {blurDivs}
      </div>
    </div>
  );
}

const GradualBlurMemo = React.memo(GradualBlur);
export default GradualBlurMemo;

const injectStyles = () => {
  if (typeof document === 'undefined') return;

  const styleId = 'gradual-blur-styles';
  if (document.getElementById(styleId)) return;

  const styleElement = document.createElement('style');
  styleElement.id = styleId;
  styleElement.textContent = `
  .gradual-blur { pointer-events: none; transition: opacity 0.3s ease-out; }
  .gradual-blur-parent { overflow: hidden; }
  .gradual-blur-inner { pointer-events: none; }`;

  document.head.appendChild(styleElement);
};

if (typeof document !== 'undefined') {
  injectStyles();
}
```


### `playground/web/src/components/HowItWorks.tsx`

```tsx
import { useEffect, useRef } from "react";
import ScrollFloat from "./ScrollFloat";
import BorderGlow from "./BorderGlow";

const STEPS = [
  {
    n: "01",
    title: "Open a pull request",
    body: "GitOwl automatically triggers on every PR — opened, updated, or reopened. No configuration needed beyond installing the GitHub App.",
    icon: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true">
        <circle cx="6" cy="6" r="2.5" />
        <circle cx="6" cy="18" r="2.5" />
        <circle cx="18" cy="6" r="2.5" />
        <path d="M6 8.5v7M8.5 6h5a4 4 0 0 1 4 4v2" strokeLinecap="round" />
        <path d="M15.5 9.5l2.5-3.5 2.5 3.5" strokeLinecap="round" strokeLinejoin="round" />
      </svg>
    ),
    color: "#6366f1",
    glow: "rgba(99,102,241,0.3)",
    tag: "Trigger",
  },
  {
    n: "02",
    title: "AI scans the diff",
    body: "It reads every changed line, flags real bugs and security risks, filters noise and false positives, then produces a confidence-scored risk assessment.",
    icon: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true">
        <rect x="3" y="3" width="18" height="18" rx="3" />
        <path d="M7 8h4M7 12h8M7 16h5" strokeLinecap="round" />
        <circle cx="18" cy="18" r="4" fill="var(--bg)" stroke="currentColor" strokeWidth="1.5" />
        <path d="M16.5 18l1 1 2-2" strokeLinecap="round" strokeLinejoin="round" />
      </svg>
    ),
    color: "#a78bfa",
    glow: "rgba(167,139,250,0.3)",
    tag: "Analysis",
  },
  {
    n: "03",
    title: "A structured comment lands",
    body: "GitOwl posts a clean review directly on the PR — a risk badge, a ranked findings list, and one-click fix suggestions. Your team sees exactly what matters.",
    icon: (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true">
        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
        <path d="M9 10h.01M12 10h.01M15 10h.01" strokeWidth="2.5" strokeLinecap="round" />
      </svg>
    ),
    color: "#38bdf8",
    glow: "rgba(56,189,248,0.3)",
    tag: "Result",
  },
];

export function HowItWorks() {
  const stepRefs = useRef<(HTMLDivElement | null)[]>([]);
  const fillRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const observers: IntersectionObserver[] = [];

    stepRefs.current.forEach((el, i) => {
      if (!el) return;
      const delay = i * 120;
      const obs = new IntersectionObserver(
        ([entry]) => {
          if (entry.isIntersecting) {
            setTimeout(() => el.classList.add("how-step-visible"), delay);
            obs.disconnect();
          }
        },
        { threshold: 0.2 }
      );
      obs.observe(el);
      observers.push(obs);
    });

    // Connector line ke fill hone ka animation
    if (fillRef.current) {
      const lineObs = new IntersectionObserver(
        ([entry]) => {
          if (entry.isIntersecting) {
            fillRef.current!.classList.add("how-line-active");
            lineObs.disconnect();
          }
        },
        { threshold: 0.05 }
      );
      lineObs.observe(fillRef.current);
      observers.push(lineObs);
    }

    return () => observers.forEach((o) => o.disconnect());
  }, []);

  return (
    <section className="how">
      <div className="how-header">
        <ScrollFloat
          animationDuration={1}
          ease="back.out(1.4)"
          stagger={0.04}
          textClassName="how-heading"
        >
          How it works
        </ScrollFloat>
        <p className="how-sub">
          Zero config. Plugs into your existing GitHub workflow in minutes.
        </p>
      </div>

      <div className="how-timeline">
        {/* Vertical connector line */}
        <div className="how-connector">
          <div className="how-connector-fill" ref={fillRef} />
        </div>

        {STEPS.map((s, i) => (
          <div
            key={s.n}
            className={`how-timeline-row ${i % 2 === 1 ? "how-row-reverse" : ""}`}
            ref={(el) => { stepRefs.current[i] = el; }}
          >
            {/* Card */}
            <BorderGlow 
              className="how-card" 
              style={{ "--step-color": s.color, "--step-glow": s.glow, "--card-bg": "#0d1117" } as React.CSSProperties}
              glowColor={s.color}
              borderRadius={16}
              glowRadius={60}
              glowIntensity={1.2}
              animated={true}
            >
              <div className="how-card-tag">{s.tag}</div>
              <div className="how-card-icon" style={{ color: s.color }}>
                {s.icon}
              </div>
              <h3 className="how-card-title">{s.title}</h3>
              <p className="how-card-body">{s.body}</p>
            </BorderGlow>

            {/* Center node */}
            <div className="how-node" style={{ "--step-color": s.color } as React.CSSProperties}>
              <span className="how-node-num">{s.n}</span>
            </div>

            {/* Spacer (keeps the zig-zag symmetric) */}
            <div className="how-spacer" />
          </div>
        ))}
      </div>
    </section>
  );
}
```


### `playground/web/src/components/LiquidButton.css`

```css
.liquid-button {
  position: relative;
  z-index: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  white-space: nowrap;
  border-radius: 999px;
  border: 1px solid var(--liquid-color);
  padding: 12px 26px;
  color: var(--liquid-color);
  font-weight: 600;
  font-size: 15px;
  cursor: pointer;
  background: var(--liquid-bg);
  transition:
    color 0.4s ease,
    transform 0.15s ease;
}

.liquid-fill {
  position: absolute;
  left: 0;
  bottom: 0;
  z-index: -1;
  width: 100%;
  height: 100%;
  background: var(--liquid-fill-color, #ffffff);
  transform: translateY(100%);
  transition: transform 0.45s cubic-bezier(0.4, 0, 0.2, 1);
}

.liquid-button:hover {
  color: var(--liquid-hover-text, #0f172a);
  border-color: var(--liquid-fill-color, #ffffff);
}

.liquid-button:hover .liquid-fill {
  transform: translateY(0);
}

.liquid-button:active {
  transform: scale(0.97);
}

.liquid-label {
  position: relative;
  z-index: 1;
}

@media (prefers-reduced-motion: reduce) {
  .liquid-fill {
    transition: none;
  }
}
```


### `playground/web/src/components/LiquidButton.tsx`

```tsx
import type { CSSProperties, ReactNode } from "react";
import "./LiquidButton.css";

interface LiquidButtonProps {
  children: ReactNode;
  onClick?: () => void;
  color?: string;
  background?: string;
  fillColor?: string;
  hoverText?: string;
  className?: string;
}

/**
 * A button that fills from the bottom on hover.
 * Adapted (plain CSS) from animate-ui's liquid button.
 */
export function LiquidButton({
  children,
  onClick,
  color = "#8ab4ff",
  background = "transparent",
  fillColor = "#ffffff",
  hoverText = "#0f172a",
  className = "",
}: LiquidButtonProps) {
  const style = {
    "--liquid-color": color,
    "--liquid-bg": background,
    "--liquid-fill-color": fillColor,
    "--liquid-hover-text": hoverText,
  } as CSSProperties;

  return (
    <button
      type="button"
      onClick={onClick}
      className={`liquid-button ${className}`}
      style={style}
    >
      <span className="liquid-fill" aria-hidden="true" />
      <span className="liquid-label">{children}</span>
    </button>
  );
}
```


### `playground/web/src/components/Orb.css`

```css
.orb-container {
  position: relative;
  width: 100%;
  height: 100%;
}

.orb-container canvas {
  display: block;
}
```


### `playground/web/src/components/Orb.tsx`

```tsx
// Ye ek lightweight WebGL glowing orb component hai. 
// Background me ek navy accent wala glow effect dene ke liye use kiya hai taaki UI accha lage.
import { Mesh, Program, Renderer, Triangle, Vec3 } from "ogl";
import { useEffect, useRef } from "react";
import "./Orb.css";

interface OrbProps {
  hue?: number;
  hoverIntensity?: number;
  rotateOnHover?: boolean;
  forceHoverState?: boolean;
  backgroundColor?: string;
}

function hexToVec3(color: string): Vec3 {
  if (color.startsWith("#")) {
    const r = parseInt(color.slice(1, 3), 16) / 255;
    const g = parseInt(color.slice(3, 5), 16) / 255;
    const b = parseInt(color.slice(5, 7), 16) / 255;
    return new Vec3(r, g, b);
  }
  return new Vec3(0, 0, 0);
}

export default function Orb({
  hue = 0,
  hoverIntensity = 0.2,
  rotateOnHover = true,
  forceHoverState = false,
  backgroundColor = "#000000",
}: OrbProps) {
  const ctnDom = useRef<HTMLDivElement>(null);

  const vert = /* glsl */ `
    precision highp float;
    attribute vec2 position;
    attribute vec2 uv;
    varying vec2 vUv;
    void main() {
      vUv = uv;
      gl_Position = vec4(position, 0.0, 1.0);
    }
  `;

  const frag = /* glsl */ `
    precision highp float;

    uniform float iTime;
    uniform vec3 iResolution;
    uniform float hue;
    uniform float hover;
    uniform float rot;
    uniform float hoverIntensity;
    uniform vec3 backgroundColor;
    varying vec2 vUv;

    vec3 rgb2yiq(vec3 c) {
      float y = dot(c, vec3(0.299, 0.587, 0.114));
      float i = dot(c, vec3(0.596, -0.274, -0.322));
      float q = dot(c, vec3(0.211, -0.523, 0.312));
      return vec3(y, i, q);
    }

    vec3 yiq2rgb(vec3 c) {
      float r = c.x + 0.956 * c.y + 0.621 * c.z;
      float g = c.x - 0.272 * c.y - 0.647 * c.z;
      float b = c.x - 1.106 * c.y + 1.703 * c.z;
      return vec3(r, g, b);
    }

    vec3 adjustHue(vec3 color, float hueDeg) {
      float hueRad = hueDeg * 3.14159265 / 180.0;
      vec3 yiq = rgb2yiq(color);
      float cosA = cos(hueRad);
      float sinA = sin(hueRad);
      float i = yiq.y * cosA - yiq.z * sinA;
      float q = yiq.y * sinA + yiq.z * cosA;
      yiq.y = i;
      yiq.z = q;
      return yiq2rgb(yiq);
    }

    vec3 hash33(vec3 p3) {
      p3 = fract(p3 * vec3(0.1031, 0.11369, 0.13787));
      p3 += dot(p3, p3.yxz + 19.19);
      return -1.0 + 2.0 * fract(vec3(
        p3.x + p3.y,
        p3.x + p3.z,
        p3.y + p3.z
      ) * p3.zyx);
    }

    float snoise3(vec3 p) {
      const float K1 = 0.333333333;
      const float K2 = 0.166666667;
      vec3 i = floor(p + (p.x + p.y + p.z) * K1);
      vec3 d0 = p - (i - (i.x + i.y + i.z) * K2);
      vec3 e = step(vec3(0.0), d0 - d0.yzx);
      vec3 i1 = e * (1.0 - e.zxy);
      vec3 i2 = 1.0 - e.zxy * (1.0 - e);
      vec3 d1 = d0 - (i1 - K2);
      vec3 d2 = d0 - (i2 - K1);
      vec3 d3 = d0 - 0.5;
      vec4 h = max(0.6 - vec4(
        dot(d0, d0),
        dot(d1, d1),
        dot(d2, d2),
        dot(d3, d3)
      ), 0.0);
      vec4 n = h * h * h * h * vec4(
        dot(d0, hash33(i)),
        dot(d1, hash33(i + i1)),
        dot(d2, hash33(i + i2)),
        dot(d3, hash33(i + 1.0))
      );
      return dot(vec4(31.316), n);
    }

    vec4 extractAlpha(vec3 colorIn) {
      float a = max(max(colorIn.r, colorIn.g), colorIn.b);
      return vec4(colorIn.rgb / (a + 1e-5), a);
    }

    const vec3 baseColor1 = vec3(0.611765, 0.262745, 0.996078);
    const vec3 baseColor2 = vec3(0.298039, 0.760784, 0.913725);
    const vec3 baseColor3 = vec3(0.062745, 0.078431, 0.600000);
    const float innerRadius = 0.6;
    const float noiseScale = 0.65;

    float light1(float intensity, float attenuation, float dist) {
      return intensity / (1.0 + dist * attenuation);
    }
    float light2(float intensity, float attenuation, float dist) {
      return intensity / (1.0 + dist * dist * attenuation);
    }

    vec4 draw(vec2 uv) {
      vec3 color1 = adjustHue(baseColor1, hue);
      vec3 color2 = adjustHue(baseColor2, hue);
      vec3 color3 = adjustHue(baseColor3, hue);

      float ang = atan(uv.y, uv.x);
      float len = length(uv);
      float invLen = len > 0.0 ? 1.0 / len : 0.0;

      float bgLuminance = dot(backgroundColor, vec3(0.299, 0.587, 0.114));

      float n0 = snoise3(vec3(uv * noiseScale, iTime * 0.5)) * 0.5 + 0.5;
      float r0 = mix(mix(innerRadius, 1.0, 0.4), mix(innerRadius, 1.0, 0.6), n0);
      float d0 = distance(uv, (r0 * invLen) * uv);
      float v0 = light1(1.0, 10.0, d0);

      v0 *= smoothstep(r0 * 1.05, r0, len);
      float innerFade = smoothstep(r0 * 0.8, r0 * 0.95, len);
      v0 *= mix(innerFade, 1.0, bgLuminance * 0.7);
      float cl = cos(ang + iTime * 2.0) * 0.5 + 0.5;

      float a = iTime * -1.0;
      vec2 pos = vec2(cos(a), sin(a)) * r0;
      float d = distance(uv, pos);
      float v1 = light2(1.5, 5.0, d);
      v1 *= light1(1.0, 50.0, d0);

      float v2 = smoothstep(1.0, mix(innerRadius, 1.0, n0 * 0.5), len);
      float v3 = smoothstep(innerRadius, mix(innerRadius, 1.0, 0.5), len);

      vec3 colBase = mix(color1, color2, cl);
      float fadeAmount = mix(1.0, 0.1, bgLuminance);

      vec3 darkCol = mix(color3, colBase, v0);
      darkCol = (darkCol + v1) * v2 * v3;
      darkCol = clamp(darkCol, 0.0, 1.0);

      vec3 lightCol = (colBase + v1) * mix(1.0, v2 * v3, fadeAmount);
      lightCol = mix(backgroundColor, lightCol, v0);
      lightCol = clamp(lightCol, 0.0, 1.0);

      vec3 finalCol = mix(darkCol, lightCol, bgLuminance);

      return extractAlpha(finalCol);
    }

    vec4 mainImage(vec2 fragCoord) {
      vec2 center = iResolution.xy * 0.5;
      float size = min(iResolution.x, iResolution.y);
      vec2 uv = (fragCoord - center) / size * 1.4;

      float angle = rot;
      float s = sin(angle);
      float c = cos(angle);
      uv = vec2(c * uv.x - s * uv.y, s * uv.x + c * uv.y);

      uv.x += hover * hoverIntensity * 0.1 * sin(uv.y * 10.0 + iTime);
      uv.y += hover * hoverIntensity * 0.1 * sin(uv.x * 10.0 + iTime);

      return draw(uv);
    }

    void main() {
      vec2 fragCoord = vUv * iResolution.xy;
      vec4 col = mainImage(fragCoord);
      gl_FragColor = vec4(col.rgb * col.a, col.a);
    }
  `;

  useEffect(() => {
    const container = ctnDom.current;
    if (!container) return;

    let renderer: Renderer;
    try {
      renderer = new Renderer({ alpha: true, premultipliedAlpha: false });
    } catch {
      // Agar WebGL support nahi karta toh container empty rahega, hero section theek dikhega
      return;
    }
    const gl = renderer.gl;
    gl.clearColor(0, 0, 0, 0);
    container.appendChild(gl.canvas);

    const geometry = new Triangle(gl);
    const program = new Program(gl, {
      vertex: vert,
      fragment: frag,
      uniforms: {
        iTime: { value: 0 },
        iResolution: {
          value: new Vec3(gl.canvas.width, gl.canvas.height, gl.canvas.width / gl.canvas.height),
        },
        hue: { value: hue },
        hover: { value: 0 },
        rot: { value: 0 },
        hoverIntensity: { value: hoverIntensity },
        backgroundColor: { value: hexToVec3(backgroundColor) },
      },
    });

    const mesh = new Mesh(gl, { geometry, program });

    function resize() {
      if (!container) return;
      const dpr = window.devicePixelRatio || 1;
      const width = container.clientWidth;
      const height = container.clientHeight;
      renderer.setSize(width * dpr, height * dpr);
      gl.canvas.style.width = width + "px";
      gl.canvas.style.height = height + "px";
      program.uniforms.iResolution.value.set(
        gl.canvas.width,
        gl.canvas.height,
        gl.canvas.width / gl.canvas.height,
      );
    }
    window.addEventListener("resize", resize);
    resize();

    let targetHover = 0;
    let lastTime = 0;
    let currentRot = 0;
    const rotationSpeed = 0.3;

    const handleMouseMove = (e: MouseEvent) => {
      const rect = container.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const width = rect.width;
      const height = rect.height;
      const size = Math.min(width, height);
      const centerX = width / 2;
      const centerY = height / 2;
      const uvX = ((x - centerX) / size) * 2.0;
      const uvY = ((y - centerY) / size) * 2.0;
      targetHover = Math.sqrt(uvX * uvX + uvY * uvY) < 0.8 ? 1 : 0;
    };

    const handleMouseLeave = () => {
      targetHover = 0;
    };

    container.addEventListener("mousemove", handleMouseMove);
    container.addEventListener("mouseleave", handleMouseLeave);

    let rafId: number;
    const update = (t: number) => {
      rafId = requestAnimationFrame(update);
      const dt = (t - lastTime) * 0.001;
      lastTime = t;
      program.uniforms.iTime.value = t * 0.001;
      program.uniforms.hue.value = hue;
      program.uniforms.hoverIntensity.value = hoverIntensity;
      program.uniforms.backgroundColor.value = hexToVec3(backgroundColor);

      const effectiveHover = forceHoverState ? 1 : targetHover;
      program.uniforms.hover.value += (effectiveHover - program.uniforms.hover.value) * 0.1;

      if (rotateOnHover && effectiveHover > 0.5) {
        currentRot += dt * rotationSpeed;
      }
      program.uniforms.rot.value = currentRot;

      renderer.render({ scene: mesh });
    };
    rafId = requestAnimationFrame(update);

    return () => {
      cancelAnimationFrame(rafId);
      window.removeEventListener("resize", resize);
      container.removeEventListener("mousemove", handleMouseMove);
      container.removeEventListener("mouseleave", handleMouseLeave);
      if (gl.canvas.parentNode === container) container.removeChild(gl.canvas);
      gl.getExtension("WEBGL_lose_context")?.loseContext();
    };
  }, [hue, hoverIntensity, rotateOnHover, forceHoverState, backgroundColor, vert, frag]);

  return <div ref={ctnDom} className="orb-container" />;
}
```


### `playground/web/src/components/ResizableNavbar.css`

```css
.res-nav-wrapper {
  position: sticky;
  left: 0;
  right: 0;
  top: 0;
  padding-top: 12px;
  z-index: 40;
  width: 100%;
}

.res-nav-body {
  position: relative;
  z-index: 60;
  margin: 0 auto;
  display: flex;
  width: 100%;
  max-width: 1280px;
  flex-direction: row;
  align-items: center;
  justify-content: space-between;
  align-self: flex-start;
  border-radius: 9999px;
  background-color: transparent;
  padding: 12px 24px;
}

.res-nav-body.visible {
  background-color: rgba(13, 17, 23, 0.8);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.res-nav-items {
  position: relative;
  display: flex;
  flex: 1;
  flex-direction: row;
  align-items: center;
  justify-content: center;
  gap: 12px;
  font-size: 16px;
  font-weight: 500;
  color: var(--text);
  transition: all 0.2s;
}

.res-nav-item {
  position: relative;
  padding: 10px 20px;
  color: var(--text-h);
  text-decoration: none;
  border-radius: 9999px;
  cursor: pointer;
}

.res-nav-item:hover {
  color: var(--text-h);
}

.res-nav-item-hover-bg {
  position: absolute;
  inset: 0;
  height: 100%;
  width: 100%;
  border-radius: 9999px;
  background-color: rgba(255, 255, 255, 0.3);
  z-index: -1;
}

.res-nav-item-text {
  position: relative;
  z-index: 20;
}

.res-nav-mobile {
  position: relative;
  z-index: 50;
  margin: 0 auto;
  display: flex;
  width: 100%;
  max-width: calc(100vw - 2rem);
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  background-color: transparent;
  padding: 8px 0;
}

.res-nav-mobile.visible {
  background-color: rgba(13, 17, 23, 0.8);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.res-nav-mobile-header {
  display: flex;
  width: 100%;
  flex-direction: row;
  align-items: center;
  justify-content: space-between;
}

.res-nav-mobile-menu {
  position: absolute;
  left: 0;
  right: 0;
  top: 64px;
  z-index: 50;
  display: flex;
  width: 100%;
  flex-direction: column;
  align-items: flex-start;
  justify-content: flex-start;
  gap: 16px;
  border-radius: 8px;
  background-color: var(--bg);
  padding: 32px 16px;
  box-shadow: var(--shadow);
  border: 1px solid var(--border);
}

.res-nav-mobile-link {
  position: relative;
  color: var(--text);
  text-decoration: none;
  display: block;
  font-weight: 500;
}

.res-nav-mobile-link:hover {
  color: var(--text-h);
}

.res-nav-logo {
  position: relative;
  z-index: 20;
  margin-right: 16px;
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 4px 8px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-h);
  text-decoration: none;
}

.res-nav-logo-text {
  font-weight: 700;
  font-size: 26px;
  letter-spacing: -0.04em;
}

.res-nav-btn {
  padding: 10px 20px;
  border-radius: 6px;
  font-size: 15px;
  font-weight: 600;
  position: relative;
  cursor: pointer;
  transition: transform 0.2s, background-color 0.2s;
  display: inline-block;
  text-align: center;
  text-decoration: none;
  border: none;
}

.res-nav-btn:hover {
  transform: translateY(-2px);
}

.res-nav-btn-primary {
  background-color: var(--text-h);
  color: var(--bg);
  box-shadow: var(--shadow);
}

.res-nav-btn-secondary {
  background-color: transparent;
  color: var(--text-h);
}

@media (min-width: 1024px) {
  .res-nav-mobile {
    display: none !important;
  }
}

@media (max-width: 1023px) {
  .res-nav-body {
    display: none !important;
  }
}
```


### `playground/web/src/components/ResizableNavbar.tsx`

```tsx
import React, { useRef, useState } from "react";
import { IconMenu2, IconX } from "@tabler/icons-react";
import { motion, AnimatePresence, useScroll, useMotionValueEvent } from "motion/react";
import GooeyNav from "./GooeyNav";
import "./ResizableNavbar.css";

interface NavbarProps {
  children: React.ReactNode;
  className?: string;
}

interface NavBodyProps {
  children: React.ReactNode;
  className?: string;
  visible?: boolean;
}

interface NavItemsProps {
  items: {
    name: string;
    link: string;
  }[];
  className?: string;
  onItemClick?: () => void;
}

interface MobileNavProps {
  children: React.ReactNode;
  className?: string;
  visible?: boolean;
}

interface MobileNavHeaderProps {
  children: React.ReactNode;
  className?: string;
}

interface MobileNavMenuProps {
  children: React.ReactNode;
  className?: string;
  isOpen: boolean;
  onClose: () => void;
}

export const Navbar = ({ children, className = "" }: NavbarProps) => {
  const ref = useRef<HTMLDivElement>(null);
  const { scrollY } = useScroll();
  const [visible, setVisible] = useState<boolean>(false);

  useMotionValueEvent(scrollY, "change", (latest) => {
    if (latest > 100) {
      setVisible(true);
    } else {
      setVisible(false);
    }
  });

  return (
    <motion.div ref={ref} className={`res-nav-wrapper ${className}`}>
      {React.Children.map(children, (child) =>
        React.isValidElement(child)
          ? React.cloneElement(child as React.ReactElement<{ visible?: boolean }>, { visible })
          : child
      )}
    </motion.div>
  );
};

export const NavBody = ({ children, className = "", visible }: NavBodyProps) => {
  return (
    <motion.div
      animate={{
        backdropFilter: visible ? "blur(10px)" : "none",
        boxShadow: visible
          ? "0 0 24px rgba(34, 42, 53, 0.06), 0 1px 1px rgba(0, 0, 0, 0.05), 0 0 0 1px rgba(34, 42, 53, 0.04)"
          : "none",
        width: visible ? "40%" : "100%",
        y: visible ? 20 : 0,
      }}
      transition={{ type: "spring", stiffness: 200, damping: 50 }}
      style={{ minWidth: "700px" }}
      className={`res-nav-body ${visible ? "visible" : ""} ${className}`}
    >
      {children}
    </motion.div>
  );
};

export const NavItems = ({ items, className = "" }: NavItemsProps) => {
  // Items ke format ko {name, link} se {label, href} me convert kar diya GooeyNav ke liye
  const gooeyItems = items.map(item => ({ label: item.name, href: item.link }));

  return (
    <div className={`res-nav-items ${className}`}>
      <GooeyNav
        items={gooeyItems}
        particleCount={20}
        particleDistances={[120, 15]}
        particleR={150}
        initialActiveIndex={0}
        animationTime={800}
        timeVariance={400}
        colors={[1, 2, 3, 1, 2, 3, 1, 4]}
      />
    </div>
  );
};

export const MobileNav = ({ children, className = "", visible }: MobileNavProps) => {
  return (
    <motion.div
      animate={{
        backdropFilter: visible ? "blur(10px)" : "none",
        boxShadow: visible
          ? "0 0 24px rgba(34, 42, 53, 0.06), 0 1px 1px rgba(0, 0, 0, 0.05)"
          : "none",
        width: visible ? "90%" : "100%",
        paddingRight: visible ? "12px" : "0px",
        paddingLeft: visible ? "12px" : "0px",
        borderRadius: visible ? "8px" : "32px",
        y: visible ? 20 : 0,
      }}
      transition={{ type: "spring", stiffness: 200, damping: 50 }}
      className={`res-nav-mobile ${visible ? "visible" : ""} ${className}`}
    >
      {children}
    </motion.div>
  );
};

export const MobileNavHeader = ({ children, className = "" }: MobileNavHeaderProps) => {
  return <div className={`res-nav-mobile-header ${className}`}>{children}</div>;
};

export const MobileNavMenu = ({ children, className = "", isOpen }: MobileNavMenuProps) => {
  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          className={`res-nav-mobile-menu ${className}`}
        >
          {children}
        </motion.div>
      )}
    </AnimatePresence>
  );
};

export const MobileNavToggle = ({ isOpen, onClick }: { isOpen: boolean; onClick: () => void }) => {
  return isOpen ? (
    <IconX style={{ cursor: "pointer", color: "var(--text-h)" }} onClick={onClick} />
  ) : (
    <IconMenu2 style={{ cursor: "pointer", color: "var(--text-h)" }} onClick={onClick} />
  );
};

export const NavbarLogo = () => {
  return (
    <a href="/" className="res-nav-logo">
      <div className="owl-icon" aria-hidden="true" style={{ width: 44, height: 44 }}>
        <svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" style={{ width: '100%', height: '100%' }}>
          <circle cx="50" cy="50" r="50" fill="#1e3a8a" />
          <ellipse cx="50" cy="62" rx="20" ry="22" fill="white" />
          <circle cx="40" cy="44" r="11" fill="white" />
          <circle cx="60" cy="44" r="11" fill="white" />
          <circle cx="40" cy="44" r="5" fill="#1e3a8a" />
          <circle cx="60" cy="44" r="5" fill="#1e3a8a" />
          <circle cx="42" cy="42" r="1.5" fill="white" />
          <circle cx="62" cy="42" r="1.5" fill="white" />
          <polygon points="50,51 46,57 54,57" fill="#1e3a8a" />
          <polygon points="34,36 30,24 40,32" fill="white" />
          <polygon points="66,36 70,24 60,32" fill="white" />
          <ellipse cx="28" cy="66" rx="8" ry="14" fill="white" transform="rotate(-15 28 66)" />
          <ellipse cx="72" cy="66" rx="8" ry="14" fill="white" transform="rotate(15 72 66)" />
        </svg>
      </div>
      <span className="res-nav-logo-text">GitOwl</span>
    </a>
  );
};

export const NavbarButton = ({
  href,
  as: Tag = "a",
  children,
  className = "",
  variant = "primary",
  ...props
}: {
  href?: string;
  as?: React.ElementType;
  children: React.ReactNode;
  className?: string;
  variant?: "primary" | "secondary";
} & (React.ComponentPropsWithoutRef<"a"> | React.ComponentPropsWithoutRef<"button">)) => {
  return (
    <Tag
      href={href || undefined}
      className={`res-nav-btn res-nav-btn-${variant} ${className}`}
      {...props}
    >
      {children}
    </Tag>
  );
};
```


### `playground/web/src/components/ReviewOutput.tsx`

```tsx
import type { ReviewResponse } from "../api";

const SEVERITY_ICON: Record<string, string> = {
  error: "🔴",
  warning: "🟡",
  info: "🔵",
};

const RISK_ICON: Record<string, string> = {
  low: "✅",
  medium: "⚠️",
  high: "🚨",
};

function riskClass(risk: string): string {
  return risk.toLowerCase();
}

export function ReviewOutput({ result }: { result: ReviewResponse }) {
  const rc = riskClass(result.risk);
  return (
    <div className={`result result--${rc}`}>
      {/* ── Header row ── */}
      <div className="result-header">
        <div className="risk-pill-wrap">
          <span className={`risk-badge ${rc}`}>
            {RISK_ICON[rc] ?? "🔍"} {result.risk} Risk
          </span>
          <span className="stats">
            {result.files_changed} file{result.files_changed === 1 ? "" : "s"}
            &nbsp;·&nbsp;
            <span className="stat-add">+{result.added_lines}</span>
            /
            <span className="stat-del">-{result.removed_lines}</span>
          </span>
        </div>
      </div>

      {/* ── Summary ── */}
      <p className="summary">{result.summary}</p>

      {/* ── Findings ── */}
      <div className="findings">
        {result.findings.length === 0 ? (
          <div className="clean-box">
            <span className="clean-icon">✅</span>
            <span>No issues flagged — looks clean!</span>
          </div>
        ) : (
          <>
            <div className="findings-header">
              Findings
              <span className="findings-count">{result.findings.length}</span>
            </div>
            {result.findings.map((f, i) => {
              const sev = f.severity?.toLowerCase() ?? "info";
              return (
                <div className={`finding finding--${sev}`} key={i}>
                  <div className="finding-top">
                    <span className="finding-icon">{SEVERITY_ICON[sev] ?? "•"}</span>
                    <span className="finding-title">{f.title}</span>
                    {f.file && (
                      <span className="finding-location">
                        {f.file}
                        {f.line ? `:${f.line}` : ""}
                      </span>
                    )}
                  </div>
                  <p className="finding-message">{f.message}</p>
                  {f.suggestion && (
                    <pre className="suggestion">
                      <div className="suggestion-label">💡 Suggested fix</div>
                      {f.suggestion}
                    </pre>
                  )}
                </div>
              );
            })}
          </>
        )}
      </div>
    </div>
  );
}
```


### `playground/web/src/components/Screenshot.tsx`

```tsx
import { useState } from "react";

export function Screenshot() {
  const [failed, setFailed] = useState(false);

  // Agar screenshot load nahi hua toh poora section hide kar diya hai taaki broken image na dikhe
  if (failed) return null;

  return (
    <section className="shot">
      <h2>This is what your team sees</h2>
      <p className="shot-sub">A real GitOwl review, posted straight onto a pull request.</p>
      <div className="shot-frame">
        <img
          src="/pr-review.png"
          alt="A GitOwl review comment on a GitHub pull request, showing a risk badge and findings"
          loading="lazy"
          onError={() => setFailed(true)}
        />
      </div>
    </section>
  );
}
```


### `playground/web/src/components/ScrollFloat.css`

```css
.scroll-float {
  overflow: hidden;
  margin: 0;
}

.scroll-float-text {
  display: inline-block;
  font-weight: 900;
  text-align: center;
  line-height: 1.15;
}

.char {
  display: inline-block;
}
```


### `playground/web/src/components/ScrollFloat.tsx`

```tsx
import { useEffect, useMemo, useRef } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import "./ScrollFloat.css";

gsap.registerPlugin(ScrollTrigger);

type ScrollFloatProps = {
  children: React.ReactNode;
  scrollContainerRef?: React.RefObject<HTMLElement>;
  containerClassName?: string;
  textClassName?: string;
  animationDuration?: number;
  ease?: string;
  scrollStart?: string;
  stagger?: number;
};

export default function ScrollFloat({
  children,
  scrollContainerRef,
  containerClassName = "",
  textClassName = "",
  animationDuration = 0.8,
  ease = "back.out(1.4)",
  scrollStart = "top 85%",
  stagger = 0.03,
}: ScrollFloatProps) {
  const containerRef = useRef<HTMLHeadingElement>(null);

  const splitText = useMemo(() => {
    const text = (typeof children === "string" ? children : "").trim();
    return text.split("").map((char, index) => (
      <span className="char" key={index}>
        {char === " " ? "\u00A0" : char}
      </span>
    ));
  }, [children]);

  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;

    const scroller =
      scrollContainerRef?.current ? scrollContainerRef.current : window;

    const charElements = el.querySelectorAll(".char");

    // Flash rokne ke liye initially invisible rakha hai
    gsap.set(charElements, { opacity: 0, yPercent: 60, scaleY: 1.4, scaleX: 0.85, transformOrigin: "50% 0%" });

    const ctx = gsap.context(() => {
      gsap.to(charElements, {
        duration: animationDuration,
        ease,
        opacity: 1,
        yPercent: 0,
        scaleY: 1,
        scaleX: 1,
        stagger,
        scrollTrigger: {
          trigger: el,
          scroller,
          start: scrollStart,
          // Ek baar trigger hoke visible rahega (no scrub)
          toggleActions: "play none none none",
          once: true,
        },
      });
    }, el);

    // Fonts aur images load hone ke baad ScrollTrigger wapas refresh kiya hai taaki positions sahi rahein
    const timeoutId = setTimeout(() => {
      ScrollTrigger.refresh();
    }, 300);

    return () => {
      clearTimeout(timeoutId);
      ctx.revert();
    };
  }, [scrollContainerRef, animationDuration, ease, scrollStart, stagger]);

  return (
    <h2 ref={containerRef} className={`scroll-float ${containerClassName}`}>
      <span className={`scroll-float-text ${textClassName}`}>{splitText}</span>
    </h2>
  );
}
```


### `playground/web/src/components/Setup.tsx`

```tsx
import { motion } from "motion/react";
import GlitchText from "./GlitchText";
import { ShimmerButton } from "./ShimmerButton";
import { IconLogin, IconPlugConnected, IconGitPullRequest } from "@tabler/icons-react";

export function Setup() {
  const steps = [
    {
      icon: <IconLogin size={32} stroke={1.5} color="#8ab4ff" />,
      title: "Sign in",
      description: "Log into the GitOwl Dashboard using your GitHub account."
    },
    {
      icon: <IconPlugConnected size={32} stroke={1.5} color="#8ab4ff" />,
      title: "Install the App",
      description: "Click 'Connect Repository' and authorize GitOwl on your chosen repos."
    },
    {
      icon: <IconGitPullRequest size={32} stroke={1.5} color="#8ab4ff" />,
      title: "Open a Pull Request",
      description: "GitOwl automatically reviews the code and posts a professional, structured comment."
    }
  ];

  return (
    <section className="setup" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
      <GlitchText
        speed={1}
        enableShadows={true}
        enableOnHover={false}
        className="setup-heading"
      >
        Install in seconds
      </GlitchText>
      <p style={{ textAlign: 'center', maxWidth: '600px', margin: '0 auto 3rem auto', color: '#9ca3af' }}>
        GitOwl is a GitHub App. There's no python package to install, and no workflow files to maintain. Just 3 clicks:
      </p>
      
      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', 
        gap: '2rem', 
        width: '100%', 
        maxWidth: '1000px',
        marginBottom: '4rem' 
      }}>
        {steps.map((step, index) => (
          <motion.div 
            key={index}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: index * 0.15, duration: 0.5 }}
            style={{
              background: 'rgba(30, 41, 59, 0.4)',
              border: '1px solid rgba(255,255,255,0.1)',
              borderRadius: '16px',
              padding: '2rem',
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              textAlign: 'center',
              boxShadow: '0 10px 30px -10px rgba(0,0,0,0.5)',
              backdropFilter: 'blur(10px)'
            }}
          >
            <div style={{
              background: 'rgba(138, 180, 255, 0.1)',
              padding: '1rem',
              borderRadius: '50%',
              marginBottom: '1.5rem'
            }}>
              {step.icon}
            </div>
            <h3 style={{ fontSize: '1.25rem', fontWeight: 600, color: '#f8fafc', marginBottom: '0.75rem', marginTop: 0 }}>
              {index + 1}. {step.title}
            </h3>
            <p style={{ color: '#94a3b8', margin: 0, lineHeight: 1.5, fontSize: '0.95rem' }}>
              {step.description}
            </p>
          </motion.div>
        ))}
      </div>

      <div style={{ display: 'flex', justifyContent: 'center' }}>
        <ShimmerButton 
          href="https://gitowl-dashboard.vercel.app" 
          background="#2ea043" 
          shimmerColor="#3fb950"
        >
          Sign in to GitHub
        </ShimmerButton>
      </div>
    </section>
  );
}
```


### `playground/web/src/components/ShimmerButton.css`

```css
.shimmer-button {
  --speed: 2.4s;
  --cut: 0.18em;
  position: relative;
  z-index: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  white-space: nowrap;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  padding: 12px 26px;
  color: #fff;
  font-weight: 600;
  font-size: 15px;
  text-decoration: none;
  cursor: pointer;
  background: var(--shimmer-bg);
  transform: translateZ(0);
  transition: transform 0.3s ease;
}

.shimmer-button:active {
  transform: translateY(1px);
}

/* Rotating conic-gradient spark that rides the perimeter. */
.shimmer-spark {
  position: absolute;
  inset: 0;
  z-index: -30;
  overflow: visible;
  filter: blur(3px) brightness(1.3);
  container-type: size;
}

.shimmer-spark-inner {
  position: absolute;
  inset: 0;
  aspect-ratio: 1;
  height: 100cqh;
  animation: shimmer-slide var(--speed) ease-in-out infinite alternate;
}

.shimmer-spark-inner::before {
  content: "";
  position: absolute;
  inset: -100%;
  width: auto;
  animation: shimmer-spin calc(var(--speed) * 2) infinite linear;
  background: conic-gradient(
    from calc(270deg - (90deg * 0.5)),
    transparent 0,
    var(--shimmer-color) 90deg,
    transparent 90deg
  );
}

/* Opaque inner mask so only the thin perimeter shows. */
.shimmer-backdrop {
  position: absolute;
  inset: var(--cut);
  z-index: -20;
  border-radius: 999px;
  background: var(--shimmer-bg);
}

.shimmer-label {
  position: relative;
  z-index: 1;
}

@keyframes shimmer-slide {
  to {
    transform: translate(calc(100cqw - 100%), 0);
  }
}

@keyframes shimmer-spin {
  0% {
    transform: rotate(0);
  }
  15%,
  35% {
    transform: rotate(90deg);
  }
  65%,
  85% {
    transform: rotate(270deg);
  }
  100% {
    transform: rotate(360deg);
  }
}

@media (prefers-reduced-motion: reduce) {
  .shimmer-spark-inner,
  .shimmer-spark-inner::before {
    animation: none;
  }
}
```


### `playground/web/src/components/ShimmerButton.tsx`

```tsx
import type { CSSProperties, ReactNode } from "react";
import "./ShimmerButton.css";

interface ShimmerButtonProps {
  children: ReactNode;
  href?: string;
  onClick?: () => void;
  shimmerColor?: string;
  background?: string;
  className?: string;
}

/**
 * A button with a shimmering light that travels around the perimeter.
 * Adapted (plain CSS, no Tailwind) from magicui's shimmer-button.
 */
export function ShimmerButton({
  children,
  href,
  onClick,
  shimmerColor = "#ffffff",
  background = "#1e3a8a",
  className = "",
}: ShimmerButtonProps) {
  const style = {
    "--shimmer-color": shimmerColor,
    "--shimmer-bg": background,
  } as CSSProperties;

  const inner = (
    <>
      <span className="shimmer-spark" aria-hidden="true">
        <span className="shimmer-spark-inner" />
      </span>
      <span className="shimmer-label">{children}</span>
      <span className="shimmer-backdrop" aria-hidden="true" />
    </>
  );

  if (href) {
    return (
      <a
        href={href}
        target="_blank"
        rel="noreferrer"
        className={`shimmer-button ${className}`}
        style={style}
      >
        {inner}
      </a>
    );
  }
  return (
    <button type="button" onClick={onClick} className={`shimmer-button ${className}`} style={style}>
      {inner}
    </button>
  );
}
```


### `playground/web/src/components/Shuffle.css`

```css
.shuffle-parent {
  display: inline-block;
  white-space: normal;
  word-wrap: break-word;
  will-change: transform;
  line-height: 1.15;
  visibility: hidden;
}

.shuffle-parent.is-ready {
  visibility: visible;
}

.shuffle-char {
  line-height: 1;
  display: inline-block;
  text-align: center;
}
```


### `playground/web/src/components/Shuffle.tsx`

```tsx
import React, { useRef, useEffect, useState, useMemo } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { SplitText as GSAPSplitText } from "gsap/SplitText";
import { useGSAP } from "@gsap/react";
import "./Shuffle.css";

gsap.registerPlugin(ScrollTrigger, GSAPSplitText, useGSAP);

type ShuffleProps = {
  text: string;
  className?: string;
  style?: React.CSSProperties;
  shuffleDirection?: "left" | "right" | "up" | "down";
  duration?: number;
  maxDelay?: number;
  ease?: string;
  threshold?: number;
  rootMargin?: string;
  tag?: "h1" | "h2" | "h3" | "h4" | "h5" | "h6" | "p" | "span";
  textAlign?: React.CSSProperties["textAlign"];
  onShuffleComplete?: () => void;
  shuffleTimes?: number;
  animationMode?: "evenodd" | "random";
  loop?: boolean;
  loopDelay?: number;
  stagger?: number;
  scrambleCharset?: string;
  colorFrom?: string;
  colorTo?: string;
  triggerOnce?: boolean;
  respectReducedMotion?: boolean;
  triggerOnHover?: boolean;
};

const Shuffle = ({
  text,
  className = "",
  style = {},
  shuffleDirection = "right",
  duration = 0.35,
  maxDelay = 0,
  ease = "power3.out",
  threshold = 0.1,
  rootMargin = "-100px",
  tag = "p",
  textAlign = "center",
  onShuffleComplete,
  shuffleTimes = 1,
  animationMode = "evenodd",
  loop = false,
  loopDelay = 0,
  stagger = 0.03,
  scrambleCharset = "",
  colorFrom,
  colorTo,
  triggerOnce = true,
  respectReducedMotion = true,
  triggerOnHover = true,
}: ShuffleProps) => {
  const ref = useRef<HTMLElement>(null);
  const [fontsLoaded, setFontsLoaded] = useState(false);
  const [ready, setReady] = useState(false);

  const splitRef = useRef<InstanceType<typeof GSAPSplitText> | null>(null);
  const wrappersRef = useRef<HTMLSpanElement[]>([]);
  const tlRef = useRef<gsap.core.Timeline | null>(null);
  const playingRef = useRef(false);
  const hoverHandlerRef = useRef<(() => void) | null>(null);

  useEffect(() => {
    if ("fonts" in document) {
      if (document.fonts.status === "loaded") setFontsLoaded(true);
      else document.fonts.ready.then(() => setFontsLoaded(true));
    } else setFontsLoaded(true);
  }, []);

  const scrollTriggerStart = useMemo(() => {
    const startPct = (1 - threshold) * 100;
    const mm = /^(-?\d+(?:\.\d+)?)(px|em|rem|%)?$/.exec(rootMargin || "");
    const mv = mm ? parseFloat(mm[1]) : 0;
    const mu = mm ? mm[2] || "px" : "px";
    const sign = mv === 0 ? "" : mv < 0 ? `-=${Math.abs(mv)}${mu}` : `+=${mv}${mu}`;
    return `top ${startPct}%${sign}`;
  }, [threshold, rootMargin]);

  useGSAP(
    () => {
      if (!ref.current || !text || !fontsLoaded) return;
      if (
        respectReducedMotion &&
        window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches
      ) {
        setReady(true);
        onShuffleComplete?.();
        return;
      }

      const el = ref.current;
      const start = scrollTriggerStart;

      const removeHover = () => {
        if (hoverHandlerRef.current && ref.current) {
          ref.current.removeEventListener("mouseenter", hoverHandlerRef.current);
          hoverHandlerRef.current = null;
        }
      };

      const teardown = () => {
        if (tlRef.current) { tlRef.current.kill(); tlRef.current = null; }
        wrappersRef.current.forEach((wrap) => {
          const inner = wrap.firstElementChild;
          const orig = inner?.querySelector('[data-orig="1"]') as HTMLElement | null;
          if (orig && wrap.parentNode) wrap.parentNode.replaceChild(orig, wrap);
        });
        wrappersRef.current = [];
        try { splitRef.current?.revert(); } catch { /* noop */ }
        splitRef.current = null;
        playingRef.current = false;
      };

      const build = () => {
        teardown();
        splitRef.current = new GSAPSplitText(el, {
          type: "chars",
          charsClass: "shuffle-char",
          wordsClass: "shuffle-word",
          linesClass: "shuffle-line",
          smartWrap: true,
          reduceWhiteSpace: false,
        });

        const chars = splitRef.current.chars || [];
        wrappersRef.current = [];
        const rolls = Math.max(1, Math.floor(shuffleTimes));
        const rand = (set: string) => set.charAt(Math.floor(Math.random() * set.length)) || "";

        chars.forEach((ch) => {
          const parent = ch.parentElement;
          if (!parent) return;
          const w = Math.ceil(ch.getBoundingClientRect().width) + 1;
          const h = ch.getBoundingClientRect().height;
          if (!w) return;

          const wrap = document.createElement("span") as HTMLSpanElement;
          Object.assign(wrap.style, {
            display: "inline-block", overflow: "hidden",
            width: w + "px",
            height: shuffleDirection === "up" || shuffleDirection === "down" ? h + "px" : "auto",
            verticalAlign: "bottom",
          });

          const inner = document.createElement("span");
          Object.assign(inner.style, {
            display: "inline-block",
            whiteSpace: shuffleDirection === "up" || shuffleDirection === "down" ? "normal" : "nowrap",
            willChange: "transform",
          });

          parent.insertBefore(wrap, ch);
          wrap.appendChild(inner);

          const firstOrig = ch.cloneNode(true) as HTMLElement;
          Object.assign(firstOrig.style, {
            display: shuffleDirection === "up" || shuffleDirection === "down" ? "block" : "inline-block",
            width: w + "px", textAlign: "center",
          });

          ch.setAttribute("data-orig", "1");
          Object.assign((ch as HTMLElement).style, {
            display: shuffleDirection === "up" || shuffleDirection === "down" ? "block" : "inline-block",
            width: w + "px", textAlign: "center",
          });

          inner.appendChild(firstOrig);
          for (let k = 0; k < rolls; k++) {
            const c = ch.cloneNode(true) as HTMLElement;
            if (scrambleCharset) c.textContent = rand(scrambleCharset);
            Object.assign(c.style, {
              display: shuffleDirection === "up" || shuffleDirection === "down" ? "block" : "inline-block",
              width: w + "px", textAlign: "center",
            });
            inner.appendChild(c);
          }
          inner.appendChild(ch);

          const steps = rolls + 1;
          if (shuffleDirection === "right" || shuffleDirection === "down") {
            const firstCopy = inner.firstElementChild;
            const real = inner.lastElementChild;
            if (real) inner.insertBefore(real, inner.firstChild);
            if (firstCopy) inner.appendChild(firstCopy);
          }

          let startX = 0, finalX = 0, startY = 0, finalY = 0;
          if (shuffleDirection === "right") { startX = -steps * w; finalX = 0; }
          else if (shuffleDirection === "left") { startX = 0; finalX = -steps * w; }
          else if (shuffleDirection === "down") { startY = -steps * h; finalY = 0; }
          else if (shuffleDirection === "up") { startY = 0; finalY = -steps * h; }

          if (shuffleDirection === "left" || shuffleDirection === "right") {
            gsap.set(inner, { x: startX, y: 0, force3D: true });
            inner.setAttribute("data-start-x", String(startX));
            inner.setAttribute("data-final-x", String(finalX));
          } else {
            gsap.set(inner, { x: 0, y: startY, force3D: true });
            inner.setAttribute("data-start-y", String(startY));
            inner.setAttribute("data-final-y", String(finalY));
          }

          if (colorFrom) inner.style.color = colorFrom;
          wrappersRef.current.push(wrap);
        });
      };

      const inners = () => wrappersRef.current.map((w) => w.firstElementChild as HTMLElement);

      const play = () => {
        const strips = inners();
        if (!strips.length) return;
        playingRef.current = true;
        const isVertical = shuffleDirection === "up" || shuffleDirection === "down";

        const tl = gsap.timeline({
          smoothChildTiming: true,
          repeat: loop ? -1 : 0,
          repeatDelay: loop ? loopDelay : 0,
          onRepeat: () => {
            if (isVertical) gsap.set(strips, { y: (_i, t) => parseFloat(t.getAttribute("data-start-y") || "0") });
            else gsap.set(strips, { x: (_i, t) => parseFloat(t.getAttribute("data-start-x") || "0") });
            onShuffleComplete?.();
          },
          onComplete: () => {
            playingRef.current = false;
            if (!loop) {
              wrappersRef.current.forEach((w) => {
                const strip = w.firstElementChild as HTMLElement;
                if (!strip) return;
                const real = strip.querySelector('[data-orig="1"]') as HTMLElement;
                if (real) { strip.replaceChildren(real); strip.style.transform = "none"; }
              });
              if (colorTo) gsap.set(strips, { color: colorTo });
              onShuffleComplete?.();
              armHover();
            }
          },
        });

        const addTween = (targets: HTMLElement[], at: number | string) => {
          const vars: gsap.TweenVars = { duration, ease, force3D: true, stagger: animationMode === "evenodd" ? stagger : 0 };
          if (isVertical) vars.y = (_i: number, t: HTMLElement) => parseFloat(t.getAttribute("data-final-y") || "0");
          else vars.x = (_i: number, t: HTMLElement) => parseFloat(t.getAttribute("data-final-x") || "0");
          tl.to(targets, vars, at);
          if (colorFrom && colorTo) tl.to(targets, { color: colorTo, duration, ease }, at);
        };

        if (animationMode === "evenodd") {
          const odd = strips.filter((_, i) => i % 2 === 1);
          const even = strips.filter((_, i) => i % 2 === 0);
          const oddTotal = duration + Math.max(0, odd.length - 1) * stagger;
          const evenStart = odd.length ? oddTotal * 0.7 : 0;
          if (odd.length) addTween(odd, 0);
          if (even.length) addTween(even, evenStart);
        } else {
          strips.forEach((strip) => {
            const d = Math.random() * maxDelay;
            const vars: gsap.TweenVars = { duration, ease, force3D: true };
            if (isVertical) vars.y = parseFloat(strip.getAttribute("data-final-y") || "0");
            else vars.x = parseFloat(strip.getAttribute("data-final-x") || "0");
            tl.to(strip, vars, d);
          });
        }
        tlRef.current = tl;
      };

      const armHover = () => {
        if (!triggerOnHover || !ref.current) return;
        removeHover();
        const handler = () => {
          if (playingRef.current) return;
          build();
          play();
        };
        hoverHandlerRef.current = handler;
        ref.current.addEventListener("mouseenter", handler);
      };

      const create = () => { build(); play(); armHover(); setReady(true); };

      const st = ScrollTrigger.create({ trigger: el, start, once: triggerOnce, onEnter: create });

      return () => { st.kill(); removeHover(); teardown(); setReady(false); };
    },
    {
      dependencies: [text, duration, maxDelay, ease, scrollTriggerStart, fontsLoaded,
        shuffleDirection, shuffleTimes, animationMode, loop, loopDelay, stagger,
        scrambleCharset, colorFrom, colorTo, triggerOnce, respectReducedMotion, triggerOnHover, onShuffleComplete],
      scope: ref,
    }
  );

  const commonStyle = useMemo(() => ({ textAlign, ...style }), [textAlign, style]);
  const classes = useMemo(() => `shuffle-parent ${ready ? "is-ready" : ""} ${className}`, [ready, className]);
  return React.createElement(tag, { ref, className: classes, style: commonStyle }, text);
};

export default Shuffle;
```


### `playground/web/src/components/SpotlightCard.css`

```css
.card-spotlight {
  position: relative;
  border-radius: 12px;
  border: 1px solid var(--border, #1e293b);
  background-color: var(--bg, #0d1117);
  padding: 20px;
  overflow: hidden;
  --mouse-x: 50%;
  --mouse-y: 50%;
  --spotlight-color: rgba(99, 102, 241, 0.08);
  transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}

/* Spotlight radial under the cursor */
.card-spotlight::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: radial-gradient(circle at var(--mouse-x) var(--mouse-y), var(--spotlight-color), transparent 80%);
  opacity: 0;
  transition: opacity 0.4s ease;
  pointer-events: none;
  z-index: 0;
}

/* Diagonal shine sweep on hover */
.card-spotlight::after {
  content: '';
  position: absolute;
  top: -60%;
  left: -80%;
  width: 60%;
  height: 220%;
  background: linear-gradient(
    105deg,
    transparent 20%,
    rgba(255, 255, 255, 0.06) 50%,
    transparent 80%
  );
  transform: skewX(-15deg);
  transition: left 0.55s ease;
  pointer-events: none;
  z-index: 1;
}

.card-spotlight:hover {
  transform: translateY(-4px);
  border-color: rgba(99, 102, 241, 0.4);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.4), 0 0 0 1px rgba(99, 102, 241, 0.1);
}

.card-spotlight:hover::before,
.card-spotlight:focus-within::before {
  opacity: 1;
}

.card-spotlight:hover::after {
  left: 130%;
}

/* Ensure card content sits above the pseudo-elements */
.card-spotlight > * {
  position: relative;
  z-index: 2;
}
```


### `playground/web/src/components/SpotlightCard.tsx`

```tsx
import { useRef } from 'react';
import type { ReactNode } from 'react';
import './SpotlightCard.css';

type SpotlightCardProps = {
  children: ReactNode;
  className?: string;
  spotlightColor?: string;
};

const SpotlightCard = ({ children, className = '', spotlightColor = 'rgba(99, 102, 241, 0.15)' }: SpotlightCardProps) => {
  const divRef = useRef<HTMLDivElement>(null);

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    if (!divRef.current) return;
    const rect = divRef.current.getBoundingClientRect();
    divRef.current.style.setProperty('--mouse-x', `${e.clientX - rect.left}px`);
    divRef.current.style.setProperty('--mouse-y', `${e.clientY - rect.top}px`);
    divRef.current.style.setProperty('--spotlight-color', spotlightColor);
  };

  return (
    <div ref={divRef} onMouseMove={handleMouseMove} className={`card-spotlight ${className}`}>
      {children}
    </div>
  );
};

export default SpotlightCard;
```


### `playground/web/src/components/TextType.css`

```css
.text-type {
  display: inline;
  white-space: pre-wrap;
}

.text-type__cursor {
  margin-left: 0.1rem;
  display: inline-block;
  opacity: 1;
  color: var(--accent, #6366f1);
}

.text-type__cursor--hidden {
  display: none;
}
```


### `playground/web/src/components/TextType.tsx`

```tsx
import { useEffect, useRef, useState, createElement, useMemo, useCallback } from 'react';
import type { ElementType } from 'react';
import { gsap } from 'gsap';
import './TextType.css';

type TextTypeProps = {
  text: string | string[];
  as?: ElementType;
  typingSpeed?: number;
  initialDelay?: number;
  pauseDuration?: number;
  deletingSpeed?: number;
  loop?: boolean;
  className?: string;
  showCursor?: boolean;
  hideCursorWhileTyping?: boolean;
  cursorCharacter?: string;
  cursorClassName?: string;
  cursorBlinkDuration?: number;
  textColors?: string[];
  variableSpeed?: { min: number; max: number };
  onSentenceComplete?: (sentence: string, index: number) => void;
  startOnVisible?: boolean;
  reverseMode?: boolean;
};

const TextType = ({
  text,
  as: Component = 'span' as ElementType,
  typingSpeed = 50,
  initialDelay = 0,
  pauseDuration = 2000,
  deletingSpeed = 30,
  loop = true,
  className = '',
  showCursor = true,
  hideCursorWhileTyping = false,
  cursorCharacter = '|',
  cursorClassName = '',
  cursorBlinkDuration = 0.5,
  textColors = [],
  variableSpeed,
  onSentenceComplete,
  startOnVisible = false,
  reverseMode = false,
}: TextTypeProps) => {
  const [displayedText, setDisplayedText] = useState('');
  const [currentCharIndex, setCurrentCharIndex] = useState(0);
  const [isDeleting, setIsDeleting] = useState(false);
  const [currentTextIndex, setCurrentTextIndex] = useState(0);
  const [isVisible, setIsVisible] = useState(!startOnVisible);
  const cursorRef = useRef<HTMLSpanElement>(null);
  const containerRef = useRef<HTMLElement>(null);

  const textArray = useMemo(() => (Array.isArray(text) ? text : [text]), [text]);

  const getRandomSpeed = useCallback(() => {
    if (!variableSpeed) return typingSpeed;
    const { min, max } = variableSpeed;
    return Math.random() * (max - min) + min;
  }, [variableSpeed, typingSpeed]);

  const getCurrentTextColor = () => {
    if (textColors.length === 0) return 'inherit';
    return textColors[currentTextIndex % textColors.length];
  };

  useEffect(() => {
    if (!startOnVisible || !containerRef.current) return;
    const observer = new IntersectionObserver(
      entries => { entries.forEach(e => { if (e.isIntersecting) setIsVisible(true); }); },
      { threshold: 0.1 }
    );
    observer.observe(containerRef.current);
    return () => observer.disconnect();
  }, [startOnVisible]);

  useEffect(() => {
    if (showCursor && cursorRef.current) {
      gsap.set(cursorRef.current, { opacity: 1 });
      gsap.to(cursorRef.current, { opacity: 0, duration: cursorBlinkDuration, repeat: -1, yoyo: true, ease: 'power2.inOut' });
    }
  }, [showCursor, cursorBlinkDuration]);

  useEffect(() => {
    if (!isVisible) return;
    let timeout: ReturnType<typeof setTimeout>;
    const currentText = textArray[currentTextIndex];
    const processedText = reverseMode ? currentText.split('').reverse().join('') : currentText;

    const executeTypingAnimation = () => {
      if (isDeleting) {
        if (displayedText === '') {
          setIsDeleting(false);
          if (currentTextIndex === textArray.length - 1 && !loop) return;
          if (onSentenceComplete) onSentenceComplete(textArray[currentTextIndex], currentTextIndex);
          setCurrentTextIndex(prev => (prev + 1) % textArray.length);
          setCurrentCharIndex(0);
          timeout = setTimeout(() => {}, pauseDuration);
        } else {
          timeout = setTimeout(() => { setDisplayedText(prev => prev.slice(0, -1)); }, deletingSpeed);
        }
      } else {
        if (currentCharIndex < processedText.length) {
          timeout = setTimeout(() => {
            setDisplayedText(prev => prev + processedText[currentCharIndex]);
            setCurrentCharIndex(prev => prev + 1);
          }, variableSpeed ? getRandomSpeed() : typingSpeed);
        } else if (textArray.length >= 1) {
          if (!loop && currentTextIndex === textArray.length - 1) return;
          timeout = setTimeout(() => { setIsDeleting(true); }, pauseDuration);
        }
      }
    };

    if (currentCharIndex === 0 && !isDeleting && displayedText === '') {
      timeout = setTimeout(executeTypingAnimation, initialDelay);
    } else {
      executeTypingAnimation();
    }
    return () => clearTimeout(timeout);
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentCharIndex, displayedText, isDeleting, typingSpeed, deletingSpeed, pauseDuration, textArray, currentTextIndex, loop, initialDelay, isVisible, reverseMode, variableSpeed, onSentenceComplete]);

  const shouldHideCursor = hideCursorWhileTyping && (currentCharIndex < textArray[currentTextIndex].length || isDeleting);

  return createElement(
    Component,
    { ref: containerRef, className: `text-type ${className}` },
    createElement('span', { className: 'text-type__content', style: { color: getCurrentTextColor() || 'inherit' } }, displayedText),
    showCursor && createElement('span', { ref: cursorRef, className: `text-type__cursor ${cursorClassName} ${shouldHideCursor ? 'text-type__cursor--hidden' : ''}` }, cursorCharacter)
  );
};

export default TextType;
```


### `playground/web/src/floatingCursor.ts`

```ts
type CursorOptions = {
  size?: number;
  color?: string;
  borderWidth?: number;
  ease?: number;
  hoverScale?: number;
  clickScale?: number;
  zIndex?: number;
  showDefaultCursor?: boolean;
  hoverSelectors?: string[];
};

export function initFloatingCursor(opts: CursorOptions = {}) {
  const options: Required<CursorOptions> = {
    size: opts.size ?? 36,
    color: opts.color ?? "rgba(255,255,255,0.85)",
    borderWidth: opts.borderWidth ?? 1.5,
    ease: Math.min(Math.max(opts.ease ?? 0.18, 0.02), 1),
    hoverScale: opts.hoverScale ?? 1.4,
    clickScale: opts.clickScale ?? 0.85,
    zIndex: opts.zIndex ?? 9999,
    showDefaultCursor: opts.showDefaultCursor ?? false,
    hoverSelectors: opts.hoverSelectors ?? [],
  };

  const el = document.createElement("div");
  el.className = "floating-cursor";
  el.style.setProperty("--fc-size", `${options.size}px`);
  el.style.setProperty("--fc-color", options.color);
  el.style.setProperty("--fc-border", `${options.borderWidth}px`);
  el.style.setProperty("--fc-z", `${options.zIndex}`);
  el.style.setProperty("--fc-hover-scale", `${options.hoverScale}`);
  el.style.setProperty("--fc-click-scale", `${options.clickScale}`);
  el.style.pointerEvents = "none";

  const ring = document.createElement("span");
  ring.className = "fc-ring";
  el.appendChild(ring);

  const dot = document.createElement("span");
  dot.className = "fc-dot";
  el.appendChild(dot);

  document.documentElement.appendChild(el);

  const originalCursor = document.documentElement.style.cursor;
  if (!options.showDefaultCursor) {
    document.documentElement.style.cursor = "none";
  }

  let targetX = window.innerWidth / 2;
  let targetY = window.innerHeight / 2;
  let x = targetX;
  let y = targetY;
  let raf = 0;
  let isHover = false;

  function onMove(e: PointerEvent) {
    targetX = e.clientX;
    targetY = e.clientY;
    el.classList.remove("fc-hidden");
    updateHoverState(e.clientX, e.clientY);
  }

  function updateHoverState(cx: number, cy: number) {
    const node = document.elementFromPoint(cx, cy) as HTMLElement | null;
    const selectors = [
      "a[href]",
      "button",
      "input",
      "textarea",
      "select",
      '[role="button"]',
      "[data-cursor-hover]",
      ...options.hoverSelectors,
    ].join(",");
    const newHover = !!(node?.closest?.(selectors));
    if (newHover !== isHover) {
      isHover = newHover;
      el.classList.toggle("fc-hover", isHover);
    }
  }

  function onDown() {
    el.classList.add("fc-pressed");
  }
  function onUp() {
    el.classList.remove("fc-pressed");
  }
  function onLeave() {
    el.classList.add("fc-hidden");
  }

  function loop() {
    x += (targetX - x) * options.ease;
    y += (targetY - y) * options.ease;
    el.style.transform = `translate3d(${x}px, ${y}px, 0) translate(-50%, -50%)`;
    raf = requestAnimationFrame(loop);
  }

  raf = requestAnimationFrame(loop);
  window.addEventListener("pointermove", onMove, { passive: true });
  window.addEventListener("pointerdown", onDown, { passive: true });
  window.addEventListener("pointerup", onUp, { passive: true });
  window.addEventListener("pointerleave", onLeave, { passive: true });
  window.addEventListener("blur", onLeave);

  return {
    destroy() {
      cancelAnimationFrame(raf);
      window.removeEventListener("pointermove", onMove);
      window.removeEventListener("pointerdown", onDown);
      window.removeEventListener("pointerup", onUp);
      window.removeEventListener("pointerleave", onLeave);
      window.removeEventListener("blur", onLeave);
      el.parentElement?.removeChild(el);
      document.documentElement.style.cursor = originalCursor ?? "";
    },
  };
}
```


### `playground/web/src/index.css`

```css
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

:root {
  --text: #94a3b8;
  --text-h: #f1f5f9;
  --bg: #0d1117;
  --border: #1e2a3a;
  --code-bg: #131c28;
  --accent: #3b82f6;
  --accent-light: #60a5fa;
  --accent-bg: rgba(59, 130, 246, 0.12);
  --accent-border: rgba(59, 130, 246, 0.35);
  --shadow:
    rgba(0, 0, 0, 0.5) 0 10px 15px -3px, rgba(0, 0, 0, 0.3) 0 4px 6px -2px;

  --risk-low: #4ade80;
  --risk-low-bg: rgba(74, 222, 128, 0.12);
  --risk-medium: #fbbf24;
  --risk-medium-bg: rgba(251, 191, 36, 0.12);
  --risk-high: #f87171;
  --risk-high-bg: rgba(248, 113, 113, 0.12);

  --sans: 'Inter', system-ui, 'Segoe UI', Roboto, sans-serif;
  --mono: ui-monospace, Consolas, monospace;

  font: 17px/145% var(--sans);
  color-scheme: dark;
  color: var(--text);
  background: var(--bg);
  font-synthesis: none;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  overflow-x: hidden;
  background-color: var(--bg);
}

/* ── Custom Cursor (ported from Hackathone-Arena) ── */
@media (pointer: fine) {

  /* Hide native cursor only on mouse devices */
  * {
    cursor: none !important;
  }
}

.custom-cursor-ring {
  position: fixed;
  top: 0;
  left: 0;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.5);
  pointer-events: none;
  z-index: 9999;
  mix-blend-mode: difference;
}

.custom-cursor-dot {
  position: fixed;
  top: 0;
  left: 0;
  width: 6px;
  height: 6px;
  background: white;
  border-radius: 50%;
  pointer-events: none;
  z-index: 10000;
  mix-blend-mode: difference;
}


/* ── Header ── */
.site-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 18px 24px;
  border-bottom: 1px solid var(--border);
  background: var(--bg);
  position: sticky;
  top: 0;
  z-index: 10;
  backdrop-filter: blur(8px);
}

.logo-row {
  display: flex;
  align-items: center;
  gap: 10px;
}

.owl-icon {
  width: 36px;
  height: 36px;
  flex-shrink: 0;
}

.owl-icon svg {
  width: 100%;
  height: 100%;
}

.site-name {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-h);
  letter-spacing: -0.3px;
}

.gh-link {
  font-size: 14px;
  font-weight: 500;
  color: var(--accent);
  text-decoration: none;
  padding: 6px 14px;
  border: 1px solid var(--accent-border);
  border-radius: 8px;
  transition: background 0.15s;
}

.gh-link:hover {
  background: var(--accent-bg);
}

/* ── Layout ── */
#root {
  width: 100%;
}

/* Smooth section transitions */
section {
  scroll-margin-top: 80px;
  position: relative;
}

/* Readable text sections get a max-width container */
.page-content {
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 48px 120px;
}

.page-content > div {
  margin-bottom: 160px;
}

.page-content > div:last-of-type {
  margin-bottom: 0;
}

@media (max-width: 720px) {
  .page-content {
    padding: 0 24px 96px;
  }
  
  section {
    min-height: auto !important;
    padding-top: 80px !important;
  }
  
  .hero {
    min-height: 100vh;
  }
}

h1,
h2,
h3 {
  font-family: var(--sans);
  font-weight: 700;
  color: var(--text-h);
  letter-spacing: -0.03em;
}

/* ScrollFloat heading sizes */
.how-heading,
.try-heading,
.setup-heading {
  font-size: clamp(2.4rem, 6vw, 4.5rem) !important;
  font-weight: 800 !important;
  color: var(--text-h);
  letter-spacing: -1px;
  white-space: normal;
  pointer-events: auto;
}

/* GlitchText pseudo-elements must match the page background exactly */
.setup-heading::before,
.setup-heading::after {
  background-color: var(--bg) !important;
}

.setup-heading {
  margin-bottom: 24px !important;
  color: #ffffff !important;
  white-space: nowrap !important;
  line-height: 1.1 !important;
  display: inline-block !important;
}



h1 {
  font-size: 44px;
  letter-spacing: -1px;
  line-height: 1.15;
  margin: 0 0 16px;
}

h2 {
  font-size: 22px;
  margin: 0 0 12px;
}

p {
  margin: 0 0 12px;
}

a {
  color: var(--accent);
}

.tagline {
  font-size: 18px;
  line-height: 1.6;
  color: var(--text);
  margin-bottom: 28px;
  max-width: 700px;
}

/* Hero heading — FuzzyText canvas wrapper */
.hero-h1-fuzzy {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  margin: 0 0 24px;
  width: 100%;
  gap: 0px;
}

.hero-h1-fuzzy canvas {
  display: block;
  max-width: 100%;
}

.hero {
  position: relative;
  width: 100%;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  margin-bottom: 0;
  scroll-margin-top: 0;
}

/* Orb: NOW full-bleed foreground, interactive */
.hero-orb {
  position: absolute;
  inset: 0;
  pointer-events: auto;
  /* hover kaam karega */
  opacity: 0.85;
  z-index: 0;
}

.hero-content {
  position: relative;
  z-index: 1;
  width: 100%;
  pointer-events: none;
  /* let orb catch pointer, buttons still work */
}

/* Restore pointer for interactive hero children */
.hero-content a,
.hero-content button {
  pointer-events: auto;
}

.hero-inner {
  max-width: 1080px;
  margin: 0 auto;
  padding: 88px 24px;
  text-align: center;
}

.hero-inner .tagline {
  max-width: 720px;
  margin-left: auto;
  margin-right: auto;
  justify-content: center;
}

.hero-inner .hero-actions {
  justify-content: center;
}

@media (prefers-reduced-motion: reduce) {
  .hero-orb {
    display: none;
  }
}

.hero .badge {
  display: inline-block;
  font-size: 12px;
  font-family: var(--mono);
  font-weight: 600;
  color: var(--accent);
  background: var(--accent-bg);
  border: 1px solid var(--accent-border);
  border-radius: 999px;
  padding: 4px 14px;
  margin-bottom: 20px;
  letter-spacing: 0.3px;
  text-transform: uppercase;
}

.hero-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.btn-primary {
  display: inline-block;
  font-weight: 600;
  font-size: 15px;
  text-decoration: none;
  border-radius: 8px;
  padding: 11px 22px;
  background: var(--accent);
  color: #fff;
  border: 1px solid var(--accent);
  transition: opacity 0.15s, transform 0.1s;
}

.btn-primary:hover {
  opacity: 0.88;
}

.btn-primary:active {
  transform: scale(0.98);
}

/* ── Code Editor Style Textarea ── */
.code-editor-wrapper {
  border: 1px solid #333333;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  background: #1e1e1e;
  margin-bottom: 20px;
}

.code-editor-header {
  background: #2d2d2d;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid #333333;
}

.editor-dots {
  display: flex;
  gap: 8px;
}

.editor-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  display: inline-block;
}

.editor-dot.red {
  background: #ff5f57;
}

.editor-dot.yellow {
  background: #febc2e;
}

.editor-dot.green {
  background: #28c840;
}

.editor-title {
  font-family: var(--mono);
  font-size: 12px;
  color: #888;
  flex: 1;
  text-align: center;
}

.diff-editor-container {
  position: relative;
  width: 100%;
  min-height: 400px;
  resize: vertical;
  overflow: hidden;
  background: #1e1e1e;
  background-image: 
    linear-gradient(to right, #252526 50px, transparent 50px),
    repeating-linear-gradient(
      to bottom,
      transparent,
      transparent 24px,
      rgba(255, 255, 255, 0.03) 24px,
      rgba(255, 255, 255, 0.03) 25px
    );
  background-size: 100% 100%, 100% 25px;
  background-position: 0 0, 0 16px;
  background-attachment: local, local;
}

.diff-editor-container textarea,
.diff-editor-container pre {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  margin: 0;
  padding: 16px 16px 16px 60px;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, Monaco, 'Courier New', monospace;
  font-size: 13px;
  line-height: 25px;
  border: none;
  white-space: pre;
  tab-size: 4;
}

.diff-editor-container textarea {
  color: transparent;
  caret-color: white;
  background: transparent;
  z-index: 2;
  resize: none;
  outline: none;
  box-shadow: none;
  overflow: auto;
}

.diff-editor-container textarea::placeholder {
  color: #6a737d;
  font-style: italic;
}

.diff-editor-container pre {
  color: #d4d4d4;
  z-index: 1;
  pointer-events: none;
  background: transparent;
  overflow: hidden;
}

/* Diff syntax highlighting colors */
.diff-line {
  display: block;
  min-height: 25px;
  margin-left: -60px;
  padding-left: 60px;
}

.diff-add {
  background-color: rgba(46, 160, 67, 0.15);
  color: #7ee787;
}

.diff-remove {
  background-color: rgba(248, 81, 73, 0.15);
  color: #ffa198;
}

.diff-meta {
  color: #79c0ff;
}

.diff-header {
  color: #8b949e;
  font-weight: bold;
}

/* Remove old textarea styles */
textarea {
  width: 100%;
  min-height: 260px;
  font-family: var(--mono);
  font-size: 13px;
  line-height: 145%;
  color: var(--text-h);
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px;
  resize: vertical;
  transition: border-color 0.15s;
}

textarea:focus {
  outline: none;
  border-color: var(--accent-light);
}

/* ── Buttons ── */
.actions {
  display: flex;
  gap: 12px;
  margin: 14px 0 32px;
  align-items: center;
}

button {
  font: inherit;
  font-weight: 600;
  font-size: 15px;
  border-radius: 8px;
  border: 1px solid var(--accent);
  padding: 10px 22px;
  cursor: pointer;
  background: var(--accent);
  color: #fff;
  transition: opacity 0.15s, transform 0.1s;
}

button:hover:not(:disabled) {
  opacity: 0.88;
}

button:active:not(:disabled) {
  transform: scale(0.98);
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

button.secondary {
  background: transparent;
  color: var(--text-h);
  border-color: var(--border);
}

/* ── Loading dots ── */
@keyframes blink {

  0%,
  80%,
  100% {
    opacity: 0;
  }

  40% {
    opacity: 1;
  }
}

.loading-dots span {
  animation: blink 1.2s infinite;
  display: inline-block;
}

.loading-dots span:nth-child(2) {
  animation-delay: 0.2s;
}

.loading-dots span:nth-child(3) {
  animation-delay: 0.4s;
}

/* ── Error / Result ── */
.result {
  border: 1px solid var(--border);
  border-radius: 14px;
  background: var(--bg);
  box-shadow: var(--shadow);
  overflow: hidden;
}

/* Colored top accent bar per risk level */
.result--low {
  border-top: 3px solid var(--risk-low);
}

.result--medium {
  border-top: 3px solid var(--risk-medium);
}

.result--high {
  border-top: 3px solid var(--risk-high);
}

.result-header {
  padding: 20px 24px 0;
}

.risk-pill-wrap {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
  margin-bottom: 16px;
}

.risk-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-weight: 700;
  font-size: 13px;
  letter-spacing: 0.3px;
  border-radius: 999px;
  padding: 6px 16px;
}

.risk-badge.low {
  color: var(--risk-low);
  background: var(--risk-low-bg);
  border: 1px solid var(--risk-low);
}

.risk-badge.medium {
  color: var(--risk-medium);
  background: var(--risk-medium-bg);
  border: 1px solid var(--risk-medium);
}

.risk-badge.high {
  color: var(--risk-high);
  background: var(--risk-high-bg);
  border: 1px solid var(--risk-high);
}

.stats {
  font-family: var(--mono);
  font-size: 13px;
  color: var(--text);
}

.stat-add {
  color: var(--risk-low);
  font-weight: 600;
}

.stat-del {
  color: var(--risk-high);
  font-weight: 600;
}

.summary {
  margin: 0 24px 20px;
  line-height: 1.65;
  border-bottom: 1px solid var(--border);
  padding-bottom: 20px;
}

/* ── Findings ── */
.findings {
  padding: 0 24px 24px;
}

.findings-header {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 700;
  font-size: 14px;
  color: var(--text-h);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin: 20px 0 12px;
}

.findings-count {
  background: var(--accent-bg);
  color: var(--accent);
  border: 1px solid var(--accent-border);
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  padding: 1px 9px;
}

.finding {
  border-radius: 10px;
  padding: 14px 16px;
  margin-bottom: 10px;
  border-left: 4px solid var(--border);
  background: var(--code-bg);
  transition: transform 0.1s;
}

.finding:hover {
  transform: translateX(2px);
}

.finding--error {
  border-left-color: var(--risk-high);
}

.finding--warning {
  border-left-color: var(--risk-medium);
}

.finding--info {
  border-left-color: var(--accent);
}

.finding-top {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 6px;
}

.finding-icon {
  font-size: 14px;
  flex-shrink: 0;
}

.finding-title {
  font-weight: 600;
  color: var(--text-h);
  font-size: 14px;
}

.finding-location {
  font-family: var(--mono);
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 6px;
  background: var(--border);
  color: var(--text);
  margin-left: auto;
}

.finding-message {
  margin: 0;
  line-height: 1.6;
  font-size: 14px;
  color: var(--text);
}

.suggestion {
  margin-top: 12px;
  font-family: var(--mono);
  font-size: 12px;
  background: rgba(21, 128, 61, 0.06);
  border: 1px solid rgba(21, 128, 61, 0.25);
  border-radius: 8px;
  padding: 12px 14px;
  white-space: pre-wrap;
  color: var(--text-h);
}

.suggestion-label {
  font-family: var(--sans);
  font-size: 11px;
  font-weight: 600;
  color: var(--risk-low);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 8px;
}

/* ── Clean state ── */
.clean-box {
  display: flex;
  align-items: center;
  gap: 10px;
  border-radius: 10px;
  padding: 16px 18px;
  background: var(--risk-low-bg);
  border: 1px solid var(--risk-low);
  color: var(--risk-low);
  font-weight: 600;
  margin-top: 16px;
}

.clean-icon {
  font-size: 20px;
}



/* ── Setup section ── */
.setup {
  margin-top: 0;
  padding-top: 120px;
  padding-bottom: 80px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  border-top: 1px solid var(--border);
}

.setup-steps {
  margin: 0 0 20px;
  padding-left: 20px;
  line-height: 1.9;
}

.setup-steps code,
.setup-note code {
  font-family: var(--mono);
  font-size: 12px;
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 1px 5px;
}

.setup-code {
  font-family: var(--mono);
  font-size: 12px;
  line-height: 1.55;
  color: var(--text-h);
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px;
  overflow-x: auto;
  white-space: pre;
}

.setup-note {
  margin-top: 14px;
  font-size: 14px;
  color: var(--text);
}

/* ── How it works — Timeline Layout ── */
.how {
  margin-top: 0;
  padding-top: 120px;
  padding-bottom: 100px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.how-header {
  text-align: center;
  margin-bottom: 72px;
}

.how-sub {
  color: #71717a;
  font-size: 1rem;
  margin-top: 12px;
  letter-spacing: 0.01em;
}

/* Timeline wrapper */
.how-timeline {
  position: relative;
  width: 100%;
  max-width: 900px;
  display: flex;
  flex-direction: column;
  gap: 0;
}

/* Vertical connector line */
.how-connector {
  position: absolute;
  left: 50%;
  top: 40px;
  bottom: 40px;
  width: 2px;
  transform: translateX(-50%);
  background: rgba(255,255,255,0.06);
  border-radius: 2px;
  overflow: hidden;
  z-index: 0;
}

.how-connector-fill {
  width: 100%;
  height: 0%;
  background: linear-gradient(to bottom, #6366f1, #a78bfa, #38bdf8);
  border-radius: 2px;
  transition: height 1.4s cubic-bezier(0.22, 1, 0.36, 1);
}

.how-connector-fill.how-line-active {
  height: 100%;
}

/* Each row in the zig-zag */
.how-timeline-row {
  position: relative;
  display: grid;
  grid-template-columns: 1fr 80px 1fr;
  align-items: center;
  gap: 0;
  padding: 32px 0;
  opacity: 0;
  transform: translateY(32px);
  transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1), transform 0.65s cubic-bezier(0.22, 1, 0.36, 1);
}

.how-timeline-row.how-step-visible {
  opacity: 1;
  transform: translateY(0);
}

/* Alternating: odd rows flip card to the right */
.how-timeline-row.how-row-reverse .how-card {
  grid-column: 3;
  grid-row: 1;
  text-align: right;
  align-items: flex-end;
}

.how-timeline-row.how-row-reverse .how-spacer {
  grid-column: 1;
  grid-row: 1;
}

.how-timeline-row.how-row-reverse .how-node {
  grid-column: 2;
}

.how-timeline-row.how-row-reverse .how-card-icon {
  align-self: flex-end;
}

/* Card */
.how-card {
  grid-column: 1;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 16px;
  padding: 28px 32px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  transition: border-color 0.3s ease, box-shadow 0.3s ease, transform 0.3s ease;
  cursor: default;
}

.how-card:hover {
  border-color: var(--step-color, #6366f1);
  box-shadow: 0 0 40px -10px var(--step-glow, rgba(99,102,241,0.25)), 0 8px 32px rgba(0,0,0,0.3);
  transform: translateY(-4px);
}

.how-card-tag {
  display: inline-block;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--step-color, #6366f1);
  background: color-mix(in srgb, var(--step-color, #6366f1) 12%, transparent);
  padding: 3px 10px;
  border-radius: 100px;
  width: fit-content;
}

.how-card-icon {
  width: 44px;
  height: 44px;
  opacity: 0.85;
}

.how-card-icon svg {
  width: 100%;
  height: 100%;
}

.how-card-title {
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--text-h);
  margin: 0;
  letter-spacing: -0.02em;
}

.how-card-body {
  font-size: 0.9rem;
  line-height: 1.65;
  color: #71717a;
  margin: 0;
}

/* Center node (numbered circle on the line) */
.how-node {
  grid-column: 2;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2;
  position: relative;
}

.how-node-num {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 2px solid var(--step-color, #6366f1);
  background: var(--bg);
  color: var(--step-color, #6366f1);
  font-family: var(--mono);
  font-size: 13px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 20px -4px var(--step-color, #6366f1);
  transition: box-shadow 0.3s ease;
}

.how-timeline-row:hover .how-node-num {
  box-shadow: 0 0 32px -2px var(--step-color, #6366f1);
}

.how-spacer {
  grid-column: 3;
}

/* ── Screenshot ── */
.shot {
  margin-top: 0;
  padding-top: 120px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  text-align: center;
}

.shot-sub {
  color: var(--text);
  margin-bottom: 24px;
}

.shot-frame {
  border: 1px solid var(--border);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: var(--shadow);
  background: var(--code-bg);
}

.shot-frame img {
  display: block;
  width: 100%;
  height: auto;
}

/* ── Try it live ── */
.try {
  margin-top: 0;
  padding-top: 120px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.try-sub {
  color: var(--text);
  margin-bottom: 20px;
}

/* ── Example chips ── */
.examples {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
}

.examples-label {
  font-size: 13px;
  color: var(--text);
  margin-right: 4px;
}

.chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  font-weight: 500;
  color: var(--text-h);
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 6px 14px;
  cursor: pointer;
  transition: border-color 0.15s, transform 0.1s;
}

.chip:hover:not(:disabled) {
  border-color: var(--accent-light);
  transform: translateY(-1px);
}

.chip:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.chip-dot {
  font-size: 10px;
  line-height: 1;
}

/* ── Features ── */
.features {
  margin-top: 0;
  padding-top: 120px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

/* Shuffle heading for Features */
.features-heading {
  font-family: 'Press Start 2P', monospace;
  font-size: clamp(1.5rem, 3vw, 2.5rem);
  font-weight: 400;
  color: var(--text-h);
  text-transform: uppercase;
  letter-spacing: normal;
  margin: 0 0 16px;
  line-height: 1.4;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  margin-top: 24px;
}


.feature {
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 20px;
}

.feature-icon {
  font-size: 24px;
  margin-bottom: 10px;
  color: var(--accent-light);
  display: flex;
  align-items: center;
  justify-content: flex-start;
}

.feature h3 {
  font-size: 15px;
  margin: 0 0 6px;
}

.feature p {
  font-size: 13px;
  line-height: 1.6;
  margin: 0;
  color: var(--text);
}

/* ── Responsive ── */
@media (max-width: 720px) {

  .how-grid,
  .features-grid {
    grid-template-columns: 1fr;
  }
}

footer {
  margin-top: 80px;
  font-size: 13px;
  color: var(--text);
  opacity: 0.75;
  line-height: 1.7;
  border-top: 1px solid var(--border);
  padding-top: 24px;
}

/* ── GooeyNav in header ── */
.site-header .gooey-nav-container nav ul {
  gap: 0.5em;
}

.site-header .gooey-nav-container nav ul li a {
  font-size: 14px;
  font-weight: 500;
  padding: 0.4em 0.9em;
  text-decoration: none;
}

.site-header .gooey-nav-container nav ul li:hover {
  box-shadow: 0 0 0 1.5px white !important;
}

/* ── TextType tagline ── */
.tagline-type {
  font-size: 18px;
  color: #ffffff;
  font-weight: 600;
  margin: 6px 0 28px;
  display: block;
}

.tagline-cursor {
  color: var(--accent);
  font-weight: 400;
}

/* ── SpotlightCard override for features-grid ── */
.feature-spotlight {
  border-radius: 12px;
  border: 1px solid var(--border);
  background: var(--bg);
  padding: 20px;
}

/* ── Terminal window UI ── */
.terminal-window {
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
  margin: 20px 0;
  font-family: var(--mono);
}

.terminal-titlebar {
  background: #1e1e1e;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.term-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  display: inline-block;
  flex-shrink: 0;
}

.term-dot.red {
  background: #ff5f57;
}

.term-dot.yellow {
  background: #febc2e;
}

.term-dot.green {
  background: #28c840;
}

.terminal-filename {
  margin-left: 8px;
  font-size: 12px;
  color: #888;
  flex: 1;
  text-align: center;
}

.term-copy-btn {
  font-size: 12px;
  background: rgba(146, 18, 18, 0.08);
  color: #ccc;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 6px;
  padding: 3px 10px;
  cursor: pointer;
  transition: background 0.15s;
}

.term-copy-btn:hover {
  background: rgba(253, 251, 251, 0.18);
  color: #fff;
}

.terminal-body {
  display: flex;
  background: #0d1117;
  overflow-x: auto;
}

.terminal-line-numbers {
  display: flex;
  flex-direction: column;
  padding: 16px 0;
  min-width: 40px;
  text-align: right;
  border-right: 1px solid rgba(245, 239, 239, 0.06);
  user-select: none;
}

.line-number {
  font-size: 12px;
  line-height: 1.8;
  color: rgba(255, 255, 255, 0.2);
  padding: 0 10px;
  display: block;
}

.terminal-code {
  margin: 0;
  padding: 16px 20px;
  flex: 1;
  overflow-x: auto;
  white-space: pre;
}

.terminal-code-line {
  font-size: 12px;
  line-height: 1.8;
  --term-comment: #6a9955;
  --term-key: #9cdcfe;
  --term-val: #ce9178;
}

/* Mobile: stack timeline vertically, centered */
@media (max-width: 700px) {
  .how-timeline {
    max-width: 100%;
  }
  .how-timeline-row,
  .how-timeline-row.how-row-reverse {
    grid-template-columns: 1fr;
    grid-template-rows: auto auto;
  }
  .how-connector { display: none; }
  .how-node { display: none; }
  .how-spacer { display: none; }
  .how-card,
  .how-timeline-row.how-row-reverse .how-card {
    grid-column: 1;
    grid-row: 1;
    text-align: left;
    align-items: flex-start;
  }
  .how-card-tag { align-self: flex-start; }
}
```


### `playground/web/src/main.tsx`

```tsx
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
```


### `playground/web/tsconfig.app.json`

```json
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
    "target": "es2023",
    "lib": ["ES2023", "DOM"],
    "module": "esnext",
    "types": ["vite/client"],
    "allowArbitraryExtensions": true,
    "skipLibCheck": true,

    /* Bundler mode */
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",

    /* Linting */
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}
```


### `playground/web/tsconfig.json`

```json
{
  "files": [],
  "references": [
    { "path": "./tsconfig.app.json" },
    { "path": "./tsconfig.node.json" }
  ]
}
```


### `playground/web/tsconfig.node.json`

```json
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
    "target": "es2023",
    "lib": ["ES2023"],
    "types": ["node"],
    "skipLibCheck": true,

    /* Bundler mode */
    "module": "nodenext",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,

    /* Linting */
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["vite.config.ts"]
}
```


### `playground/web/vite.config.ts`

```ts
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      // Forwards to the local FastAPI dev server (uvicorn playground.api.review:app).
      '/api': 'http://127.0.0.1:8123',
    },
  },
})
```


### `pyproject.toml`

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "gitowl"
version = "0.1.0"
description = "AI-assisted code review tool for GitHub pull requests."
readme = "README.md"
requires-python = ">=3.11"
license = { text = "MIT" }
authors = [{ name = "GitOwl maintainers" }]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Software Development :: Quality Assurance",
]
dependencies = [
    "httpx==0.28.1",
    "python-dotenv==1.0.1",
    "unidiff==0.7.5",
]

[project.optional-dependencies]
# Static analysis is runtime-auto-detected (gitowl.semgrep_runner.is_available());
# skip this extra for a fast, AI-review-only install.
semgrep = ["semgrep==1.97.0"]

[project.scripts]
gitowl = "gitowl.cli:main"

[project.urls]
Homepage = "https://github.com/MarutiDubey/GitOwl"
Repository = "https://github.com/MarutiDubey/GitOwl"

[tool.setuptools.packages.find]
include = ["gitowl*"]

[tool.setuptools.package-data]
# The eval harness ships its seeded-bug corpus alongside the code so
# `python -m gitowl.eval` also works from an installed (not just checked-out) package.
gitowl = ["eval/cases/*.diff", "eval/cases/*.json"]

[tool.black]
line-length = 100
target-version = ["py311"]

[tool.isort]
profile = "black"
line_length = 100

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "W", "UP", "B"]
ignore = ["E501"]  # line length handled by black

[tool.mypy]
python_version = "3.11"
warn_unused_ignores = true
warn_redundant_casts = true
disallow_untyped_defs = true
ignore_missing_imports = true
files = ["gitowl"]

[tool.pytest.ini_options]
testpaths = ["tests"]
markers = [
    "integration: end-to-end tests that run GitOwl against sample data",
]

[tool.coverage.run]
source = ["gitowl"]
omit = ["gitowl/__main__.py"]
```


### `requirements-dev.txt`

```text
﻿# GitOwl development / test dependencies.
-r requirements.txt

# Testing
pytest==8.3.4
pytest-cov==6.0.0

# Linting / formatting
ruff==0.9.2
black==24.10.0
isort==5.13.2

# Type checking
mypy==1.14.1

# Security auditing
pip-audit==2.7.3

# Pre-commit hooks
pre-commit==4.0.1
```


### `requirements.txt`

```text
﻿# GitOwl runtime dependencies (pinned).
# Update with care — see CONTRIBUTING.md Section 10 (Dependency Management & Security).

# HTTP client for AI providers + GitHub API
httpx==0.28.1

# Environment/config loading
python-dotenv==1.0.1

# Static analysis engine
semgrep==1.97.0

# Unified diff parsing
unidiff==0.7.5
```


### `tests/conftest.py`

```python
﻿"""Shared pytest fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest

from gitowl.config import AIConfig, Config

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def sample_diff() -> str:
    return (FIXTURES / "sample.diff").read_text(encoding="utf-8")


@pytest.fixture
def config() -> Config:
    """A config pointing at OpenRouter with a dummy key (no live calls in tests)."""
    return Config(
        ai=AIConfig(
            provider="openrouter",
            model="openai/gpt-4o-mini",
            base_url="https://openrouter.ai/api/v1",
            api_key="test-key",
        ),
        github_token="test-token",
        semgrep_timeout_seconds=60,
        max_diff_lines=2000,
        log_level="INFO",
    )
```


### `tests/fixtures/sample.diff`

```diff
diff --git a/auth/login.py b/auth/login.py
index 1234567..abcdef0 100644
--- a/auth/login.py
+++ b/auth/login.py
@@ -1,4 +1,6 @@
 import hashlib

 def check_password(pw, stored):
-    return hashlib.md5(pw.encode()).hexdigest() == stored
+    # switched to sha256
+    h = hashlib.sha256(pw.encode()).hexdigest()
+    return h == stored
```


### `tests/test_cli.py`

````python
﻿"""End-to-end tests for the CLI entry point (`gitowl.cli.main`).

The AI, Semgrep, and GitHub layers are stubbed so these exercise argument
parsing, command dispatch, exit codes, and output wiring — not live services.
"""

from __future__ import annotations

import dataclasses
import io
from unittest.mock import MagicMock, patch

import pytest

from gitowl.cli import main
from gitowl.diff_utils import DiffStats
from gitowl.github_client import GitHubError
from gitowl.models import PrDescription, ReviewResult, RiskLevel
from gitowl.reviewer import Review


def _canned_desc() -> PrDescription:
    return PrDescription(title="Add x", summary="Adds x.", changes=["did x"])


def _canned_review(summary: str = "Looks fine.") -> Review:
    return Review(
        result=ReviewResult(summary=summary, risk=RiskLevel.LOW, findings=[]),
        stats=DiffStats(files_changed=1, added_lines=1, removed_lines=0, changed_files=["a.py"]),
    )


@pytest.fixture
def patched_config(config):
    """Make `load_config()` in the CLI return the test fixture, no env reads."""
    with patch("gitowl.cli.load_config", return_value=config):
        yield config


# --- providers ---------------------------------------------------------------


def test_providers_lists_and_marks_active(patched_config, capsys) -> None:
    assert main(["providers"]) == 0
    out = capsys.readouterr().out
    assert "Available AI providers:" in out
    assert "openrouter (active)" in out


# --- review-diff -------------------------------------------------------------


def test_review_diff_from_file(patched_config, tmp_path, capsys) -> None:
    diff = tmp_path / "change.diff"
    diff.write_text("diff --git a/a.py b/a.py\n+x = 1\n", encoding="utf-8")
    with patch("gitowl.cli.review_diff", return_value=_canned_review("From file.")) as rv:
        assert main(["review-diff", str(diff), "--no-semgrep"]) == 0
    assert "From file." in capsys.readouterr().out
    # --no-semgrep means findings are passed empty, not scanned.
    assert rv.call_args.kwargs["semgrep_findings"] == []


def test_review_diff_empty_file_short_circuits(patched_config, tmp_path, capsys) -> None:
    diff = tmp_path / "empty.diff"
    diff.write_text("   \n", encoding="utf-8")
    with patch("gitowl.cli.review_diff") as rv:
        assert main(["review-diff", str(diff), "--no-semgrep"]) == 0
    rv.assert_not_called()
    assert "nothing to review" in capsys.readouterr().out


def test_review_diff_from_stdin(patched_config, capsys) -> None:
    with (
        patch("sys.stdin", io.StringIO("diff --git a/a.py b/a.py\n+x = 1\n")),
        patch("gitowl.cli.review_diff", return_value=_canned_review("From stdin.")),
    ):
        assert main(["review-diff", "-", "--no-semgrep"]) == 0
    assert "From stdin." in capsys.readouterr().out


def test_review_diff_missing_file_is_config_error(patched_config) -> None:
    assert main(["review-diff", "does/not/exist.diff", "--no-semgrep"]) == 2


def test_review_diff_runs_semgrep_when_not_disabled(patched_config, tmp_path) -> None:
    diff = tmp_path / "change.diff"
    diff.write_text("diff --git a/a.py b/a.py\n+x = 1\n", encoding="utf-8")
    with (
        patch("gitowl.cli._run_semgrep_if_available", return_value=[]) as scan,
        patch("gitowl.cli.review_diff", return_value=_canned_review()),
    ):
        assert main(["review-diff", str(diff)]) == 0
    scan.assert_called_once()


def test_ai_provider_error_exits_three(patched_config, tmp_path) -> None:
    from gitowl.ai_client.base import AIProviderError

    diff = tmp_path / "change.diff"
    diff.write_text("diff --git a/a.py b/a.py\n+x = 1\n", encoding="utf-8")
    with patch("gitowl.cli.review_diff", side_effect=AIProviderError("down")):
        assert main(["review-diff", str(diff), "--no-semgrep"]) == 3


# --- review-pr ---------------------------------------------------------------


def test_review_pr_without_token_is_config_error(config) -> None:
    no_token = dataclasses.replace(config, github_token="")
    with patch("gitowl.cli.load_config", return_value=no_token):
        assert main(["review-pr", "owner/repo", "5"]) == 2


def test_review_pr_prints_body_without_posting(patched_config, capsys) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.review_diff", return_value=_canned_review("PR body.")),
    ):
        assert main(["review-pr", "owner/repo", "5", "--no-semgrep"]) == 0
    client.post_or_update_comment.assert_not_called()
    assert "PR body." in capsys.readouterr().out


def test_review_pr_post_flag_posts_comment(patched_config, capsys) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.review_diff", return_value=_canned_review()),
    ):
        assert main(["review-pr", "owner/repo", "5", "--post", "--no-semgrep"]) == 0
    client.post_or_update_comment.assert_called_once()
    assert "Posted review to owner/repo#5" in capsys.readouterr().out


def test_review_pr_suggest_posts_inline(patched_config, capsys) -> None:
    from gitowl.suggest import InlineSuggestion

    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    client.post_review_comments.return_value = 1
    canned = _canned_review()
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.review_diff", return_value=canned),
        patch(
            "gitowl.suggest.build_inline_suggestions",
            return_value=[InlineSuggestion(path="a.py", line=1, body="```suggestion\nx\n```")],
        ),
    ):
        assert main(["review-pr", "owner/repo", "5", "--post", "--suggest", "--no-semgrep"]) == 0
    client.post_review_comments.assert_called_once()
    assert "Posted 1 inline suggestion(s)." in capsys.readouterr().out


def test_review_pr_suggest_without_post_does_not_post(patched_config) -> None:
    # --suggest only fires alongside --post; without --post nothing is sent.
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.review_diff", return_value=_canned_review()),
    ):
        assert main(["review-pr", "owner/repo", "5", "--suggest", "--no-semgrep"]) == 0
    client.post_review_comments.assert_not_called()


def test_review_pr_empty_diff_short_circuits(patched_config, capsys) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "   \n"
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.review_diff") as rv,
    ):
        assert main(["review-pr", "owner/repo", "5", "--no-semgrep"]) == 0
    rv.assert_not_called()
    assert "nothing to review" in capsys.readouterr().out


def test_review_pr_fetch_failure_exits_two(patched_config) -> None:
    client = MagicMock()
    client.fetch_pr_diff.side_effect = GitHubError("404")
    with patch("gitowl.github_client.GitHubClient", return_value=client):
        assert main(["review-pr", "owner/repo", "5"]) == 2


def test_review_pr_post_failure_exits_two(patched_config) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    client.post_or_update_comment.side_effect = GitHubError("403")
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.review_diff", return_value=_canned_review()),
    ):
        assert main(["review-pr", "owner/repo", "5", "--post", "--no-semgrep"]) == 2


# --- describe-diff -----------------------------------------------------------


def test_describe_diff_prints_description(patched_config, tmp_path, capsys) -> None:
    diff = tmp_path / "change.diff"
    diff.write_text("diff --git a/a.py b/a.py\n+x = 1\n", encoding="utf-8")
    with patch("gitowl.cli.describe_diff", return_value=_canned_desc()):
        assert main(["describe-diff", str(diff)]) == 0
    out = capsys.readouterr().out
    assert "## Add x" in out
    assert "- did x" in out


def test_describe_diff_empty_short_circuits(patched_config, tmp_path, capsys) -> None:
    diff = tmp_path / "empty.diff"
    diff.write_text("  \n", encoding="utf-8")
    with patch("gitowl.cli.describe_diff") as dd:
        assert main(["describe-diff", str(diff)]) == 0
    dd.assert_not_called()
    assert "nothing to describe" in capsys.readouterr().out


# --- describe-pr -------------------------------------------------------------


def test_describe_pr_prints_without_posting(patched_config, capsys) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.describe_diff", return_value=_canned_desc()),
    ):
        assert main(["describe-pr", "owner/repo", "5"]) == 0
    client.update_pr_body.assert_not_called()
    assert "## Add x" in capsys.readouterr().out


def test_describe_pr_post_updates_body(patched_config, capsys) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    client.fetch_pr_body.return_value = "Author text."
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.describe_diff", return_value=_canned_desc()),
    ):
        assert main(["describe-pr", "owner/repo", "5", "--post"]) == 0
    client.update_pr_body.assert_called_once()
    # The merged body preserves the author's text and adds our section.
    posted = client.update_pr_body.call_args.args[2]
    assert "Author text." in posted
    assert "## Add x" in posted
    assert "Updated PR description on owner/repo#5" in capsys.readouterr().out


def test_describe_pr_without_token_is_config_error(config) -> None:
    no_token = dataclasses.replace(config, github_token="")
    with patch("gitowl.cli.load_config", return_value=no_token):
        assert main(["describe-pr", "owner/repo", "5"]) == 2


def test_describe_pr_post_failure_exits_two(patched_config) -> None:
    client = MagicMock()
    client.fetch_pr_diff.return_value = "diff --git a/a.py b/a.py\n+x = 1\n"
    client.fetch_pr_body.return_value = ""
    client.update_pr_body.side_effect = GitHubError("403")
    with (
        patch("gitowl.github_client.GitHubClient", return_value=client),
        patch("gitowl.cli.describe_diff", return_value=_canned_desc()),
    ):
        assert main(["describe-pr", "owner/repo", "5", "--post"]) == 2


# --- semgrep helper ----------------------------------------------------------


def test_semgrep_helper_returns_empty_when_unavailable(config) -> None:
    from gitowl import cli

    with patch("gitowl.semgrep_runner.is_available", return_value=False):
        assert cli._run_semgrep_if_available("diff --git a/a.py b/a.py\n", config) == []


def test_semgrep_helper_scans_changed_files_when_available(config) -> None:
    from gitowl import cli

    diff = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1 +1 @@\n+x = 1\n"
    with (
        patch("gitowl.semgrep_runner.is_available", return_value=True),
        patch("gitowl.semgrep_runner.scan_diff_files", return_value=[]) as scan,
    ):
        assert cli._run_semgrep_if_available(diff, config) == []
    scan.assert_called_once()


def test_semgrep_helper_swallows_semgrep_errors(config) -> None:
    from gitowl import cli
    from gitowl.semgrep_runner import SemgrepError

    diff = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1 +1 @@\n+x = 1\n"
    with (
        patch("gitowl.semgrep_runner.is_available", return_value=True),
        patch("gitowl.semgrep_runner.scan_diff_files", side_effect=SemgrepError("crashed")),
    ):
        assert cli._run_semgrep_if_available(diff, config) == []


# --- top-level parsing -------------------------------------------------------


def test_version_flag_exits_zero(capsys) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "GitOwl" in capsys.readouterr().out


def test_no_subcommand_errors() -> None:
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == 2
````


### `tests/test_comment.py`

````python
﻿"""Tests for Markdown comment rendering."""

from __future__ import annotations

from gitowl.comment import COMMENT_MARKER, render_comment
from gitowl.diff_utils import DiffStats
from gitowl.models import Finding, FindingSource, ReviewResult, RiskLevel, Severity, UsageStats


def _stats() -> DiffStats:
    return DiffStats(files_changed=2, added_lines=10, removed_lines=4, changed_files=["a", "b"])


def test_render_includes_marker_and_risk() -> None:
    result = ReviewResult(summary="Summary here.", risk=RiskLevel.HIGH, findings=[])
    body = render_comment(result, _stats())
    assert COMMENT_MARKER in body
    assert "High" in body
    assert "Summary here." in body
    assert "+10/-4" in body


def test_render_no_findings_shows_clean() -> None:
    result = ReviewResult(summary="s", risk=RiskLevel.LOW, findings=[])
    assert "No issues flagged" in render_comment(result, _stats())


def test_footer_plain_when_no_usage() -> None:
    result = ReviewResult(summary="s", risk=RiskLevel.LOW, findings=[])
    body = render_comment(result, _stats())
    assert "Generated by [GitOwl]" in body
    # No usage => no token/cost/latency clutter.
    assert "tok" not in body


def test_footer_shows_usage_and_cost() -> None:
    result = ReviewResult(
        summary="s",
        risk=RiskLevel.LOW,
        findings=[],
        usage=UsageStats(
            model="openai/gpt-4o-mini",
            prompt_tokens=800,
            completion_tokens=200,
            total_tokens=1000,
            latency_ms=1800,
            estimated_cost_usd=0.0004,
        ),
    )
    body = render_comment(result, _stats())
    assert "openai/gpt-4o-mini" in body
    assert "1,000 tok" in body
    assert "~$0.0004" in body
    assert "1,800ms" in body


def test_footer_shows_cost_unknown() -> None:
    result = ReviewResult(
        summary="s",
        risk=RiskLevel.LOW,
        findings=[],
        usage=UsageStats(
            model="mystery/model",
            prompt_tokens=10,
            completion_tokens=5,
            total_tokens=15,
            latency_ms=500,
            estimated_cost_usd=None,
        ),
    )
    body = render_comment(result, _stats())
    assert "cost unknown" in body


def test_render_includes_suggestion_block() -> None:
    result = ReviewResult(
        summary="s",
        risk=RiskLevel.MEDIUM,
        findings=[
            Finding(
                source=FindingSource.AI,
                severity=Severity.ERROR,
                title="Weak hash",
                message="Use SHA-256.",
                file="auth.py",
                line=12,
                suggestion="hashlib.sha256(pw).hexdigest()",
            )
        ],
    )
    body = render_comment(result, _stats())
    assert "```suggestion" in body
    assert "hashlib.sha256(pw).hexdigest()" in body


def test_render_omits_suggestion_when_absent() -> None:
    result = ReviewResult(
        summary="s",
        risk=RiskLevel.LOW,
        findings=[
            Finding(
                source=FindingSource.AI,
                severity=Severity.INFO,
                title="Note",
                message="fyi",
                file="x.py",
                line=1,
            )
        ],
    )
    assert "```suggestion" not in render_comment(result, _stats())


def test_render_lists_findings_and_dismissed() -> None:
    result = ReviewResult(
        summary="s",
        risk=RiskLevel.MEDIUM,
        findings=[
            Finding(
                source=FindingSource.AI,
                severity=Severity.WARNING,
                title="Watch out",
                message="be careful",
                file="x.py",
                line=9,
            )
        ],
        dismissed=[
            Finding(
                source=FindingSource.SEMGREP,
                severity=Severity.INFO,
                title="fp",
                message="false positive",
                rule_id="rule.fp",
            )
        ],
    )
    body = render_comment(result, _stats())
    assert "Watch out" in body
    assert "x.py:9" in body
    assert "Dismissed as false positives" in body
    assert "rule.fp" in body
````


### `tests/test_config.py`

```python
﻿"""Tests for environment-driven configuration."""

from __future__ import annotations

from pathlib import Path

import pytest

from gitowl.config import ConfigError, ReviewPolicy, load_config
from gitowl.models import Severity


def _write_toml(tmp_path: Path, body: str) -> Path:
    path = tmp_path / ".gitowl.toml"
    path.write_text(body, encoding="utf-8")
    return path


def test_defaults_to_openrouter(monkeypatch: pytest.MonkeyPatch) -> None:
    for key in ("AI_PROVIDER", "AI_MODEL", "AI_BASE_URL", "AI_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    cfg = load_config()
    assert cfg.ai.provider == "openrouter"
    assert cfg.ai.model == "openai/gpt-4o-mini"


def test_missing_toml_uses_default_policy(tmp_path: Path) -> None:
    # Point at a directory with no .gitowl.toml -> defaults, no error.
    cfg = load_config(config_path=tmp_path / ".gitowl.toml")
    assert cfg.policy == ReviewPolicy()
    assert cfg.policy.min_severity is Severity.INFO
    assert cfg.policy.ignore_paths == ()


def test_toml_review_policy_parsed(tmp_path: Path) -> None:
    path = _write_toml(
        tmp_path,
        '[review]\nmin_severity = "warning"\nignore_paths = ["tests/**", "*.md"]\n',
    )
    cfg = load_config(config_path=path)
    assert cfg.policy.min_severity is Severity.WARNING
    assert cfg.policy.ignore_paths == ("tests/**", "*.md")


def test_toml_ai_model_applied(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("AI_MODEL", raising=False)
    path = _write_toml(tmp_path, '[ai]\nmodel = "anthropic/claude-3.5"\n')
    cfg = load_config(config_path=path)
    assert cfg.ai.model == "anthropic/claude-3.5"


def test_env_model_overrides_toml(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Precedence proof: env wins over the toml file.
    monkeypatch.setenv("AI_MODEL", "env/model")
    path = _write_toml(tmp_path, '[ai]\nmodel = "toml/model"\n')
    cfg = load_config(config_path=path)
    assert cfg.ai.model == "env/model"


def test_malformed_toml_raises(tmp_path: Path) -> None:
    path = _write_toml(tmp_path, "this is = not valid toml [[[")
    with pytest.raises(ConfigError):
        load_config(config_path=path)


def test_bad_min_severity_raises(tmp_path: Path) -> None:
    path = _write_toml(tmp_path, '[review]\nmin_severity = "critical"\n')
    with pytest.raises(ConfigError):
        load_config(config_path=path)


def test_ignore_paths_must_be_string_list(tmp_path: Path) -> None:
    path = _write_toml(tmp_path, "[review]\nignore_paths = [1, 2]\n")
    with pytest.raises(ConfigError):
        load_config(config_path=path)


def test_pricing_override_parsed(tmp_path: Path) -> None:
    path = _write_toml(
        tmp_path,
        '[pricing]\n"openai/gpt-4o-mini" = [1.0, 2.0]\n"local/model" = [0, 0]\n',
    )
    cfg = load_config(config_path=path)
    assert cfg.pricing_overrides["openai/gpt-4o-mini"] == (1.0, 2.0)
    assert cfg.pricing_overrides["local/model"] == (0.0, 0.0)


def test_missing_pricing_is_empty(tmp_path: Path) -> None:
    cfg = load_config(config_path=tmp_path / ".gitowl.toml")
    assert cfg.pricing_overrides == {}


def test_bad_pricing_shape_raises(tmp_path: Path) -> None:
    # Three numbers instead of [input, output].
    path = _write_toml(tmp_path, '[pricing]\n"m" = [1, 2, 3]\n')
    with pytest.raises(ConfigError):
        load_config(config_path=path)


def test_pricing_non_numeric_raises(tmp_path: Path) -> None:
    path = _write_toml(tmp_path, '[pricing]\n"m" = ["a", "b"]\n')
    with pytest.raises(ConfigError):
        load_config(config_path=path)


def test_env_overrides_provider(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AI_PROVIDER", "Ollama")
    monkeypatch.setenv("AI_MODEL", "llama3.1")
    cfg = load_config()
    assert cfg.ai.provider == "ollama"  # normalised to lowercase
    assert cfg.ai.model == "llama3.1"


def test_numeric_settings_parsed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MAX_DIFF_LINES", "500")
    monkeypatch.setenv("SEMGREP_TIMEOUT_SECONDS", "30")
    cfg = load_config()
    assert cfg.max_diff_lines == 500
    assert cfg.semgrep_timeout_seconds == 30


def test_bad_int_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    from gitowl.config import ConfigError

    monkeypatch.setenv("MAX_DIFF_LINES", "not-a-number")
    with pytest.raises(ConfigError):
        load_config()
```


### `tests/test_describe.py`

```python
﻿"""Tests for the PR-description feature (prompt parse, render, body merge)."""

from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pytest

from gitowl.ai_client import get_provider
from gitowl.ai_client.base import AIProviderError
from gitowl.ai_client.prompt import parse_describe_response
from gitowl.config import AIConfig
from gitowl.describe import (
    DESCRIBE_BEGIN,
    DESCRIBE_END,
    describe_diff,
    merge_into_body,
    render_description,
)
from gitowl.models import PrDescription


def _cfg(provider: str = "openrouter", api_key: str | None = "k") -> AIConfig:
    return AIConfig(provider=provider, model="m", base_url=None, api_key=api_key)


def _mock_response(payload: dict) -> MagicMock:
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    resp.json.return_value = {"choices": [{"message": {"content": json.dumps(payload)}}]}
    return resp


# --- prompt parsing ----------------------------------------------------------


def test_parse_describe_full() -> None:
    payload = {"title": "Add caching", "summary": "Speeds reads.", "changes": ["a", "b"]}
    desc = parse_describe_response(json.dumps(payload))
    assert desc.title == "Add caching"
    assert desc.summary == "Speeds reads."
    assert desc.changes == ["a", "b"]


def test_parse_describe_defaults_and_filters_changes() -> None:
    # Missing title/summary get defaults; non-string / blank changes are dropped.
    payload = {"changes": ["keep", "", 5, "  ", " trim "]}
    desc = parse_describe_response(json.dumps(payload))
    assert desc.title == "Update"
    assert desc.summary == "No summary provided."
    assert desc.changes == ["keep", "trim"]


def test_parse_describe_tolerates_prose_wrapped_json() -> None:
    raw = 'Here you go:\n{"title": "T", "summary": "S", "changes": []}\nThanks!'
    desc = parse_describe_response(raw)
    assert desc.title == "T"
    assert desc.changes == []


# --- rendering ---------------------------------------------------------------


def test_render_includes_title_summary_changes() -> None:
    body = render_description(PrDescription(title="T", summary="S", changes=["one", "two"]))
    assert "## T" in body
    assert "S" in body
    assert "### Changes" in body
    assert "- one" in body
    assert "- two" in body


def test_render_omits_changes_heading_when_empty() -> None:
    body = render_description(PrDescription(title="T", summary="S", changes=[]))
    assert "### Changes" not in body


# --- body merge --------------------------------------------------------------


def test_merge_into_empty_body_wraps_in_markers() -> None:
    merged = merge_into_body(None, "SECTION")
    assert merged == f"{DESCRIBE_BEGIN}\nSECTION\n{DESCRIBE_END}"


def test_merge_appends_below_existing_text() -> None:
    merged = merge_into_body("Author notes.", "SECTION")
    assert merged.startswith("Author notes.")
    assert DESCRIBE_BEGIN in merged and "SECTION" in merged


def test_merge_replaces_previous_block_in_place() -> None:
    first = merge_into_body("Author notes.", "OLD")
    second = merge_into_body(first, "NEW")
    assert "NEW" in second
    assert "OLD" not in second
    # Author's text survives, and only one marked block remains.
    assert second.count(DESCRIBE_BEGIN) == 1
    assert "Author notes." in second


# --- provider.describe -------------------------------------------------------


def test_provider_describe_parses_response() -> None:
    payload = {"title": "T", "summary": "S", "changes": ["x"]}
    with patch(
        "gitowl.ai_client.openai_compatible.httpx.post", return_value=_mock_response(payload)
    ):
        desc = get_provider(_cfg()).describe("diff")
    assert desc.title == "T"
    assert desc.changes == ["x"]


def test_describe_requires_api_key() -> None:
    with pytest.raises(AIProviderError, match="requires an API key"):
        get_provider(_cfg(api_key=None)).describe("diff")


# --- orchestrator ------------------------------------------------------------


def test_describe_diff_delegates_to_provider(config) -> None:
    provider = MagicMock()
    provider.describe.return_value = PrDescription(title="T", summary="S", changes=[])
    with patch("gitowl.describe.get_provider", return_value=provider):
        desc = describe_diff("some diff", config)
    provider.describe.assert_called_once_with("some diff")
    assert desc.title == "T"
```


### `tests/test_diff_utils.py`

```python
﻿"""Tests for diff parsing and compression."""

from __future__ import annotations

from gitowl.diff_utils import compress_diff, parse_stats


def test_parse_stats_counts_files_and_lines(sample_diff: str) -> None:
    stats = parse_stats(sample_diff)
    assert stats.files_changed == 1
    assert "auth/login.py" in stats.changed_files[0]
    assert stats.added_lines == 3
    assert stats.removed_lines == 1
    assert stats.total_changed_lines == 4


def test_parse_stats_empty_diff() -> None:
    stats = parse_stats("")
    assert stats.files_changed == 0
    assert stats.total_changed_lines == 0


def test_compress_diff_leaves_small_diffs_untouched(sample_diff: str) -> None:
    assert compress_diff(sample_diff, max_lines=2000) == sample_diff


def test_compress_diff_truncates_large_diffs() -> None:
    big = "diff --git a/x b/x\n" + "\n".join(f"+line {i}" for i in range(5000))
    out = compress_diff(big, max_lines=100)
    assert "GitOwl truncated" in out
    assert len(out.splitlines()) < 5000
    # Header line is always preserved.
    assert out.startswith("diff --git a/x b/x")
```


### `tests/test_eval.py`

```python
﻿"""Tests for the eval harness: scoring math, mock determinism, end-to-end."""

from __future__ import annotations

import pytest

from gitowl.eval import CASES_DIR, load_cases, run_eval
from gitowl.eval.mock_provider import MockProvider, _scan
from gitowl.eval.scoring import EvalCase, ExpectedBug, Metrics, aggregate, match, score_case
from gitowl.models import Finding, FindingSource, Severity


@pytest.fixture
def sample_case_diff():
    """Return a loader for a packaged corpus diff by case name."""

    def _load(name: str) -> str:
        return (CASES_DIR / f"{name}.diff").read_text(encoding="utf-8")

    return _load


def _finding(file: str | None, line: int | None) -> Finding:
    return Finding(
        source=FindingSource.AI,
        severity=Severity.ERROR,
        title="t",
        message="m",
        file=file,
        line=line,
    )


# --- scoring: match() ----------------------------------------------------


def test_exact_match_is_true_positive():
    m = match([ExpectedBug("a.py", 10)], [_finding("a.py", 10)])
    assert (m.tp, m.fp, m.fn) == (1, 0, 0)


def test_line_within_tolerance_matches():
    m = match([ExpectedBug("a.py", 10, line_tolerance=2)], [_finding("a.py", 12)])
    assert m.tp == 1


def test_line_outside_tolerance_is_fp_and_fn():
    m = match([ExpectedBug("a.py", 10, line_tolerance=2)], [_finding("a.py", 13)])
    assert (m.tp, m.fp, m.fn) == (0, 1, 1)


def test_wrong_file_does_not_match():
    m = match([ExpectedBug("a.py", 10)], [_finding("b.py", 10)])
    assert (m.tp, m.fp, m.fn) == (0, 1, 1)


def test_extra_finding_is_false_positive():
    m = match([ExpectedBug("a.py", 10)], [_finding("a.py", 10), _finding("a.py", 50)])
    assert (m.tp, m.fp, m.fn) == (1, 1, 0)


def test_missed_bug_is_false_negative():
    m = match([ExpectedBug("a.py", 10)], [])
    assert (m.tp, m.fp, m.fn) == (0, 0, 1)


def test_clean_case_with_spurious_finding():
    m = match([], [_finding("a.py", 10)])
    assert (m.tp, m.fp, m.fn) == (0, 1, 0)


def test_none_expected_line_matches_any_line_same_file():
    m = match([ExpectedBug("a.py", None)], [_finding("a.py", 99)])
    assert m.tp == 1


def test_none_finding_line_cannot_match_lined_expected():
    m = match([ExpectedBug("a.py", 10)], [_finding("a.py", None)])
    assert (m.tp, m.fp, m.fn) == (0, 1, 1)


def test_greedy_match_is_one_to_one():
    # Two findings both fit the single expected bug; only one is claimed.
    m = match([ExpectedBug("a.py", 10)], [_finding("a.py", 10), _finding("a.py", 11)])
    assert (m.tp, m.fp, m.fn) == (1, 1, 0)


# --- scoring: Metrics ----------------------------------------------------


def test_metrics_perfect():
    met = Metrics.from_counts(tp=4, fp=0, fn=0)
    assert (met.precision, met.recall, met.f1) == (1.0, 1.0, 1.0)


def test_metrics_divide_by_zero_is_zero():
    met = Metrics.from_counts(tp=0, fp=0, fn=0)
    assert (met.precision, met.recall, met.f1) == (0.0, 0.0, 0.0)


def test_aggregate_micro_averages():
    r1 = score_case(EvalCase("c1", "", "", [ExpectedBug("a.py", 1)]), [_finding("a.py", 1)])
    r2 = score_case(EvalCase("c2", "", "", [ExpectedBug("b.py", 1)]), [])
    agg = aggregate([r1, r2])
    # tp=1, fp=0, fn=1 -> precision 1.0, recall 0.5
    assert agg.precision == 1.0
    assert agg.recall == 0.5


# --- mock provider -------------------------------------------------------


def test_scan_finds_md5_at_correct_line(sample_case_diff):
    findings = _scan(sample_case_diff("weak_hash"))
    assert len(findings) == 1
    assert findings[0].file == "auth/login.py"
    assert findings[0].line == 4


def test_scan_ignores_removed_lines():
    diff = "--- a/x.py\n+++ b/x.py\n@@ -1,2 +1,2 @@\n" "-    bad = eval(x)\n+    good = int(x)\n"
    assert _scan(diff) == []


def test_mock_provider_is_deterministic(sample_case_diff):
    diff = sample_case_diff("sql_injection")
    provider = MockProvider.__new__(MockProvider)  # config unused
    first = provider.review(diff, [])
    second = provider.review(diff, [])
    assert [(f.file, f.line, f.title) for f in first.findings] == [
        (f.file, f.line, f.title) for f in second.findings
    ]
    assert len(first.findings) == 1


def test_mock_does_not_detect_shell_injection(sample_case_diff):
    # The intentionally-missed category: no detector -> guaranteed FN.
    assert _scan(sample_case_diff("shell_injection")) == []


# --- end-to-end ----------------------------------------------------------


# Per-case ground truth for the mock provider over the packaged corpus, as
# (tp, fp, fn). Keyed by case name so a drift names the culprit instead of a
# bare aggregate mismatch. The mock deliberately lacks detectors for
# shell=True, os.system, and yaml.load -> those three are guaranteed FNs.
_EXPECTED_PER_CASE = {
    "benign_rename": (0, 0, 0),  # 'token_count'/'password' comment must not FP
    "clean": (0, 0, 0),
    "command_injection": (0, 0, 1),  # os.system — no detector
    "eval_input": (1, 0, 0),
    "hardcoded_secret": (1, 0, 0),
    "multi_bug": (2, 0, 0),  # md5 + hardcoded key in one diff
    "shell_injection": (0, 0, 1),  # subprocess shell=True — no detector
    "sql_fstring": (1, 0, 0),
    "sql_injection": (1, 0, 0),
    "unsafe_deserialization": (1, 0, 0),  # pickle.loads
    "weak_hash": (1, 0, 0),
    "yaml_load": (0, 0, 1),  # yaml.load — no detector
}


def test_run_eval_over_corpus_matches_known_baseline():
    from gitowl.eval.__main__ import _mock_config

    report = run_eval(CASES_DIR, _mock_config())

    # Every packaged case is accounted for, and each matches its known outcome.
    by_name = {c.name: (c.match.tp, c.match.fp, c.match.fn) for c in report.cases}
    assert by_name == _EXPECTED_PER_CASE

    tp = sum(c.match.tp for c in report.cases)
    fp = sum(c.match.fp for c in report.cases)
    fn = sum(c.match.fn for c in report.cases)
    # 8 detected bugs; 3 guaranteed FNs (shell=True, os.system, yaml.load).
    assert (tp, fp, fn) == (8, 0, 3)
    # Precision stays 1.0 — the mock must never false-positive on this corpus.
    assert report.aggregate.precision == 1.0
    assert report.aggregate.recall == pytest.approx(8 / 11)
    assert report.aggregate.f1 == pytest.approx(2 * 8 / (2 * 8 + 3))


def test_load_cases_raises_on_missing_manifest(tmp_path):
    (tmp_path / "orphan.diff").write_text("diff", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        load_cases(tmp_path)
```


### `tests/test_github_client.py`

````python
﻿"""Tests for the GitHub REST client with the HTTP layer mocked — never hits live GitHub."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

import httpx
import pytest

from gitowl.comment import COMMENT_MARKER
from gitowl.github_client import GitHubClient, GitHubError


def _ok_response(*, text: str = "", json_body: object = None) -> MagicMock:
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    resp.text = text
    resp.json.return_value = json_body if json_body is not None else []
    return resp


def _failing_response() -> MagicMock:
    resp = MagicMock()
    resp.raise_for_status.side_effect = httpx.HTTPError("boom")
    return resp


def test_constructor_rejects_empty_token() -> None:
    with pytest.raises(GitHubError, match="token is required"):
        GitHubClient("")


def test_api_root_trailing_slash_is_stripped() -> None:
    client = GitHubClient("t", api_root="https://example.test/")
    assert client._api_root == "https://example.test"


def test_headers_carry_bearer_token_and_api_version() -> None:
    client = GitHubClient("secret")
    headers = client._headers()
    assert headers["Authorization"] == "Bearer secret"
    assert headers["X-GitHub-Api-Version"] == "2022-11-28"


def test_fetch_pr_diff_returns_text_and_requests_diff_media_type() -> None:
    client = GitHubClient("t")
    with patch("gitowl.github_client.httpx.get", return_value=_ok_response(text="DIFF")) as get:
        assert client.fetch_pr_diff("owner/repo", 7) == "DIFF"
    url = get.call_args.args[0]
    accept = get.call_args.kwargs["headers"]["Accept"]
    assert url.endswith("/repos/owner/repo/pulls/7")
    assert accept == "application/vnd.github.v3.diff"


def test_fetch_pr_diff_wraps_http_errors() -> None:
    client = GitHubClient("t")
    with patch("gitowl.github_client.httpx.get", return_value=_failing_response()):
        with pytest.raises(GitHubError, match="failed to fetch PR diff"):
            client.fetch_pr_diff("owner/repo", 7)


def test_post_creates_new_comment_when_none_exists() -> None:
    client = GitHubClient("t")
    with (
        patch("gitowl.github_client.httpx.get", return_value=_ok_response(json_body=[])),
        patch("gitowl.github_client.httpx.post", return_value=_ok_response()) as post,
        patch("gitowl.github_client.httpx.patch") as patch_call,
    ):
        client.post_or_update_comment("owner/repo", 3, "hello")
    assert post.called
    assert not patch_call.called
    assert post.call_args.args[0].endswith("/repos/owner/repo/issues/3/comments")


def test_post_updates_existing_gitowl_comment() -> None:
    client = GitHubClient("t")
    existing = [{"id": 42, "body": f"stale {COMMENT_MARKER}"}]
    with (
        patch("gitowl.github_client.httpx.get", return_value=_ok_response(json_body=existing)),
        patch("gitowl.github_client.httpx.post") as post,
        patch("gitowl.github_client.httpx.patch", return_value=_ok_response()) as patch_call,
    ):
        client.post_or_update_comment("owner/repo", 3, "fresh")
    assert patch_call.called
    assert not post.called
    assert patch_call.call_args.args[0].endswith("/repos/owner/repo/issues/comments/42")


def test_post_falls_back_to_create_when_listing_comments_fails() -> None:
    """A failed comment-list is non-fatal: we log and post a fresh comment."""
    client = GitHubClient("t")
    with (
        patch("gitowl.github_client.httpx.get", return_value=_failing_response()),
        patch("gitowl.github_client.httpx.post", return_value=_ok_response()) as post,
        patch("gitowl.github_client.httpx.patch") as patch_call,
    ):
        client.post_or_update_comment("owner/repo", 3, "hello")
    assert post.called
    assert not patch_call.called


def test_post_wraps_http_errors() -> None:
    client = GitHubClient("t")
    with (
        patch("gitowl.github_client.httpx.get", return_value=_ok_response(json_body=[])),
        patch("gitowl.github_client.httpx.post", return_value=_failing_response()),
    ):
        with pytest.raises(GitHubError, match="failed to post PR comment"):
            client.post_or_update_comment("owner/repo", 3, "hello")


def test_fetch_pr_body_returns_body_string() -> None:
    client = GitHubClient("t")
    with patch(
        "gitowl.github_client.httpx.get",
        return_value=_ok_response(json_body={"body": "hello"}),
    ) as get:
        assert client.fetch_pr_body("owner/repo", 7) == "hello"
    assert get.call_args.args[0].endswith("/repos/owner/repo/pulls/7")


def test_fetch_pr_body_null_becomes_empty_string() -> None:
    client = GitHubClient("t")
    with patch(
        "gitowl.github_client.httpx.get", return_value=_ok_response(json_body={"body": None})
    ):
        assert client.fetch_pr_body("owner/repo", 7) == ""


def test_update_pr_body_patches_pull() -> None:
    client = GitHubClient("t")
    with patch("gitowl.github_client.httpx.patch", return_value=_ok_response()) as patch_call:
        client.update_pr_body("owner/repo", 7, "new body")
    assert patch_call.call_args.args[0].endswith("/repos/owner/repo/pulls/7")
    assert patch_call.call_args.kwargs["json"] == {"body": "new body"}


def test_update_pr_body_wraps_http_errors() -> None:
    client = GitHubClient("t")
    with patch("gitowl.github_client.httpx.patch", return_value=_failing_response()):
        with pytest.raises(GitHubError, match="failed to update PR body"):
            client.update_pr_body("owner/repo", 7, "x")


def test_post_review_comments_sends_review_with_suggestions() -> None:
    from gitowl.suggest import InlineSuggestion

    client = GitHubClient("t")
    suggestions = [
        InlineSuggestion(path="app.py", line=3, body="```suggestion\nx\n```"),
        InlineSuggestion(path="util.py", line=1, body="```suggestion\ny\n```"),
    ]
    with patch("gitowl.github_client.httpx.post", return_value=_ok_response()) as post:
        assert client.post_review_comments("owner/repo", 5, suggestions) == 2
    url = post.call_args.args[0]
    body = post.call_args.kwargs["json"]
    assert url.endswith("/repos/owner/repo/pulls/5/reviews")
    assert body["event"] == "COMMENT"
    assert body["comments"][0] == {
        "path": "app.py",
        "line": 3,
        "side": "RIGHT",
        "body": "```suggestion\nx\n```",
    }


def test_post_review_comments_empty_is_noop() -> None:
    client = GitHubClient("t")
    with patch("gitowl.github_client.httpx.post") as post:
        assert client.post_review_comments("owner/repo", 5, []) == 0
    post.assert_not_called()


def test_post_review_comments_wraps_http_errors() -> None:
    from gitowl.suggest import InlineSuggestion

    client = GitHubClient("t")
    suggestions = [InlineSuggestion(path="app.py", line=3, body="x")]
    with patch("gitowl.github_client.httpx.post", return_value=_failing_response()):
        with pytest.raises(GitHubError, match="failed to post review suggestions"):
            client.post_review_comments("owner/repo", 5, suggestions)


def test_existing_comment_ignores_non_gitowl_comments() -> None:
    client = GitHubClient("t")
    unrelated = [{"id": 1, "body": "just a normal review"}]
    with (
        patch("gitowl.github_client.httpx.get", return_value=_ok_response(json_body=unrelated)),
        patch("gitowl.github_client.httpx.post", return_value=_ok_response()) as post,
        patch("gitowl.github_client.httpx.patch") as patch_call,
    ):
        client.post_or_update_comment("owner/repo", 3, "hello")
    assert post.called
    assert not patch_call.called
````


### `tests/test_policy.py`

```python
﻿"""Tests for the review policy filter (severity threshold + ignore paths)."""

from __future__ import annotations

from gitowl.config import ReviewPolicy
from gitowl.models import Finding, FindingSource, Severity
from gitowl.policy import apply_policy, is_ignored, meets_threshold, severity_rank


def _finding(severity: Severity, file: str | None = "src/app.py") -> Finding:
    return Finding(
        source=FindingSource.AI,
        severity=severity,
        title="x",
        message="y",
        file=file,
        line=1,
    )


def test_severity_rank_orders_info_warning_error() -> None:
    assert severity_rank(Severity.INFO) < severity_rank(Severity.WARNING)
    assert severity_rank(Severity.WARNING) < severity_rank(Severity.ERROR)


def test_meets_threshold_inclusive() -> None:
    warn = _finding(Severity.WARNING)
    assert meets_threshold(warn, Severity.WARNING) is True  # equal passes
    assert meets_threshold(warn, Severity.ERROR) is False  # below fails
    assert meets_threshold(warn, Severity.INFO) is True  # above passes


def test_is_ignored_exact_and_nested_globs() -> None:
    patterns = ("tests/**", "**/*.md")
    assert is_ignored("tests/test_x.py", patterns) is True
    assert is_ignored("docs/readme.md", patterns) is True
    assert is_ignored("src/app.py", patterns) is False


def test_is_ignored_bare_pattern_matches_nested() -> None:
    # A bare "*.md" should still catch nested markdown files.
    assert is_ignored("src/notes.md", ("*.md",)) is True
    assert is_ignored("notes.md", ("*.md",)) is True


def test_is_ignored_normalizes_backslashes() -> None:
    # Windows-style paths in a diff should still match forward-slash globs.
    assert is_ignored("tests\\test_x.py", ("tests/**",)) is True


def test_is_ignored_empty_patterns_never_matches() -> None:
    assert is_ignored("anything.py", ()) is False


def test_apply_policy_default_keeps_everything() -> None:
    findings = [_finding(Severity.INFO), _finding(Severity.ERROR)]
    assert apply_policy(findings, ReviewPolicy()) == findings


def test_apply_policy_drops_below_threshold() -> None:
    findings = [
        _finding(Severity.INFO),
        _finding(Severity.WARNING),
        _finding(Severity.ERROR),
    ]
    kept = apply_policy(findings, ReviewPolicy(min_severity=Severity.WARNING))
    assert [f.severity for f in kept] == [Severity.WARNING, Severity.ERROR]


def test_apply_policy_drops_ignored_paths() -> None:
    findings = [
        _finding(Severity.ERROR, file="tests/test_x.py"),
        _finding(Severity.ERROR, file="src/app.py"),
    ]
    kept = apply_policy(findings, ReviewPolicy(ignore_paths=("tests/**",)))
    assert [f.file for f in kept] == ["src/app.py"]


def test_apply_policy_keeps_general_findings_without_file() -> None:
    # A finding with no file can't be path-filtered; only severity gates it.
    general = _finding(Severity.WARNING, file=None)
    kept = apply_policy([general], ReviewPolicy(ignore_paths=("**/*",)))
    assert kept == [general]


def test_apply_policy_severity_and_ignore_combined() -> None:
    findings = [
        _finding(Severity.INFO, file="src/app.py"),  # dropped: below threshold
        _finding(Severity.ERROR, file="tests/t.py"),  # dropped: ignored path
        _finding(Severity.ERROR, file="src/app.py"),  # kept
    ]
    policy = ReviewPolicy(min_severity=Severity.WARNING, ignore_paths=("tests/**",))
    kept = apply_policy(findings, policy)
    assert len(kept) == 1
    assert kept[0].file == "src/app.py"
    assert kept[0].severity is Severity.ERROR
```


### `tests/test_pricing.py`

```python
﻿"""Tests for model pricing and cost estimation."""

from __future__ import annotations

from gitowl.pricing import DEFAULT_PRICING, PricingTable, default_pricing_table


def test_known_model_cost_is_input_plus_output() -> None:
    table = default_pricing_table()
    # gpt-4o-mini = (0.15, 0.60) per 1M tokens.
    # 1M in + 1M out => 0.15 + 0.60 = 0.75.
    cost = table.estimate_cost("openai/gpt-4o-mini", 1_000_000, 1_000_000)
    assert cost == 0.75


def test_cost_scales_with_token_counts() -> None:
    table = default_pricing_table()
    # 500k in @0.15, 250k out @0.60 => 0.075 + 0.15 = 0.225.
    cost = table.estimate_cost("openai/gpt-4o-mini", 500_000, 250_000)
    assert cost == 0.225


def test_unknown_model_returns_none() -> None:
    table = default_pricing_table()
    assert table.estimate_cost("some/unpriced-model", 1000, 1000) is None
    assert table.price_for("some/unpriced-model") is None


def test_lookup_is_case_insensitive() -> None:
    table = default_pricing_table()
    assert table.price_for("OpenAI/GPT-4o-Mini") == DEFAULT_PRICING["openai/gpt-4o-mini"]


def test_override_wins_over_default() -> None:
    table = PricingTable(overrides={"openai/gpt-4o-mini": (1.0, 2.0)})
    assert table.price_for("openai/gpt-4o-mini") == (1.0, 2.0)
    # 1M in @1.0 + 1M out @2.0 = 3.0.
    assert table.estimate_cost("openai/gpt-4o-mini", 1_000_000, 1_000_000) == 3.0


def test_override_adds_new_model() -> None:
    table = PricingTable(overrides={"local/custom": (0.0, 0.0)})
    assert table.price_for("local/custom") == (0.0, 0.0)
    assert table.estimate_cost("local/custom", 999, 999) == 0.0


def test_zero_tokens_costs_zero() -> None:
    assert default_pricing_table().estimate_cost("openai/gpt-4o-mini", 0, 0) == 0.0
```


### `tests/test_prompt_parsing.py`

````python
﻿"""Tests for AI response parsing (the fragile boundary with the model)."""

from __future__ import annotations

import json

import pytest

from gitowl.ai_client.prompt import build_user_prompt, parse_review_response
from gitowl.models import Finding, FindingSource, RiskLevel, Severity


def _semgrep(rule_id: str) -> Finding:
    return Finding(
        source=FindingSource.SEMGREP,
        severity=Severity.WARNING,
        title=rule_id,
        message="something",
        file="a.py",
        line=1,
        rule_id=rule_id,
    )


def test_parse_plain_json() -> None:
    content = json.dumps(
        {
            "summary": "Looks fine.",
            "risk": "Low",
            "findings": [
                {"severity": "error", "title": "Bug", "message": "boom", "file": "a.py", "line": 3}
            ],
            "dismissed_rule_ids": [],
        }
    )
    result = parse_review_response(content, [])
    assert result.risk is RiskLevel.LOW
    assert result.summary == "Looks fine."
    assert result.findings[0].severity is Severity.ERROR
    assert result.findings[0].line == 3


def test_parse_json_wrapped_in_code_fence() -> None:
    content = "```json\n" + json.dumps({"summary": "s", "risk": "High", "findings": []}) + "\n```"
    result = parse_review_response(content, [])
    assert result.risk is RiskLevel.HIGH


def test_parse_tolerates_prose_around_json() -> None:
    content = (
        'Sure! Here is my review:\n{"summary":"s","risk":"Medium","findings":[]}\nHope that helps.'
    )
    result = parse_review_response(content, [])
    assert result.risk is RiskLevel.MEDIUM


def test_dismissed_rule_ids_move_findings_to_dismissed() -> None:
    content = json.dumps(
        {"summary": "s", "risk": "Low", "findings": [], "dismissed_rule_ids": ["python.lang.fp"]}
    )
    findings = [_semgrep("python.lang.fp"), _semgrep("python.lang.real")]
    result = parse_review_response(content, findings)
    kept_ids = {f.rule_id for f in result.findings}
    dismissed_ids = {f.rule_id for f in result.dismissed}
    assert "python.lang.real" in kept_ids
    assert "python.lang.fp" in dismissed_ids


def test_invalid_risk_falls_back_to_medium() -> None:
    content = json.dumps({"summary": "s", "risk": "Catastrophic", "findings": []})
    assert parse_review_response(content, []).risk is RiskLevel.MEDIUM


def test_no_json_raises() -> None:
    with pytest.raises(ValueError):
        parse_review_response("I refuse to answer.", [])


def test_parse_reads_suggestion() -> None:
    content = json.dumps(
        {
            "summary": "s",
            "risk": "Low",
            "findings": [
                {
                    "severity": "warning",
                    "title": "Weak hash",
                    "message": "use sha256",
                    "file": "auth.py",
                    "line": 12,
                    "suggestion": "hashlib.sha256(pw).hexdigest()",
                }
            ],
        }
    )
    result = parse_review_response(content, [])
    assert result.findings[0].suggestion == "hashlib.sha256(pw).hexdigest()"


def test_parse_suggestion_strips_code_fences() -> None:
    # Model ignored the "no fences" instruction and wrapped the code anyway.
    content = json.dumps(
        {
            "summary": "s",
            "risk": "Low",
            "findings": [
                {
                    "severity": "warning",
                    "title": "x",
                    "message": "m",
                    "suggestion": "```python\nreturn safe(x)\n```",
                }
            ],
        }
    )
    result = parse_review_response(content, [])
    assert result.findings[0].suggestion == "return safe(x)"


def test_parse_null_or_missing_suggestion_is_none() -> None:
    content = json.dumps(
        {
            "summary": "s",
            "risk": "Low",
            "findings": [
                {"severity": "info", "title": "a", "message": "m", "suggestion": None},
                {"severity": "info", "title": "b", "message": "m"},
                {"severity": "info", "title": "c", "message": "m", "suggestion": "   "},
            ],
        }
    )
    result = parse_review_response(content, [])
    assert all(f.suggestion is None for f in result.findings)


def test_parse_literal_null_string_suggestion_is_none() -> None:
    # Some models emit the JSON string "null" instead of the null literal.
    content = json.dumps(
        {
            "summary": "s",
            "risk": "Low",
            "findings": [
                {"severity": "info", "title": "a", "message": "m", "suggestion": "null"},
                {"severity": "info", "title": "b", "message": "m", "suggestion": "None"},
                {"severity": "info", "title": "c", "message": "m", "suggestion": "  NULL  "},
            ],
        }
    )
    result = parse_review_response(content, [])
    assert all(f.suggestion is None for f in result.findings)


def test_system_prompt_documents_suggestion() -> None:
    from gitowl.ai_client.prompt import SYSTEM_PROMPT

    assert "suggestion" in SYSTEM_PROMPT


def test_build_user_prompt_includes_findings() -> None:
    prompt = build_user_prompt("diff --git a/x b/x", [_semgrep("rule.x")])
    assert "rule.x" in prompt
    assert "Unified diff" in prompt


def test_build_user_prompt_handles_no_findings() -> None:
    prompt = build_user_prompt("diff", [])
    assert "(none)" in prompt
````


### `tests/test_providers.py`

```python
﻿"""Tests for AI providers with the HTTP layer mocked — never hits a live API."""

from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import httpx
import pytest

from gitowl.ai_client import get_provider
from gitowl.ai_client.base import AIProviderError
from gitowl.ai_client.registry import available_providers
from gitowl.config import AIConfig, ConfigError
from gitowl.models import RiskLevel


def _cfg(provider: str = "openrouter", api_key: str | None = "k") -> AIConfig:
    return AIConfig(provider=provider, model="m", base_url=None, api_key=api_key)


def _mock_response(payload: dict, usage: dict | None = None) -> MagicMock:
    resp = MagicMock()
    resp.raise_for_status.return_value = None
    body: dict = {"choices": [{"message": {"content": json.dumps(payload)}}]}
    if usage is not None:
        body["usage"] = usage
    resp.json.return_value = body
    return resp


def test_registry_lists_builtin_providers() -> None:
    assert {"openrouter", "openai", "ollama"} <= set(available_providers())


def test_unknown_provider_raises() -> None:
    with pytest.raises(ConfigError):
        get_provider(_cfg(provider="does-not-exist"))


def test_openrouter_requires_api_key() -> None:
    provider = get_provider(_cfg(api_key=None))
    with pytest.raises(AIProviderError, match="requires an API key"):
        provider.review("diff", [])


def test_ollama_does_not_require_api_key() -> None:
    payload = {"summary": "ok", "risk": "Low", "findings": []}
    with patch(
        "gitowl.ai_client.openai_compatible.httpx.post", return_value=_mock_response(payload)
    ):
        provider = get_provider(_cfg(provider="ollama", api_key=None))
        result = provider.review("diff", [])
    assert result.risk is RiskLevel.LOW


def test_provider_parses_successful_response() -> None:
    payload = {
        "summary": "All good.",
        "risk": "High",
        "findings": [{"severity": "error", "title": "X", "message": "y"}],
    }
    with patch(
        "gitowl.ai_client.openai_compatible.httpx.post", return_value=_mock_response(payload)
    ):
        result = get_provider(_cfg()).review("diff", [])
    assert result.risk is RiskLevel.HIGH
    assert result.findings[0].title == "X"


def test_provider_captures_usage_tokens() -> None:
    payload = {"summary": "ok", "risk": "Low", "findings": []}
    usage = {"prompt_tokens": 800, "completion_tokens": 200, "total_tokens": 1000}
    with patch(
        "gitowl.ai_client.openai_compatible.httpx.post",
        return_value=_mock_response(payload, usage=usage),
    ):
        result = get_provider(_cfg()).review("diff", [])
    assert result.usage is not None
    assert result.usage.prompt_tokens == 800
    assert result.usage.completion_tokens == 200
    assert result.usage.total_tokens == 1000
    assert result.usage.model == "m"
    assert result.usage.latency_ms >= 0
    # The provider does not price the call; that's the reviewer's job.
    assert result.usage.estimated_cost_usd is None


def test_provider_usage_defaults_when_absent() -> None:
    # A response with no usage block still yields a UsageStats (zeroed tokens).
    payload = {"summary": "ok", "risk": "Low", "findings": []}
    with patch(
        "gitowl.ai_client.openai_compatible.httpx.post", return_value=_mock_response(payload)
    ):
        result = get_provider(_cfg()).review("diff", [])
    assert result.usage is not None
    assert result.usage.total_tokens == 0


def test_http_error_becomes_provider_error() -> None:
    err_resp = MagicMock()
    err_resp.status_code = 401
    err_resp.text = "unauthorized"
    exc = httpx.HTTPStatusError("401", request=MagicMock(), response=err_resp)
    failing = MagicMock()
    failing.raise_for_status.side_effect = exc
    with patch("gitowl.ai_client.openai_compatible.httpx.post", return_value=failing):
        with pytest.raises(AIProviderError, match="401"):
            get_provider(_cfg()).review("diff", [])


def test_openrouter_sends_attribution_headers() -> None:
    payload = {"summary": "ok", "risk": "Low", "findings": []}
    with patch(
        "gitowl.ai_client.openai_compatible.httpx.post", return_value=_mock_response(payload)
    ) as post:
        get_provider(_cfg()).review("diff", [])
    headers = post.call_args.kwargs["headers"]
    assert headers["Authorization"] == "Bearer k"
    assert "X-Title" in headers
```


### `tests/test_reviewer.py`

```python
﻿"""Tests for the review orchestrator (provider mocked)."""

from __future__ import annotations

import dataclasses
from unittest.mock import MagicMock, patch

from gitowl.config import Config, ReviewPolicy
from gitowl.models import Finding, FindingSource, ReviewResult, RiskLevel, Severity, UsageStats
from gitowl.reviewer import empty_review, review_diff


def _fake_result(risk: RiskLevel = RiskLevel.LOW) -> ReviewResult:
    return ReviewResult(summary="s", risk=risk, findings=[])


def test_review_diff_calls_provider_and_returns_stats(sample_diff: str, config: Config) -> None:
    provider = MagicMock()
    provider.review.return_value = _fake_result()
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, config, semgrep_findings=[])
    provider.review.assert_called_once()
    assert review.stats.files_changed == 1


def test_heuristic_raises_risk_above_ai(sample_diff: str, config: Config) -> None:
    # AI says Low, but the diff touches auth/ with real change -> heuristic bumps it.
    provider = MagicMock()
    provider.review.return_value = _fake_result(RiskLevel.LOW)
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, config, semgrep_findings=[])
    assert review.result.risk in (RiskLevel.MEDIUM, RiskLevel.HIGH)


def test_error_finding_forces_high(sample_diff: str, config: Config) -> None:
    provider = MagicMock()
    provider.review.return_value = ReviewResult(
        summary="s",
        risk=RiskLevel.LOW,
        findings=[
            Finding(
                source=FindingSource.AI,
                severity=Severity.ERROR,
                title="bug",
                message="boom",
            )
        ],
    )
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, config, semgrep_findings=[])
    assert review.result.risk is RiskLevel.HIGH


def test_policy_drops_finding_and_keeps_risk_low(sample_diff: str, config: Config) -> None:
    # A min_severity=ERROR policy drops a warning finding entirely, and because
    # filtering happens before risk scoring, that warning cannot inflate risk.
    policy = ReviewPolicy(min_severity=Severity.ERROR)
    cfg = dataclasses.replace(config, policy=policy)
    provider = MagicMock()
    provider.review.return_value = ReviewResult(
        summary="s",
        risk=RiskLevel.LOW,
        findings=[
            Finding(
                source=FindingSource.AI,
                severity=Severity.WARNING,
                title="minor",
                message="meh",
                file="src/app.py",
                line=1,
            )
        ],
    )
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, cfg, semgrep_findings=[])
    assert review.result.findings == []


def test_policy_ignores_path(sample_diff: str, config: Config) -> None:
    policy = ReviewPolicy(ignore_paths=("src/**",))
    cfg = dataclasses.replace(config, policy=policy)
    provider = MagicMock()
    provider.review.return_value = ReviewResult(
        summary="s",
        risk=RiskLevel.LOW,
        findings=[
            Finding(
                source=FindingSource.AI,
                severity=Severity.ERROR,
                title="bug",
                message="boom",
                file="src/ignored.py",
                line=1,
            )
        ],
    )
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, cfg, semgrep_findings=[])
    assert review.result.findings == []


def _usage(model: str = "openai/gpt-4o-mini") -> UsageStats:
    return UsageStats(
        model=model,
        prompt_tokens=1_000_000,
        completion_tokens=1_000_000,
        total_tokens=2_000_000,
        latency_ms=1500,
    )


def test_reviewer_prices_usage_from_pricing_table(sample_diff: str, config: Config) -> None:
    # The provider returns tokens but no cost; the reviewer fills the cost in.
    result = ReviewResult(summary="s", risk=RiskLevel.LOW, findings=[], usage=_usage())
    provider = MagicMock()
    provider.review.return_value = result
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, config, semgrep_findings=[])
    # gpt-4o-mini (0.15, 0.60): 1M in + 1M out => 0.75.
    assert review.result.usage is not None
    assert review.result.usage.estimated_cost_usd == 0.75


def test_reviewer_uses_pricing_override(sample_diff: str, config: Config) -> None:
    cfg = dataclasses.replace(config, pricing_overrides={"openai/gpt-4o-mini": (1.0, 2.0)})
    result = ReviewResult(summary="s", risk=RiskLevel.LOW, findings=[], usage=_usage())
    provider = MagicMock()
    provider.review.return_value = result
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, cfg, semgrep_findings=[])
    # Override (1.0, 2.0): 1M in + 1M out => 3.0.
    assert review.result.usage is not None
    assert review.result.usage.estimated_cost_usd == 3.0


def test_reviewer_leaves_cost_none_for_unknown_model(sample_diff: str, config: Config) -> None:
    result = ReviewResult(
        summary="s", risk=RiskLevel.LOW, findings=[], usage=_usage(model="mystery/model")
    )
    provider = MagicMock()
    provider.review.return_value = result
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, config, semgrep_findings=[])
    assert review.result.usage is not None
    assert review.result.usage.estimated_cost_usd is None


def test_reviewer_handles_missing_usage(sample_diff: str, config: Config) -> None:
    # A provider that reports no usage (e.g. mock) must not crash pricing.
    result = ReviewResult(summary="s", risk=RiskLevel.LOW, findings=[], usage=None)
    provider = MagicMock()
    provider.review.return_value = result
    with patch("gitowl.reviewer.get_provider", return_value=provider):
        review = review_diff(sample_diff, config, semgrep_findings=[])
    assert review.result.usage is None


def test_empty_review_is_low() -> None:
    review = empty_review("nothing here")
    assert review.result.risk is RiskLevel.LOW
    assert review.stats.files_changed == 0
```


### `tests/test_risk.py`

```python
﻿"""Tests for heuristic risk scoring and reconciliation."""

from __future__ import annotations

from gitowl.diff_utils import DiffStats
from gitowl.models import Finding, FindingSource, RiskLevel, Severity
from gitowl.risk import heuristic_risk, reconcile, touches_sensitive_paths


def _stats(files: list[str], added: int = 10, removed: int = 0) -> DiffStats:
    return DiffStats(
        files_changed=len(files),
        added_lines=added,
        removed_lines=removed,
        changed_files=files,
    )


def test_error_finding_forces_high() -> None:
    finding = Finding(
        source=FindingSource.SEMGREP,
        severity=Severity.ERROR,
        title="sqli",
        message="SQL injection",
    )
    assert heuristic_risk(_stats(["app.py"]), [finding]) is RiskLevel.HIGH


def test_sensitive_path_with_substantial_change_is_high() -> None:
    assert heuristic_risk(_stats(["src/auth/login.py"], added=60), []) is RiskLevel.HIGH


def test_small_ordinary_change_is_low() -> None:
    assert heuristic_risk(_stats(["README.md"], added=3), []) is RiskLevel.LOW


def test_large_diff_is_at_least_medium() -> None:
    assert heuristic_risk(_stats(["a.py"], added=150), []) is RiskLevel.MEDIUM


def test_touches_sensitive_paths_detects_hints() -> None:
    hits = touches_sensitive_paths(["src/auth.py", "docs/readme.md", ".github/workflows/ci.yml"])
    assert "src/auth.py" in hits
    assert ".github/workflows/ci.yml" in hits
    assert "docs/readme.md" not in hits


def test_reconcile_takes_more_severe() -> None:
    assert reconcile(RiskLevel.LOW, RiskLevel.HIGH) is RiskLevel.HIGH
    assert reconcile(RiskLevel.HIGH, RiskLevel.LOW) is RiskLevel.HIGH
    assert reconcile(RiskLevel.MEDIUM, RiskLevel.MEDIUM) is RiskLevel.MEDIUM
```


### `tests/test_semgrep_runner.py`

```python
﻿"""Tests for Semgrep output parsing (invocation is mocked/skipped)."""

from __future__ import annotations

import json

import pytest

from gitowl.models import FindingSource, Severity
from gitowl.semgrep_runner import SemgrepError, parse_semgrep_json


def test_parse_semgrep_json_maps_fields() -> None:
    raw = json.dumps(
        {
            "results": [
                {
                    "check_id": "python.lang.security.audit.dangerous-exec",
                    "path": "app.py",
                    "start": {"line": 12},
                    "extra": {"severity": "ERROR", "message": "Avoid exec()"},
                }
            ]
        }
    )
    findings = parse_semgrep_json(raw)
    assert len(findings) == 1
    f = findings[0]
    assert f.source is FindingSource.SEMGREP
    assert f.severity is Severity.ERROR
    assert f.file == "app.py"
    assert f.line == 12
    assert f.rule_id == "python.lang.security.audit.dangerous-exec"
    assert f.title == "dangerous-exec"


def test_parse_semgrep_json_empty_results() -> None:
    assert parse_semgrep_json(json.dumps({"results": []})) == []


def test_parse_semgrep_json_invalid_raises() -> None:
    with pytest.raises(SemgrepError):
        parse_semgrep_json("not json")
```


### `tests/test_suggest.py`

````python
﻿"""Tests for building inline PR suggestions from findings."""

from __future__ import annotations

from gitowl.diff_utils import commentable_lines
from gitowl.models import Finding, FindingSource, Severity
from gitowl.suggest import build_inline_suggestions

# A two-file diff. In b/app.py the new-file lines 1-3 are added/context; in
# b/util.py line 1 is added. Nothing is commentable in a non-existent file.
DIFF = """\
diff --git a/app.py b/app.py
index 111..222 100644
--- a/app.py
+++ b/app.py
@@ -1,2 +1,3 @@
 import os
-x = md5(p)
+import hashlib
+x = hashlib.sha256(p)
diff --git a/util.py b/util.py
index 333..444 100644
--- a/util.py
+++ b/util.py
@@ -0,0 +1 @@
+y = 1
"""


def _finding(file: str | None, line: int | None, suggestion: str | None) -> Finding:
    return Finding(
        source=FindingSource.AI,
        severity=Severity.WARNING,
        title="Use sha256",
        message="md5 is weak",
        file=file,
        line=line,
        suggestion=suggestion,
    )


# --- commentable_lines -------------------------------------------------------


def test_commentable_lines_collects_added_and_context() -> None:
    lines = commentable_lines(DIFF)
    # app.py: line 1 (context 'import os'), 2 and 3 (added).
    assert lines["app.py"] == {1, 2, 3}
    assert lines["util.py"] == {1}


def test_commentable_lines_empty_on_garbage() -> None:
    assert commentable_lines("not a diff at all") == {}


# --- build_inline_suggestions ------------------------------------------------


def test_builds_suggestion_for_commentable_finding() -> None:
    findings = [_finding("app.py", 3, "x = hashlib.sha256(p)")]
    out = build_inline_suggestions(findings, DIFF)
    assert len(out) == 1
    assert out[0].path == "app.py"
    assert out[0].line == 3
    assert "```suggestion\nx = hashlib.sha256(p)\n```" in out[0].body
    assert "Use sha256" in out[0].body


def test_skips_finding_outside_diff() -> None:
    # Line 99 is not in any hunk -> dropped (would 422 on GitHub).
    findings = [_finding("app.py", 99, "fix")]
    assert build_inline_suggestions(findings, DIFF) == []


def test_skips_finding_without_suggestion() -> None:
    assert build_inline_suggestions([_finding("app.py", 3, None)], DIFF) == []


def test_skips_general_finding_without_file_or_line() -> None:
    assert build_inline_suggestions([_finding(None, None, "fix")], DIFF) == []
    assert build_inline_suggestions([_finding("app.py", None, "fix")], DIFF) == []


def test_mixed_findings_keep_only_eligible() -> None:
    findings = [
        _finding("app.py", 2, "import hashlib"),  # eligible
        _finding("app.py", 99, "nope"),  # outside diff
        _finding("util.py", 1, "y = 1"),  # eligible
        _finding(None, None, "general"),  # no anchor
    ]
    out = build_inline_suggestions(findings, DIFF)
    assert {(s.path, s.line) for s in out} == {("app.py", 2), ("util.py", 1)}
````


### `vercel.json`

```json
{
  "buildCommand": "cd playground/web && npm install && npm run build",
  "outputDirectory": "playground/web/dist",
  "rewrites": [
    { "source": "/api/(.*)", "destination": "/api/review" },
    { "source": "/(.*)", "destination": "/$1" }
  ]
}
```


---

## 12. Exhaustive Repository Tree, Module Connections & Every-File Walkthrough
> **Note:** All content above (Sections 1–11) is preserved verbatim without any removals or modifications. This section adds the complete repository folder tree, cross-folder dependency maps, and a detailed entry for **every single first-party file** in the project.

### 12.1 Complete First-Party Folder Structure
```text
GitOwl/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── gitowl-review.yml
│   │   └── publish.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── api/
│   ├── requirements.txt
│   └── review.py
├── dashboard/
│   ├── prisma/
│   │   └── schema.prisma
│   ├── public/
│   │   ├── file.svg
│   │   ├── gitowl-logo.svg
│   │   ├── globe.svg
│   │   ├── next.svg
│   │   ├── vercel.svg
│   │   └── window.svg
│   ├── src/
│   │   ├── app/
│   │   │   ├── analytics/
│   │   │   │   └── page.tsx
│   │   │   ├── api/
│   │   │   │   ├── auth/
│   │   │   │   │   └── [...nextauth]/
│   │   │   │   │       └── route.ts
│   │   │   │   ├── migrate/
│   │   │   │   │   └── route.ts
│   │   │   │   ├── policy/
│   │   │   │   │   └── route.ts
│   │   │   │   ├── repos/
│   │   │   │   │   ├── [id]/
│   │   │   │   │   │   └── route.ts
│   │   │   │   │   └── sync/
│   │   │   │   │       └── route.ts
│   │   │   │   └── webhooks/
│   │   │   │       ├── github/
│   │   │   │       │   └── route.ts
│   │   │   │       └── review-completed/
│   │   │   │           └── route.ts
│   │   │   ├── repositories/
│   │   │   │   ├── [id]/
│   │   │   │   │   └── page.tsx
│   │   │   │   └── page.tsx
│   │   │   ├── settings/
│   │   │   │   └── page.tsx
│   │   │   ├── favicon.ico
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   └── page.tsx
│   │   ├── components/
│   │   │   ├── layout/
│   │   │   │   └── Sidebar.tsx
│   │   │   ├── ui/
│   │   │   │   └── button.tsx
│   │   │   ├── HomeClient.tsx
│   │   │   ├── PolicyClient.tsx
│   │   │   ├── Providers.tsx
│   │   │   └── SyncButton.tsx
│   │   └── lib/
│   │       ├── ai.ts
│   │       ├── auth.ts
│   │       ├── github.ts
│   │       ├── prisma.ts
│   │       └── utils.ts
│   ├── .gitignore
│   ├── AGENTS.md
│   ├── CLAUDE.md
│   ├── components.json
│   ├── eslint.config.mjs
│   ├── next.config.ts
│   ├── package.json
│   ├── postcss.config.mjs
│   ├── README.md
│   ├── tsconfig.json
│   └── vercel.json
├── demo/
│   ├── insecure.py
│   ├── insecure_example.py
│   └── test66
├── docs/
│   ├── logo.svg
│   ├── owl.png
│   └── owl_round.png
├── examples/
│   └── gitowl-review.yml
├── gitowl/
│   ├── ai_client/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── ollama.py
│   │   ├── openai_compatible.py
│   │   ├── prompt.py
│   │   ├── README.md
│   │   └── registry.py
│   ├── eval/
│   │   ├── cases/
│   │   │   ├── benign_rename.diff
│   │   │   ├── benign_rename.expected.json
│   │   │   ├── clean.diff
│   │   │   ├── clean.expected.json
│   │   │   ├── command_injection.diff
│   │   │   ├── command_injection.expected.json
│   │   │   ├── eval_input.diff
│   │   │   ├── eval_input.expected.json
│   │   │   ├── hardcoded_secret.diff
│   │   │   ├── hardcoded_secret.expected.json
│   │   │   ├── multi_bug.diff
│   │   │   ├── multi_bug.expected.json
│   │   │   ├── shell_injection.diff
│   │   │   ├── shell_injection.expected.json
│   │   │   ├── sql_fstring.diff
│   │   │   ├── sql_fstring.expected.json
│   │   │   ├── sql_injection.diff
│   │   │   ├── sql_injection.expected.json
│   │   │   ├── unsafe_deserialization.diff
│   │   │   ├── unsafe_deserialization.expected.json
│   │   │   ├── weak_hash.diff
│   │   │   ├── weak_hash.expected.json
│   │   │   ├── yaml_load.diff
│   │   │   └── yaml_load.expected.json
│   │   ├── __init__.py
│   │   ├── __main__.py
│   │   ├── mock_provider.py
│   │   └── scoring.py
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── comment.py
│   ├── config.py
│   ├── dashboard.py
│   ├── describe.py
│   ├── diff_utils.py
│   ├── github_client.py
│   ├── logging_config.py
│   ├── models.py
│   ├── policy.py
│   ├── pricing.py
│   ├── reviewer.py
│   ├── risk.py
│   ├── semgrep_runner.py
│   └── suggest.py
├── playground/
│   ├── web/
│   │   ├── public/
│   │   │   ├── favicon.svg
│   │   │   ├── icons.svg
│   │   │   └── owl.png
│   │   ├── src/
│   │   │   ├── components/
│   │   │   │   ├── BlurText.tsx
│   │   │   │   ├── BorderGlow.css
│   │   │   │   ├── BorderGlow.tsx
│   │   │   │   ├── ClickSpark.tsx
│   │   │   │   ├── CustomCursor.tsx
│   │   │   │   ├── DiffInput.tsx
│   │   │   │   ├── Features.tsx
│   │   │   │   ├── FuzzyText.tsx
│   │   │   │   ├── GlitchText.css
│   │   │   │   ├── GlitchText.tsx
│   │   │   │   ├── GooeyNav.css
│   │   │   │   ├── GooeyNav.tsx
│   │   │   │   ├── GradualBlur.css
│   │   │   │   ├── GradualBlur.tsx
│   │   │   │   ├── HowItWorks.tsx
│   │   │   │   ├── LiquidButton.css
│   │   │   │   ├── LiquidButton.tsx
│   │   │   │   ├── Orb.css
│   │   │   │   ├── Orb.tsx
│   │   │   │   ├── ResizableNavbar.css
│   │   │   │   ├── ResizableNavbar.tsx
│   │   │   │   ├── ReviewOutput.tsx
│   │   │   │   ├── Screenshot.tsx
│   │   │   │   ├── ScrollFloat.css
│   │   │   │   ├── ScrollFloat.tsx
│   │   │   │   ├── Setup.tsx
│   │   │   │   ├── ShimmerButton.css
│   │   │   │   ├── ShimmerButton.tsx
│   │   │   │   ├── Shuffle.css
│   │   │   │   ├── Shuffle.tsx
│   │   │   │   ├── SpotlightCard.css
│   │   │   │   ├── SpotlightCard.tsx
│   │   │   │   ├── TextType.css
│   │   │   │   └── TextType.tsx
│   │   │   ├── api.ts
│   │   │   ├── App.tsx
│   │   │   ├── floatingCursor.ts
│   │   │   ├── index.css
│   │   │   └── main.tsx
│   │   ├── .gitignore
│   │   ├── .oxlintrc.json
│   │   ├── index.html
│   │   ├── package.json
│   │   ├── tsconfig.app.json
│   │   ├── tsconfig.json
│   │   ├── tsconfig.node.json
│   │   └── vite.config.ts
│   ├── .env.example
│   ├── README.md
│   ├── scratch.py
│   └── test_gemini.py
├── tests/
│   ├── fixtures/
│   │   └── sample.diff
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_cli.py
│   ├── test_comment.py
│   ├── test_config.py
│   ├── test_describe.py
│   ├── test_diff_utils.py
│   ├── test_eval.py
│   ├── test_github_client.py
│   ├── test_policy.py
│   ├── test_pricing.py
│   ├── test_prompt_parsing.py
│   ├── test_providers.py
│   ├── test_reviewer.py
│   ├── test_risk.py
│   ├── test_semgrep_runner.py
│   └── test_suggest.py
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml
├── ai-test.js
├── LICENSE
├── pyproject.toml
├── README.md
├── requirements-dev.txt
├── requirements.txt
├── test.diff
└── vercel.json
```

### 12.2 How Every Folder Connects to Every Other Folder
```mermaid
flowchart LR
    GHA[".github/workflows/
(CI, PR Review, PyPI)"] -->|"runs"| CLI["gitowl/
(Core Python Engine)"]
    GHA -->|"runs"| EVAL["gitowl/eval/
(Seeded-Bug Corpus)"]
    CLI -->|"calls"| AIC["gitowl/ai_client/
(LLM Providers & Prompts)"]
    EVAL -->|"exercises"| CLI
    API["api/review.py
(Vercel Python Serverless)"] -->|"imports"| CLI
    PWEB["playground/web/
(React + Vite SPA)"] -->|"POST /api/review"| API
    DASH["dashboard/
(Next.js + Prisma + Webhook)"] <-->|"GET /api/policy &
POST metrics (optional)"| CLI
    TESTS["tests/
(166 Pytest Tests)"] -->|"verifies"| CLI
    TESTS -->|"verifies"| AIC
    TESTS -->|"verifies"| EVAL
    EX["examples/
(Action Template)"] -.copied to.-> GHA
    DOCS["docs/
(SVG/PNG Brand Assets)"] -.referenced by.-> CLI
    DOCS -.referenced by.-> PWEB
```

| Folder | Role | Depends On / Calls | Called By / Used By |
|---|---|---|---|
| **`(root)`** | Packaging, Vercel routing, deps, env template | `gitowl/`, `playground/web/`, `api/` | Developers, pip, Vercel, GitHub Actions |
| **`gitowl/`** | Core PR review engine & CLI | `gitowl/ai_client/`, GitHub REST API, Semgrep CLI, Dashboard API (optional) | `api/review.py`, `gitowl/eval/`, `.github/workflows/gitowl-review.yml`, `tests/` |
| **`gitowl/ai_client/`** | Provider-agnostic LLM abstraction & strict JSON parsing | `gitowl/config.py`, `gitowl/models.py`, `httpx` | `gitowl/reviewer.py`, `gitowl/describe.py`, `gitowl/cli.py`, `gitowl/eval/` |
| **`gitowl/eval/`** | Offline & live precision/recall/F1 benchmark harness | `gitowl/reviewer.py`, `gitowl/ai_client/registry.py`, `gitowl/eval/cases/*` | CI (`ci.yml`), developers, `tests/test_eval.py` |
| **`api/`** | Thin FastAPI serverless wrapper for public playground | `gitowl/config.py`, `gitowl/reviewer.py` | `playground/web/src/api.ts` (via `vercel.json` rewrite) |
| **`playground/`** | Public landing page, Vite SPA, local dev test scripts | `POST /api/review` -> `api/review.py` | End users in browser, Vercel |
| **`dashboard/`** | Next.js 16 portal, NextAuth OAuth, Prisma DB, GitHub App webhook | PostgreSQL, GitHub App API (`@octokit/auth-app`), `@google/genai` | Team admins, GitHub webhook events, optionally `gitowl/dashboard.py` |
| **`tests/`** | Automated Pytest unit & integration suite (166 passing) | `gitowl/*` | Developers, `.github/workflows/ci.yml` |
| **`.github/`** | CI, PR review workflow, PyPI OIDC publish, issue/PR templates | `gitowl`, `requirements-dev.txt`, `gitowl/eval` | GitHub Actions |
| **`examples/`** | Ready-to-copy workflow template for users | `pip install gitowl` | External repos & `.github/workflows/gitowl-review.yml` |
| **`demo/`** | Intentionally insecure sample files for demos | None (standalone) | Manual demos / blog posts / screenshots |
| **`docs/`** | Brand assets (`logo.svg`, `owl.png`, `owl_round.png`) | None (static assets) | `README.md`, `gitowl/comment.py` |

### 12.3 Complete File-by-File Explanation (Every Folder & Every File)

#### Root Directory Files

- **`.env.example`** (1,580 bytes)
  - **What it does:** Safe template documenting environment variables (`AI_PROVIDER`, `AI_BASE_URL`, `AI_MODEL`, `AI_API_KEY`, `GITHUB_TOKEN`, `SEMGREP_TIMEOUT_SECONDS`, `MAX_DIFF_LINES`, `LOG_LEVEL`).
- **`.gitignore`** (1,028 bytes)
  - **What it does:** Prevents committing secrets (`.env`, `.env.*`, `*.pem`, `*.key`), virtualenvs, `node_modules`, build outputs, and caches.
- **`.pre-commit-config.yaml`** (538 bytes)
  - **What it does:** Local git hook configuration to run formatting/linting checks automatically before commits.
- **`ai-test.js`** (148 bytes, 3 lines)
  - **What it does:** Small scratch JavaScript file at repo root used during manual testing.
- **`LICENSE`** (1,077 bytes)
  - **What it does:** MIT Open-Source License text.
- **`pyproject.toml`** (2,136 bytes)
  - **What it does:** Python packaging & tool config (`gitowl==0.1.0`, Python `>=3.11`, optional `semgrep` extra, console script `gitowl = gitowl.cli:main`, `mypy` strict mode, `ruff`/`black`/`isort`, `pytest`).
- **`README.md`** (19,652 bytes)
  - **What it does:** Main repository documentation, badges, quickstart, architecture Mermaid diagram, and setup instructions.
- **`requirements-dev.txt`** (299 bytes)
  - **What it does:** Development/CI dependencies extending `requirements.txt` with `pytest`, `pytest-cov`, `ruff`, `black`, `isort`, `mypy`, `pip-audit`, `pre-commit`.
- **`requirements.txt`** (338 bytes)
  - **What it does:** Pinned runtime dependencies for the core engine (`httpx`, `python-dotenv`, `semgrep`, `unidiff`).
- **`test.diff`** (1,452 bytes)
  - **What it does:** Sample unified diff file at repo root for quick local CLI testing (`gitowl review-diff test.diff`).
- **`vercel.json`** (248 bytes)
  - **What it does:** Root Vercel deployment config for Playground: builds `playground/web` to `playground/web/dist` and rewrites `/api/(.*)` to Python serverless function `/api/review`.

#### Folder: `gitowl/` (52 files)

- **`gitowl/__init__.py`** (101 bytes, 3 lines)
  - **What it does:** Marks `gitowl` as a Python package and exports `__version__ = '0.1.0'`.
  - **Connected / imported by:** `gitowl/cli.py`
- **`gitowl/__main__.py`** (152 bytes, 6 lines)
  - **What it does:** Enables running `python -m gitowl` as an alias for `gitowl.cli:main`.
- **`gitowl/ai_client/__init__.py`** (445 bytes, 15 lines)
  - **What it does:** Re-exports `AIProvider`, `AIProviderError`, `get_provider`, and `register_provider`.
- **`gitowl/ai_client/base.py`** (1,500 bytes, 44 lines)
  - **What it does:** Abstract base class `AIProvider` defining required `review()` and optional `describe()` contract plus `AIProviderError`.
  - **Connected / imported by:** `api/review.py`, `gitowl/cli.py`, `playground/scratch.py`
- **`gitowl/ai_client/ollama.py`** (829 bytes, 24 lines)
  - **What it does:** Zero-cost local Ollama provider inheriting `OpenAICompatibleProvider` with `requires_api_key = False` and automatic `/v1` suffix normalization.
- **`gitowl/ai_client/openai_compatible.py`** (6,149 bytes, 160 lines)
  - **What it does:** Shared `/chat/completions` provider (`OpenAICompatibleProvider`) plus `OpenRouterProvider` (adds attribution headers) and `OpenAIProvider`. Uses `httpx.post` with 120s timeout and `temperature: 0.1`.
- **`gitowl/ai_client/prompt.py`** (7,476 bytes, 187 lines)
  - **What it does:** Constructs review and describe prompts (wrapping untrusted diffs in `<diff>` tags), extracts JSON tolerantly (`_extract_json`), coerces enums safely, cleans fenced suggestions, and separates dismissed Semgrep rules.
  - **Defined symbols:** `def build_user_prompt()`, `def _extract_json()`, `def _coerce_risk()`, `def _coerce_severity()`, `def _clean_suggestion()`, `def parse_review_response()`, `def build_describe_prompt()`, `def parse_describe_response()`
  - **Key imports:** `__future__ (annotations)`, `json`, `gitowl.models (Finding, FindingSource, PrDescription, ReviewResult, RiskLevel, Severity)`
- **`gitowl/ai_client/README.md`** (1,359 bytes)
  - **What it does:** Documentation / guide file for this folder.
- **`gitowl/ai_client/registry.py`** (1,589 bytes, 45 lines)
  - **What it does:** Plugin registry mapping lowercase provider names to `AIProvider` subclasses via `@register_provider`.
  - **Connected / imported by:** `gitowl/cli.py`
- **`gitowl/cli.py`** (12,472 bytes, 340 lines)
  - **What it does:** CLI entrypoint defining subcommands (`review-diff`, `review-pr`, `describe-diff`, `describe-pr`, `providers`). Orchestrates UTF-8 console output, optional Semgrep scan, optional dashboard policy override/metrics, GitHub comment/Check Run/inline suggestion posting, and exit codes (`0`, `2`, `3`).
  - **Defined symbols:** `def _run_semgrep_if_available()`, `def _force_utf8_output()`, `def _load_diff()`, `def _emit()`, `def cmd_review_diff()`, `def cmd_review_pr()`, `def _risk_conclusion()`, `def _check_title()`, `def _post_check_run_best_effort()`, `def _post_error()`, `def cmd_describe_diff()`, `def cmd_describe_pr()` …
  - **Key imports:** `__future__ (annotations)`, `argparse`, `sys`, `pathlib (Path)`, `gitowl (__version__)`, `gitowl.ai_client.base (AIProviderError)`, `gitowl.ai_client.registry (available_providers)`, `gitowl.comment (render_comment, render_error_comment)` …
- **`gitowl/comment.py`** (4,332 bytes, 136 lines)
  - **What it does:** Renders `ReviewResult` into branded GitHub Markdown with `<!-- gitowl-review -->` idempotency marker, risk badge, diff stats, inline `suggestion` blocks, collapsed dismissed Semgrep false positives, and usage footer. Also provides `render_error_comment()`.
  - **Defined symbols:** `def _finding_line()`, `def render_error_comment()`, `def render_comment()`, `def _footer()`
  - **Key imports:** `__future__ (annotations)`, `gitowl.diff_utils (DiffStats)`, `gitowl.models (Finding, ReviewResult, RiskLevel, Severity)`
  - **Connected / imported by:** `gitowl/cli.py`, `gitowl/github_client.py`
- **`gitowl/config.py`** (6,209 bytes, 174 lines)
  - **What it does:** Layered config loader (`defaults < .gitowl.toml < env vars`) using stdlib `tomllib` and `python-dotenv` (`override=False`). Defines frozen dataclasses `AIConfig`, `ReviewPolicy`, `Config`, and `ConfigError`.
  - **Connected / imported by:** `api/review.py`, `gitowl/cli.py`, `gitowl/dashboard.py`, `playground/scratch.py`
- **`gitowl/dashboard.py`** (3,448 bytes, 100 lines)
  - **What it does:** Optional best-effort client for `GITOWL_DASHBOARD_URL`: `fetch_policy_override()` (only `403` raises `PolicyDisabled`; all other errors fail open) and `send_usage_metrics()` (never raises).
  - **Defined symbols:** `class PolicyDisabled`, `def fetch_policy_override()`, `def send_usage_metrics()`
  - **Key imports:** `__future__ (annotations)`, `dataclasses`, `logging`, `os`, `httpx`, `gitowl.config (Config)`, `gitowl.models (ReviewResult, Severity)`
- **`gitowl/describe.py`** (2,340 bytes, 60 lines)
  - **What it does:** Generates PR descriptions via `provider.describe()` and merges them idempotently into PR bodies between `<!-- gitowl-describe:begin -->` and `<!-- gitowl-describe:end -->` markers.
  - **Connected / imported by:** `gitowl/cli.py`
- **`gitowl/diff_utils.py`** (4,398 bytes, 129 lines)
  - **What it does:** Unified diff utilities powered by `unidiff.PatchSet`: `parse_stats()` (with `_naive_stats()` fallback), `commentable_lines()` (prevents GitHub 422 errors on inline comments), and `compress_diff()` (truncates body lines while preserving diff headers).
  - **Connected / imported by:** `gitowl/comment.py`
- **`gitowl/eval/__init__.py`** (2,943 bytes, 80 lines)
  - **What it does:** Eval harness loader & runner (`load_cases`, `run_eval`). Importing it registers `eval-mock` via side-effect import of `mock_provider`.
- **`gitowl/eval/__main__.py`** (5,134 bytes, 158 lines)
  - **What it does:** CLI runner (`python -m gitowl.eval`) supporting `--live`, `--cases`, `--json`, and `--fail-under F1`.
- **`gitowl/eval/cases/benign_rename.diff`** (326 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/benign_rename.expected.json`** (144 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/clean.diff`** (262 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/clean.expected.json`** (90 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/command_injection.diff`** (231 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/command_injection.expected.json`** (248 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/eval_input.diff`** (227 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/eval_input.expected.json`** (179 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/hardcoded_secret.diff`** (200 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/hardcoded_secret.expected.json`** (161 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/multi_bug.diff`** (369 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/multi_bug.expected.json`** (299 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/shell_injection.diff`** (216 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/shell_injection.expected.json`** (243 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/sql_fstring.diff`** (292 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/sql_fstring.expected.json`** (207 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/sql_injection.diff`** (253 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/sql_injection.expected.json`** (177 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/unsafe_deserialization.diff`** (230 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/unsafe_deserialization.expected.json`** (212 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/weak_hash.diff`** (273 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/weak_hash.expected.json`** (162 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/cases/yaml_load.diff`** (273 bytes)
  - **What it does:** Unified diff test case containing a seeded bug (or clean change) for the eval harness.
- **`gitowl/eval/cases/yaml_load.expected.json`** (255 bytes)
  - **What it does:** Ground-truth expected bug manifest (`file`, `line`, `kind`, `line_tolerance`) paired with its `.diff` file.
- **`gitowl/eval/mock_provider.py`** (4,539 bytes, 118 lines)
  - **What it does:** Offline regex-based `MockProvider` (`eval-mock`) with 5 detectors; intentionally omits `subprocess(..., shell=True)` to validate false-negative counting.
- **`gitowl/eval/scoring.py`** (4,112 bytes, 133 lines)
  - **What it does:** Pure deterministic greedy bipartite matching and micro-averaged Precision/Recall/F1 scoring math.
- **`gitowl/github_client.py`** (7,251 bytes, 173 lines)
  - **What it does:** Minimal `httpx` REST client for GitHub API (`2022-11-28`): fetch diff/body/SHA, update PR body, post/update marker comment, batch inline review suggestions, and post GitHub Check Runs.
  - **Defined symbols:** `class GitHubError`, `class GitHubClient` [_headers, fetch_pr_diff, fetch_pr_body, update_pr_body, post_review_comments, _existing_comment_id]
  - **Key imports:** `__future__ (annotations)`, `httpx`, `gitowl.comment (COMMENT_MARKER)`, `gitowl.logging_config (get_logger)`, `gitowl.suggest (InlineSuggestion)`
- **`gitowl/logging_config.py`** (808 bytes, 29 lines)
  - **What it does:** Configures root logger once honoring `LOG_LEVEL` env var with clean timestamped format.
  - **Connected / imported by:** `gitowl/cli.py`, `gitowl/github_client.py`
- **`gitowl/models.py`** (2,819 bytes, 100 lines)
  - **What it does:** Shared domain contracts across the entire Python engine: `RiskLevel`, `Severity`, `FindingSource`, `Finding`, frozen `UsageStats`, `ReviewResult`, and `PrDescription`.
  - **Defined symbols:** `class RiskLevel`, `class Severity`, `class FindingSource`, `class Finding` [location], `class UsageStats`, `class ReviewResult`, `class PrDescription`
  - **Key imports:** `__future__ (annotations)`, `dataclasses (dataclass, field)`, `enum (Enum)`
  - **Connected / imported by:** `gitowl/ai_client/prompt.py`, `gitowl/comment.py`, `gitowl/dashboard.py`
- **`gitowl/policy.py`** (2,562 bytes, 69 lines)
  - **What it does:** Pure policy filter (`apply_policy`) dropping ignored paths (`fnmatch` normalized for Windows paths, matching bare and `**/pattern`) and findings below `min_severity`. Runs BEFORE risk scoring.
- **`gitowl/pricing.py`** (2,767 bytes, 70 lines)
  - **What it does:** Token-to-USD cost estimator (`PricingTable`) combining `DEFAULT_PRICING` with `.gitowl.toml` `[pricing]` overrides. Returns `None` for unknown models instead of guessing.
- **`gitowl/reviewer.py`** (4,034 bytes, 117 lines)
  - **What it does:** Heart of GitOwl: `review_diff()` runs `parse_stats -> compress_diff -> provider.review -> apply_policy -> _record_cost -> heuristic_risk -> reconcile`. Also exposes `empty_review()`.
  - **Connected / imported by:** `api/review.py`, `gitowl/cli.py`, `playground/scratch.py`
- **`gitowl/risk.py`** (2,391 bytes, 68 lines)
  - **What it does:** Independent deterministic risk scorer combining diff size, sensitive path fragments (`_SENSITIVE_HINTS`), and finding severities. `reconcile()` takes the higher of AI risk vs heuristic risk.
- **`gitowl/semgrep_runner.py`** (4,665 bytes, 138 lines)
  - **What it does:** Optional Semgrep SAST wrapper (`is_available()` via `shutil.which`, `scan_paths()`, `parse_semgrep_json()`, `scan_diff_files()`, `write_temp_and_scan()`). Treats exit code 1 as normal findings.
- **`gitowl/suggest.py`** (2,241 bytes, 60 lines)
  - **What it does:** Converts findings with concrete `suggestion` code into `InlineSuggestion` objects, strictly filtering against `commentable_lines(diff)` so GitHub's batched Reviews API never returns `422`.
  - **Connected / imported by:** `gitowl/github_client.py`

#### Folder: `api/` (2 files)

- **`api/requirements.txt`** (395 bytes)
  - **What it does:** Serverless Python dependencies for Vercel (mirrors root `requirements.txt` minus `semgrep`, plus `fastapi` and `pydantic`).
- **`api/review.py`** (2,693 bytes, 91 lines)
  - **What it does:** Thin FastAPI Vercel serverless function exposing `POST /api/review`. Validates non-empty diff and `MAX_LINES = 500`, inserts repo root into `sys.path`, loads config via `load_config()`, invokes `gitowl.reviewer.review_diff(..., semgrep_findings=[])`, and returns `ReviewResponse` JSON.
  - **Defined symbols:** `class ReviewRequest`, `class FindingOut`, `class ReviewResponse`, `def review()`
  - **Key imports:** `__future__ (annotations)`, `fastapi (FastAPI, HTTPException)`, `pydantic (BaseModel)`, `os`, `sys`, `gitowl.ai_client.base (AIProviderError)`, `gitowl.config (ConfigError, load_config)`, `gitowl.reviewer (review_diff)`

#### Folder: `playground/` (54 files)

- **`playground/.env.example`** (0 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/README.md`** (1,713 bytes)
  - **What it does:** Documentation / guide file for this folder.
- **`playground/scratch.py`** (673 bytes, 27 lines)
  - **What it does:** Python module / fixture file.
  - **Key imports:** `os`, `dotenv (load_dotenv)`, `gitowl.config (load_config)`, `gitowl.reviewer (review_diff)`, `gitowl.ai_client.base (AIProviderError)`
- **`playground/test_gemini.py`** (905 bytes, 34 lines)
  - **What it does:** Python module / fixture file.
  - **Key imports:** `os`, `httpx`, `dotenv (load_dotenv)`
- **`playground/web/.gitignore`** (277 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/.oxlintrc.json`** (253 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/index.html`** (663 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/package.json`** (691 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/public/favicon.svg`** (1,306 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`playground/web/public/icons.svg`** (5,055 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`playground/web/public/owl.png`** (374,254 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`playground/web/src/api.ts`** (2,741 bytes, 113 lines)
  - **What it does:** Frontend API client (`reviewDiff`) calling `POST /api/review`, plus TypeScript types and 4 built-in example diffs (`EXAMPLES`).
  - **Exports:** `EXAMPLES`, `EXAMPLE_DIFF`, `Example`, `Finding`, `ReviewApiError`, `ReviewResponse`, `reviewDiff`
  - **Connected / imported by:** `playground/web/src/App.tsx`, `playground/web/src/components/DiffInput.tsx`, `playground/web/src/components/ReviewOutput.tsx`
- **`playground/web/src/App.tsx`** (10,302 bytes, 299 lines)
  - **What it does:** Main Playground SPA orchestrating hero, sections (`HowItWorks`, `Screenshot`, `Try it live`, `Features`, `Setup`), state (`diff`, `loading`, `result`, `error`), lazy-loaded WebGL `Orb`, and GSAP `ScrollTrigger`.
  - **Imports:** `./api`, `./components/BlurText`, `./components/ClickSpark`, `./components/CustomCursor`, `./components/DiffInput`, `./components/Features`, `./components/FuzzyText`, `./components/HowItWorks` …
  - **Connected / imported by:** `playground/web/src/main.tsx`
- **`playground/web/src/components/BlurText.tsx`** (3,437 bytes, 112 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `motion/react`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/BorderGlow.css`** (4,595 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/BorderGlow.tsx`
- **`playground/web/src/components/BorderGlow.tsx`** (6,625 bytes, 191 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./BorderGlow.css`, `react`
  - **Connected / imported by:** `playground/web/src/components/HowItWorks.tsx`
- **`playground/web/src/components/ClickSpark.tsx`** (4,463 bytes, 171 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/CustomCursor.tsx`** (3,063 bytes, 90 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `CustomCursor`
  - **Imports:** `motion/react`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/DiffInput.tsx`** (3,324 bytes, 103 lines)
  - **What it does:** Example selector chips + custom syntax-highlighted unified diff editor (transparent `<textarea>` over scroll-synced `<pre>`).
  - **Exports:** `DiffInput`
  - **Imports:** `../api`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/Features.tsx`** (2,770 bytes, 84 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `Features`
  - **Imports:** `./Shuffle`, `./SpotlightCard`, `@tabler/icons-react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/FuzzyText.tsx`** (9,713 bytes, 279 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/GlitchText.css`** (2,528 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/GlitchText.tsx`
- **`playground/web/src/components/GlitchText.tsx`** (889 bytes, 38 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./GlitchText.css`
  - **Connected / imported by:** `playground/web/src/components/Setup.tsx`
- **`playground/web/src/components/GooeyNav.css`** (3,407 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/GooeyNav.tsx`
- **`playground/web/src/components/GooeyNav.tsx`** (6,824 bytes, 192 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./GooeyNav.css`, `react`
  - **Connected / imported by:** `playground/web/src/components/ResizableNavbar.tsx`
- **`playground/web/src/components/GradualBlur.css`** (522 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/GradualBlur.tsx`
- **`playground/web/src/components/GradualBlur.tsx`** (9,897 bytes, 278 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./GradualBlur.css`, `react`
- **`playground/web/src/components/HowItWorks.tsx`** (5,378 bytes, 154 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `HowItWorks`
  - **Imports:** `./BorderGlow`, `./ScrollFloat`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/LiquidButton.css`** (1,130 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/LiquidButton.tsx`
- **`playground/web/src/components/LiquidButton.tsx`** (1,078 bytes, 45 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `LiquidButton`
  - **Imports:** `./LiquidButton.css`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/Orb.css`** (126 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/Orb.tsx`
- **`playground/web/src/components/Orb.tsx`** (10,223 bytes, 316 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `Orb`
  - **Imports:** `./Orb.css`, `ogl`, `react`
- **`playground/web/src/components/ResizableNavbar.css`** (3,599 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/ResizableNavbar.tsx`
- **`playground/web/src/components/ResizableNavbar.tsx`** (6,433 bytes, 208 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `MobileNav`, `MobileNavHeader`, `MobileNavMenu`, `MobileNavToggle`, `NavBody`, `NavItems`, `Navbar`, `NavbarButton`, `NavbarLogo`
  - **Imports:** `./GooeyNav`, `./ResizableNavbar.css`, `@tabler/icons-react`, `motion/react`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/ReviewOutput.tsx`** (2,801 bytes, 84 lines)
  - **What it does:** Displays risk badge, diff stats (`+N/-M`), summary, severity-colored findings, and suggested code fixes.
  - **Exports:** `ReviewOutput`
  - **Imports:** `../api`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/Screenshot.tsx`** (734 bytes, 23 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `Screenshot`
  - **Imports:** `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/ScrollFloat.css`** (214 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/ScrollFloat.tsx`
- **`playground/web/src/components/ScrollFloat.tsx`** (2,535 bytes, 88 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `ScrollFloat`
  - **Imports:** `./ScrollFloat.css`, `gsap`, `gsap/ScrollTrigger`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`, `playground/web/src/components/HowItWorks.tsx`
- **`playground/web/src/components/Setup.tsx`** (3,432 bytes, 96 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `Setup`
  - **Imports:** `./GlitchText`, `./ShimmerButton`, `@tabler/icons-react`, `motion/react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/components/ShimmerButton.css`** (2,032 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/ShimmerButton.tsx`
- **`playground/web/src/components/ShimmerButton.tsx`** (1,377 bytes, 58 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Exports:** `ShimmerButton`
  - **Imports:** `./ShimmerButton.css`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`, `playground/web/src/components/Setup.tsx`
- **`playground/web/src/components/Shuffle.css`** (317 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/Shuffle.tsx`
- **`playground/web/src/components/Shuffle.tsx`** (12,021 bytes, 308 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./Shuffle.css`, `@gsap/react`, `gsap`, `gsap/ScrollTrigger`, `gsap/SplitText`, `react`
  - **Connected / imported by:** `playground/web/src/components/Features.tsx`
- **`playground/web/src/components/SpotlightCard.css`** (1,570 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/SpotlightCard.tsx`
- **`playground/web/src/components/SpotlightCard.tsx`** (981 bytes, 29 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./SpotlightCard.css`, `react`
  - **Connected / imported by:** `playground/web/src/components/Features.tsx`
- **`playground/web/src/components/TextType.css`** (242 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/components/TextType.tsx`
- **`playground/web/src/components/TextType.tsx`** (5,267 bytes, 135 lines)
  - **What it does:** Playground React UI / visual animation component.
  - **Imports:** `./TextType.css`, `gsap`, `react`
  - **Connected / imported by:** `playground/web/src/App.tsx`
- **`playground/web/src/floatingCursor.ts`** (3,811 bytes, 120 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `initFloatingCursor`
- **`playground/web/src/index.css`** (25,448 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `playground/web/src/main.tsx`
- **`playground/web/src/main.tsx`** (240 bytes, 10 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Imports:** `./App.tsx`, `./index.css`, `react`, `react-dom/client`
- **`playground/web/tsconfig.app.json`** (681 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/tsconfig.json`** (126 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/tsconfig.node.json`** (581 bytes)
  - **What it does:** Project configuration or support file.
- **`playground/web/vite.config.ts`** (337 bytes, 13 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Imports:** `@vitejs/plugin-react`, `vite`

#### Folder: `dashboard/` (44 files)

- **`dashboard/.gitignore`** (546 bytes)
  - **What it does:** Project configuration or support file.
- **`dashboard/AGENTS.md`** (327 bytes)
  - **What it does:** Documentation / guide file for this folder.
- **`dashboard/CLAUDE.md`** (12 bytes)
  - **What it does:** Documentation / guide file for this folder.
- **`dashboard/components.json`** (545 bytes)
  - **What it does:** Project configuration or support file.
- **`dashboard/eslint.config.mjs`** (483 bytes, 18 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Imports:** `eslint-config-next/core-web-vitals`, `eslint-config-next/typescript`, `eslint/config`
- **`dashboard/next.config.ts`** (140 bytes, 7 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Imports:** `next`
- **`dashboard/package.json`** (1,116 bytes)
  - **What it does:** Project configuration or support file.
- **`dashboard/postcss.config.mjs`** (101 bytes, 7 lines)
  - **What it does:** TypeScript/JavaScript module.
- **`dashboard/prisma/schema.prisma`** (2,304 bytes)
  - **What it does:** PostgreSQL schema via Prisma: NextAuth tables (`User`, `Account`, `Session`, `VerificationToken`) + GitOwl tables (`Repository` with `@@unique([userId, repoId])`, `ReviewLog`).
- **`dashboard/public/file.svg`** (391 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/public/gitowl-logo.svg`** (1,306 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/public/globe.svg`** (1,035 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/public/next.svg`** (1,375 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/public/vercel.svg`** (128 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/public/window.svg`** (385 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/README.md`** (724 bytes)
  - **What it does:** Documentation / guide file for this folder.
- **`dashboard/src/app/analytics/page.tsx`** (1,251 bytes, 24 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `AnalyticsPage`
  - **Imports:** `lucide-react`
- **`dashboard/src/app/api/auth/[...nextauth]/route.ts`** (167 bytes, 6 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Imports:** `@/lib/auth`, `next-auth`
- **`dashboard/src/app/api/migrate/route.ts`** (736 bytes, 21 lines)
  - **What it does:** Temporary unauthenticated `GET` route running raw `ALTER TABLE` SQL to add `ignorePaths`. Should be removed in production.
  - **Exports:** `GET`
  - **Imports:** `@/lib/prisma`, `next/server`
- **`dashboard/src/app/api/policy/route.ts`** (1,515 bytes, 45 lines)
  - **What it does:** `GET /api/policy?repo=owner/name` endpoint consumed by Python CLI `gitowl/dashboard.py`. Returns `403` if disabled, `404` if unregistered, `200` snake_case policy JSON if active.
  - **Exports:** `GET`
  - **Imports:** `@/lib/prisma`, `next/server`
- **`dashboard/src/app/api/repos/[id]/route.ts`** (1,775 bytes, 60 lines)
  - **What it does:** Authenticated, ownership-checked `PATCH` endpoint updating `minSeverity`, `aiModel`, `ignorePaths`, and `isEnabled`.
  - **Exports:** `PATCH`
  - **Imports:** `@/lib/auth`, `@/lib/prisma`, `next-auth/next`, `next/server`
- **`dashboard/src/app/api/repos/sync/route.ts`** (1,886 bytes, 61 lines)
  - **What it does:** Authenticated `POST` endpoint fetching up to 100 GitHub repos for the signed-in user and upserting them into Prisma.
  - **Exports:** `POST`
  - **Imports:** `@/lib/auth`, `@/lib/prisma`, `next-auth/next`, `next/server`
- **`dashboard/src/app/api/webhooks/github/route.ts`** (4,386 bytes, 112 lines)
  - **What it does:** GitHub App webhook receiver (`maxDuration = 60`). Verifies raw-body HMAC-SHA256 via `crypto.timingSafeEqual`, checks DB `isEnabled`, fetches PR diff via Octokit, and triggers `analyzeDiffAndPostReview()`.
  - **Exports:** `POST`, `maxDuration`
  - **Imports:** `@/lib/ai`, `@/lib/github`, `@/lib/prisma`, `crypto`, `next/server`
- **`dashboard/src/app/api/webhooks/review-completed/route.ts`** (1,492 bytes, 48 lines)
  - **What it does:** `POST` metrics ingestion endpoint writing to `ReviewLog`. Note: expects camelCase keys (mismatch with Python CLI's snake_case payload) and lacks authentication.
  - **Exports:** `POST`
  - **Imports:** `@/lib/prisma`, `next/server`
- **`dashboard/src/app/favicon.ico`** (25,931 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`dashboard/src/app/globals.css`** (1,540 bytes)
  - **What it does:** Stylesheet paired with its corresponding UI component or global layout.
  - **Connected / imported by:** `dashboard/src/app/layout.tsx`
- **`dashboard/src/app/layout.tsx`** (1,512 bytes, 35 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `RootLayout`
  - **Imports:** `./globals.css`, `@/components/Providers`, `@/components/layout/Sidebar`, `next/font/google`
- **`dashboard/src/app/page.tsx`** (2,565 bytes, 68 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `Home`
  - **Imports:** `@/components/HomeClient`, `@/lib/auth`, `@/lib/prisma`, `next-auth/next`
- **`dashboard/src/app/repositories/[id]/page.tsx`** (807 bytes, 25 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `PolicyEditorPage`
  - **Imports:** `@/components/PolicyClient`, `@/lib/auth`, `@/lib/prisma`, `next-auth/next`, `next/navigation`
- **`dashboard/src/app/repositories/page.tsx`** (4,506 bytes, 95 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `RepositoriesPage`
  - **Imports:** `@/components/SyncButton`, `@/lib/auth`, `@/lib/prisma`, `lucide-react`, `next-auth/next`, `next/link`
- **`dashboard/src/app/settings/page.tsx`** (1,224 bytes, 24 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `SettingsPage`
  - **Imports:** `lucide-react`
- **`dashboard/src/components/HomeClient.tsx`** (7,205 bytes, 148 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `HomeClient`
  - **Imports:** `framer-motion`, `lucide-react`
  - **Connected / imported by:** `dashboard/src/app/page.tsx`
- **`dashboard/src/components/layout/Sidebar.tsx`** (5,400 bytes, 107 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `Sidebar`
  - **Imports:** `framer-motion`, `lucide-react`, `next-auth/react`, `next/link`, `next/navigation`
  - **Connected / imported by:** `dashboard/src/app/layout.tsx`
- **`dashboard/src/components/PolicyClient.tsx`** (7,988 bytes, 154 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `PolicyClient`
  - **Imports:** `framer-motion`, `lucide-react`, `next/link`, `react`
  - **Connected / imported by:** `dashboard/src/app/repositories/[id]/page.tsx`
- **`dashboard/src/components/Providers.tsx`** (206 bytes, 7 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `Providers`
  - **Imports:** `next-auth/react`
  - **Connected / imported by:** `dashboard/src/app/layout.tsx`
- **`dashboard/src/components/SyncButton.tsx`** (1,223 bytes, 39 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `SyncButton`
  - **Imports:** `lucide-react`, `next/navigation`, `react`
  - **Connected / imported by:** `dashboard/src/app/repositories/page.tsx`
- **`dashboard/src/components/ui/button.tsx`** (3,298 bytes, 58 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Imports:** `@/lib/utils`, `@base-ui/react/button`, `class-variance-authority`
- **`dashboard/src/lib/ai.ts`** (3,426 bytes, 109 lines)
  - **What it does:** Dashboard webhook AI reviewer using `@google/genai` (`gemini-2.5-flash`). Posts Markdown comment via callback and logs `ReviewLog`. Note: currently ignores `model` param (hardcoded `gemini-2.5-flash`).
  - **Exports:** `analyzeDiffAndPostReview`
  - **Imports:** `./prisma`, `@google/genai`
  - **Connected / imported by:** `dashboard/src/app/api/webhooks/github/route.ts`
- **`dashboard/src/lib/auth.ts`** (930 bytes, 33 lines)
  - **What it does:** NextAuth config using `PrismaAdapter`, `GithubProvider` (`read:user user:email repo`), and JWT session strategy carrying GitHub `access_token`.
  - **Exports:** `authOptions`
  - **Imports:** `@/lib/prisma`, `@next-auth/prisma-adapter`, `next-auth`, `next-auth/providers/github`
  - **Connected / imported by:** `dashboard/src/app/api/auth/[...nextauth]/route.ts`, `dashboard/src/app/api/repos/[id]/route.ts`, `dashboard/src/app/api/repos/sync/route.ts`, `dashboard/src/app/page.tsx`, `dashboard/src/app/repositories/[id]/page.tsx`, `dashboard/src/app/repositories/page.tsx`
- **`dashboard/src/lib/github.ts`** (721 bytes, 25 lines)
  - **What it does:** Creates installation-scoped Octokit clients via `@octokit/auth-app` (`GITHUB_APP_ID` + `GITHUB_PRIVATE_KEY` with escaped newline handling).
  - **Exports:** `getInstallationOctokit`
  - **Imports:** `@octokit/auth-app`, `octokit`
  - **Connected / imported by:** `dashboard/src/app/api/webhooks/github/route.ts`
- **`dashboard/src/lib/prisma.ts`** (294 bytes, 11 lines)
  - **What it does:** Singleton `PrismaClient` stored on `global` in dev to survive Next.js hot reloads. Note: logs every SQL query (`log: ['query']`).
  - **Exports:** `prisma`
  - **Imports:** `@prisma/client`
  - **Connected / imported by:** `dashboard/src/app/api/migrate/route.ts`, `dashboard/src/app/api/policy/route.ts`, `dashboard/src/app/api/repos/[id]/route.ts`, `dashboard/src/app/api/repos/sync/route.ts`, `dashboard/src/app/api/webhooks/github/route.ts`, `dashboard/src/app/api/webhooks/review-completed/route.ts`, `dashboard/src/app/page.tsx`, `dashboard/src/app/repositories/[id]/page.tsx` …
- **`dashboard/src/lib/utils.ts`** (166 bytes, 6 lines)
  - **What it does:** TypeScript/JavaScript module.
  - **Exports:** `cn`
  - **Imports:** `clsx`, `tailwind-merge`
  - **Connected / imported by:** `dashboard/src/components/ui/button.tsx`
- **`dashboard/tsconfig.json`** (704 bytes)
  - **What it does:** Project configuration or support file.
- **`dashboard/vercel.json`** (93 bytes)
  - **What it does:** Project configuration or support file.

#### Folder: `tests/` (18 files)

- **`tests/__init__.py`** (0 bytes, 0 lines)
  - **What it does:** Python module / fixture file.
- **`tests/conftest.py`** (814 bytes, 33 lines)
  - **What it does:** (syntax error)
- **`tests/fixtures/sample.diff`** (337 bytes)
  - **What it does:** Project configuration or support file.
- **`tests/test_cli.py`** (12,889 bytes, 319 lines)
  - **What it does:** (syntax error)
- **`tests/test_comment.py`** (4,292 bytes, 142 lines)
  - **What it does:** (syntax error)
- **`tests/test_config.py`** (4,557 bytes, 127 lines)
  - **What it does:** (syntax error)
- **`tests/test_describe.py`** (4,560 bytes, 130 lines)
  - **What it does:** (syntax error)
- **`tests/test_diff_utils.py`** (1,134 bytes, 33 lines)
  - **What it does:** (syntax error)
- **`tests/test_eval.py`** (6,619 bytes, 187 lines)
  - **What it does:** (syntax error)
- **`tests/test_github_client.py`** (7,763 bytes, 194 lines)
  - **What it does:** (syntax error)
- **`tests/test_policy.py`** (3,653 bytes, 96 lines)
  - **What it does:** (syntax error)
- **`tests/test_pricing.py`** (1,807 bytes, 48 lines)
  - **What it does:** (syntax error)
- **`tests/test_prompt_parsing.py`** (5,606 bytes, 167 lines)
  - **What it does:** (syntax error)
- **`tests/test_providers.py`** (4,529 bytes, 120 lines)
  - **What it does:** (syntax error)
- **`tests/test_reviewer.py`** (6,527 bytes, 161 lines)
  - **What it does:** (syntax error)
- **`tests/test_risk.py`** (1,805 bytes, 51 lines)
  - **What it does:** (syntax error)
- **`tests/test_semgrep_runner.py`** (1,300 bytes, 43 lines)
  - **What it does:** (syntax error)
- **`tests/test_suggest.py`** (2,994 bytes, 92 lines)
  - **What it does:** (syntax error)

#### Folder: `.github/` (6 files)

- **`.github/ISSUE_TEMPLATE/bug_report.md`** (503 bytes)
  - **What it does:** GitHub community template standardizing issue/PR submissions.
- **`.github/ISSUE_TEMPLATE/feature_request.md`** (486 bytes)
  - **What it does:** GitHub community template standardizing issue/PR submissions.
- **`.github/PULL_REQUEST_TEMPLATE.md`** (767 bytes)
  - **What it does:** GitHub community template standardizing issue/PR submissions.
- **`.github/workflows/ci.yml`** (1,647 bytes)
  - **What it does:** Project configuration or support file.
- **`.github/workflows/gitowl-review.yml`** (1,609 bytes)
  - **What it does:** Project configuration or support file.
- **`.github/workflows/publish.yml`** (1,345 bytes)
  - **What it does:** Project configuration or support file.

#### Folder: `examples/` (1 files)

- **`examples/gitowl-review.yml`** (1,609 bytes)
  - **What it does:** Project configuration or support file.

#### Folder: `demo/` (3 files)

- **`demo/insecure.py`** (324 bytes, 10 lines)
  - **What it does:** Python module / fixture file.
  - **Defined symbols:** `def run_cmd()`, `def hash_pass()`
  - **Key imports:** `subprocess`, `hashlib`
- **`demo/insecure_example.py`** (366 bytes, 15 lines)
  - **What it does:** Python module / fixture file.
  - **Defined symbols:** `def hash_password()`, `def run_command()`
  - **Key imports:** `hashlib`, `subprocess`
- **`demo/test66`** (218 bytes)
  - **What it does:** Intentionally vulnerable sample code file used for manual GitOwl demos.

#### Folder: `docs/` (3 files)

- **`docs/logo.svg`** (804 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`docs/owl.png`** (374,254 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.
- **`docs/owl_round.png`** (383,401 bytes)
  - **What it does:** Static image/icon brand asset used by the UI, README, or PR comment header.



---

## 13. Deep File-by-File Functional Walkthrough (Plain-English + Engineering Detail)

> **Purpose:** Section 12.3 gave you the fast symbol/import index for all 194 files. This section replaces terse bullet notes with a **proper, deep walkthrough** explaining *what is actually written inside each file*, *how it executes step by step*, *what goes in and comes out*, *who calls it and whom it calls*, and *what can break*. Nothing above has been removed or altered.

---

### 13.1 Core Engine — `gitowl/`

#### `gitowl/__init__.py` & `gitowl/__main__.py`
- **Why they exist:** Every Python package needs `__init__.py` to be importable and a single place for its version (`__version__ = "0.1.0"`). `__main__.py` lets you run `python -m gitowl ...` even without relying on the `gitowl` console script on `PATH` (super useful in virtualenvs on Windows).
- **Working:** `__main__.py` imports `main` from `gitowl.cli` and executes `raise SystemExit(main())`, so the CLI's integer exit code (`0`, `2`, `3`) propagates directly to the OS shell or GitHub Actions runner.

#### `gitowl/models.py`
- **Why it exists:** Acts as the **shared contract (language)** that every module speaks. Without it, `semgrep_runner.py`, `prompt.py`, `policy.py`, `risk.py`, and `comment.py` would pass brittle raw dicts around with mismatched keys.
- **What is inside:**
  - `RiskLevel(str, Enum)`: `LOW = "Low"`, `MEDIUM = "Medium"`, `HIGH = "High"`. Inheriting from `str` means values print and JSON-serialize cleanly without extra conversion.
  - `Severity(str, Enum)`: `INFO = "info"`, `WARNING = "warning"`, `ERROR = "error"`.
  - `FindingSource(str, Enum)`: `SEMGREP = "semgrep"` or `AI = "ai"` so we always know where a finding originated.
  - `Finding` dataclass: `source`, `severity`, `title`, `message`, optional `file`, `line`, `rule_id`, and `suggestion` (drop-in replacement code). Its `location()` helper returns `"(general)"`, `"file"`, or `"file:line"`.
  - `UsageStats` (`frozen=True`): immutable snapshot of `model`, `prompt_tokens`, `completion_tokens`, `total_tokens`, `latency_ms`, and `estimated_cost_usd` (`None` if pricing is unknown).
  - `ReviewResult`: holds `summary`, `risk`, `findings`, `dismissed` (Semgrep false positives filtered by the AI), and `usage`.
  - `PrDescription`: holds `title`, `summary`, and `changes` list for `describe-diff` / `describe-pr`.
- **Connections:** Imported by almost every Python file in `gitowl/` and `tests/`.

#### `gitowl/logging_config.py`
- **Why it exists:** Prevents duplicate log handlers or unconfigured silent loggers when GitOwl is invoked either via CLI or imported as a library inside `api/review.py`.
- **Working:** Uses a module-level guard `_CONFIGURED = False`. The first call to `get_logger(name)` triggers `setup_logging()`, reads `LOG_LEVEL` (default `INFO`), formats logs as `HH:MM:SS LEVEL   module: message`, and flips `_CONFIGURED = True` so subsequent imports are no-ops.

#### `gitowl/config.py`
- **Why it exists:** Centralizes every runtime setting and enforces a strict, predictable **precedence hierarchy**:
  $$\text{built-in defaults} < \text{.gitowl.toml (repo policy)} < \text{environment variables (OS / CI secrets)}$$
- **Step-by-step execution of `load_config(config_path=None)`:**
  1. At module import time, `load_dotenv(override=False)` loads `.env` if present, **without** overwriting real CI/OS environment variables.
  2. `_load_toml()` opens `./.gitowl.toml` (or `config_path` in tests) with Python 3.11's stdlib `tomllib`. Missing file returns `{}`; broken TOML raises `ConfigError`.
  3. Reads `[ai]` table, `[review]` table (`_review_policy()` validates `min_severity` enum and checks `ignore_paths` is a list of strings), and `[pricing]` table (`_pricing_overrides()` checks every model maps to `[input_per_1m, output_per_1m]` numbers — explicitly rejecting `bool` because in Python `isinstance(True, int)` is `True`!).
  4. Environment variables override `provider`, `model`, `base_url`, and **exclusively** supply `AI_API_KEY` and `GITHUB_TOKEN` (never read from `.gitowl.toml` so secrets aren't accidentally committed).
  5. Returns frozen `Config` containing frozen `AIConfig` and `ReviewPolicy`.
- **Edge cases:** Invalid integer for `MAX_DIFF_LINES` or `SEMGREP_TIMEOUT_SECONDS` raises `ConfigError` with a clear message.

#### `gitowl/diff_utils.py`
- **Why it exists:** LLMs have context limits, GitHub's inline review API is strict about line numbers, and risk scoring needs diff size metrics.
- **Functions explained:**
  - `parse_stats(diff)`: Feeds unified diff text into `unidiff.PatchSet(diff)` to count `files_changed`, `added_lines`, `removed_lines`, and `changed_files`. If `unidiff` throws (e.g., a truncated snippet pasted into the playground with wrong hunk header counts), it logs a warning and falls back to `_naive_stats()`, which scans `+++`/`---`, `+`, and `-` lines directly.
  - `commentable_lines(diff)`: Walks every hunk of every file and collects `line.target_line_no` **only** where `line.is_added or line.is_context`. Why? GitHub's Reviews API returns `422 Unprocessable Entity` if you attach an inline comment to a removed line or a line outside the diff hunk.
  - `compress_diff(diff, max_lines)`: If the diff fits in `max_lines`, returns it unchanged. Otherwise keeps **all structural headers** (`diff `, `index `, `--- `, `+++ `, `@@`) plus body lines until `budget == 0`, then appends a clear truncation marker so the LLM knows content was elided.
- **Connected by:** `reviewer.py`, `suggest.py`, `cli.py`, `test_diff_utils.py`.

#### `gitowl/policy.py`
- **Why it exists:** Teams want to suppress noise (e.g., ignore `tests/**`, `**/*.md`, or drop `info` findings) using `.gitowl.toml` without changing prompts.
- **Working:**
  - `severity_rank()` maps `INFO -> 0`, `WARNING -> 1`, `ERROR -> 2`.
  - `is_ignored(path, patterns)` normalizes Windows backslashes (`\` → `/`) and tests both `fnmatch(normalized, pattern)` and `fnmatch(normalized, f"**/{pattern}")` so a simple rule like `*.md` matches nested files like `docs/guide.md`.
  - `apply_policy(findings, policy)` drops any finding whose file matches `ignore_paths` or whose severity is below `min_severity`. Findings with `file=None` (general PR observations) are never path-ignored — only the severity gate applies.
- **Design decision:** Runs in `reviewer.py` **before** `heuristic_risk()` so ignored/sub-threshold findings never inflate the PR risk score.

#### `gitowl/risk.py`
- **Why it exists:** LLMs can occasionally under-report risk (especially if tricked by comments inside the diff or unsure about change size). This module provides an **independent deterministic safety floor**.
- **Working:**
  - `touches_sensitive_paths()` checks case-insensitively if any changed file contains fragments like `auth`, `login`, `password`, `secret`, `token`, `crypto`, `security`, `payment`, `migration`, `Dockerfile`, `.github/workflows`, `requirements`, `settings`.
  - `heuristic_risk(stats, findings)` returns:
    - **HIGH** if any `ERROR` finding exists, OR (sensitive path AND ≥50 changed lines), OR ≥500 changed lines, OR ≥15 files changed.
    - **MEDIUM** if any `WARNING` finding exists, OR sensitive path touched, OR ≥100 changed lines, OR ≥5 files changed.
    - **LOW** otherwise.
  - `reconcile(ai_risk, heuristic)` returns whichever level has the higher rank (`LOW=0 < MEDIUM=1 < HIGH=2`). It can **only escalate** risk, never downgrade it.

#### `gitowl/pricing.py`
- **Why it exists:** Tracks how much each AI review costs so teams can monitor spend without guessing numbers.
- **Working:** `PricingTable` merges `DEFAULT_PRICING` (USD per 1M input/output tokens for common OpenAI/Anthropic models) with repo-specific `[pricing]` overrides from `.gitowl.toml` (overrides win, lookups are case-insensitive). `estimate_cost()` computes `(prompt_tokens * input_price + completion_tokens * output_price) / 1_000_000` rounded to 6 decimal places, or returns `None` if the model isn't in the table (never fabricates a price!).

#### `gitowl/semgrep_runner.py`
- **Why it exists:** Pairs fast deterministic SAST (catching known CVEs/patterns) with LLM reasoning.
- **Working:**
  - `is_available()` checks `shutil.which("semgrep") is not None`. Because Semgrep is an optional extra (`pip install "gitowl[semgrep]"`), GitOwl gracefully skips SAST when absent.
  - `scan_diff_files()` filters to files that actually exist locally (skipping deleted/renamed files).
  - `scan_paths()` invokes `semgrep --config auto --json --quiet --timeout N <paths>` with `shell=False` and a subprocess timeout of `timeout_seconds + 30`. **Crucial nuance:** Semgrep exits with code `1` when it finds bugs, so exit codes `0` and `1` are both treated as valid runs!
  - `parse_semgrep_json()` normalizes each result into a `Finding(source=FindingSource.SEMGREP, ...)`.
  - `write_temp_and_scan()` writes post-change content to a temporary file, scans it, and guarantees cleanup via `finally: Path(tmp_path).unlink(missing_ok=True)`.

#### `gitowl/reviewer.py`
- **Why it exists:** The central orchestrator — deliberately **I/O-light** (takes a diff string, `Config`, and optional Semgrep findings) so the CLI, Playground API, and Eval harness all reuse the exact same pipeline.
- **Execution sequence in `review_diff()`:**
  1. `parse_stats(diff)` → `DiffStats`.
  2. `compress_diff(diff, config.max_diff_lines)` → `prepared`.
  3. `get_provider(config.ai).review(prepared, findings)` → `ReviewResult` (with raw token counts & latency).
  4. `apply_policy(result.findings, config.policy)` → drops ignored/low-severity findings.
  5. `_record_cost(result, config)` → fills `estimated_cost_usd` via `dataclasses.replace()` and logs tokens/cost/latency.
  6. `heuristic_risk(stats, result.findings)` + `reconcile(result.risk, heuristic)` → final `RiskLevel`.
  7. Returns `Review(result=result, stats=stats)`.
- Also provides `empty_review(reason)` for empty diffs so callers don't waste an AI API call.

#### `gitowl/describe.py`
- **Why it exists:** Separate workflow from code review — writes a clean PR title, prose summary, and bulleted change list straight into the PR description.
- **Working:** `describe_diff()` calls `provider.describe(diff)`. `render_description()` formats Markdown. `merge_into_body()` wraps the section in `<!-- gitowl-describe:begin -->` and `<!-- gitowl-describe:end -->`: on first run it appends below any hand-written author text; on re-runs it replaces only the text between the markers, leaving the rest untouched.

#### `gitowl/suggest.py`
- **Why it exists:** Turns `Finding.suggestion` strings into GitHub's native one-click **"Commit suggestion"** inline review comments.
- **Working:** `build_inline_suggestions(findings, diff)` computes `eligible = commentable_lines(diff)` and skips any finding missing `suggestion`, `file`, or `line`, or pointing outside `eligible[f.file]`. Returns a list of frozen `InlineSuggestion(path, line, body)` objects.

#### `gitowl/comment.py`
- **Why it exists:** Centralizes all PR comment Markdown formatting so the CLI and GitHub Actions produce consistent, branded comments.
- **Working:**
  - Starts every comment with `<!-- gitowl-review -->` (`COMMENT_MARKER`) so `GitHubClient` can find and update it idempotently.
  - Renders logo header, risk badge + stats (`files`, `+added/-removed`), summary, severity-iconed findings with optional `suggestion` blocks, a collapsed `<details>` block for Semgrep findings dismissed as false positives, and an attribution footer with model, tokens, cost, and latency.
  - `render_error_comment(error_msg)` generates a visible branded troubleshooting comment when GitHub/AI fails under `--post`.

#### `gitowl/github_client.py`
- **Why it exists:** Thin, zero-SDK wrapper over the subset of GitHub REST API v3 (`X-GitHub-Api-Version: 2022-11-28`) that GitOwl needs.
- **Methods:**
  - `fetch_pr_diff()` sends `Accept: application/vnd.github.v3.diff` with `follow_redirects=True`.
  - `fetch_pr_body()` / `update_pr_body()` read/patch the PR description (`describe-pr`).
  - `fetch_pr_sha()` reads `head.sha` so Check Runs attach to the latest commit.
  - `_existing_comment_id()` scans PR issue comments for `COMMENT_MARKER` (note: only first page / 30 comments — no pagination yet).
  - `post_or_update_comment()` `PATCH`es the existing comment if found, otherwise `POST`s a new one.
  - `post_review_comments()` batches all `InlineSuggestion`s into one `event: "COMMENT"` review (no-op if empty).
  - `post_check_run()` creates a completed GitHub Check Run (`success` / `neutral` / `failure`) with the full Markdown review in its Details panel.

#### `gitowl/dashboard.py`
- **Why it exists:** Optional bridge letting teams manage policy centrally from the Next.js Dashboard and record review metrics.
- **Design philosophy:** **Fail-open** so a dashboard outage never breaks CI/CD PR reviews!
  - `fetch_policy_override(repo, config)`: If `GITOWL_DASHBOARD_URL` is unset, returns local `config`. Calls `GET {url}/api/policy?repo={repo}` (5s timeout). Only **`403`** raises `PolicyDisabled` (admin intentionally turned reviews off). Any other status/network/JSON error logs a warning and falls back to `.gitowl.toml`.
  - `send_usage_metrics(repo, pr_number, result)`: Best-effort `POST` to `GITOWL_DASHBOARD_URL`; swallows HTTP errors. *(Known bug documented in Section 6.2: sends snake_case keys while `review-completed/route.ts` expects camelCase.)*

#### `gitowl/cli.py`
- **Why it exists:** Wires together argument parsing, config, logging, Semgrep, dashboard bridge, reviewer, and GitHub client.
- **Key details:**
  - `_force_utf8_output()` reconfigures stdout/stderr to UTF-8 on Windows (which defaults to `cp1252` and would otherwise crash printing emojis like `🦉` / `🚨`).
  - Subcommands: `review-diff`, `review-pr` (`--post`, `--suggest`, `--no-semgrep`), `describe-diff`, `describe-pr` (`--post`), `providers`.
  - Exit codes: `0` success/disabled/empty, `2` `ConfigError` or `GitHubError`, `3` `AIProviderError`.
  - Under `review-pr --post`, GitHub/AI failures also call `_post_error()` to post a visible error comment and failing Check Run.

---

### 13.2 AI Client Layer — `gitowl/ai_client/`

#### `gitowl/ai_client/base.py` & `registry.py` & `__init__.py`
- **Why they exist:** Implement the **Strategy + Registry pattern** so adding a new LLM provider never requires editing `reviewer.py` or `cli.py`.
- **Working:** `AIProvider` is an ABC requiring `review(diff, findings) -> ReviewResult` and providing a default `describe(diff)` that raises `AIProviderError` (overridden by real chat providers). `registry.py` stores subclasses in `_REGISTRY` keyed by lowercase `name`; `@register_provider` registers `OpenRouterProvider`, `OpenAIProvider`, and `OllamaProvider` at import time (and `eval/mock_provider.py` registers `eval-mock` when `gitowl.eval` is imported).

#### `gitowl/ai_client/openai_compatible.py` & `ollama.py`
- **Why they exist:** OpenRouter, OpenAI, Gemini's OpenAI compatibility endpoint, Sybil Hub, and local Ollama all speak the exact same `/chat/completions` JSON protocol. Sharing one base class avoids duplicating HTTP, timeout, error handling, JSON parsing, and token extraction code.
- **Working:**
  - `_post_chat()` checks `_require_key()`, sends `POST {base_url}/chat/completions` with `temperature: 0.1` and `timeout=120.0`, measures wall-clock latency with `time.perf_counter()`, extracts `choices[0].message.content`, and translates any HTTP/JSON shape error into `AIProviderError`.
  - `OpenRouterProvider` overrides `_headers()` to attach optional attribution headers (`HTTP-Referer`, `X-Title`).
  - `OllamaProvider` sets `requires_api_key = False` and normalizes `http://localhost:11434` to `.../v1`.

#### `gitowl/ai_client/prompt.py`
- **Why it exists:** Builds deterministic prompts and safely parses imperfect LLM responses into typed Python dataclasses.
- **Working:**
  - `SYSTEM_PROMPT` instructs the model to (1) dismiss false-positive Semgrep findings, (2) add reasoning-based observations (citing OWASP Top 10 for security bugs), (3) assign `Low`/`Medium`/`High` risk, and (4) return **strict JSON only**.
  - `build_user_prompt()` wraps the untrusted diff in `<diff>...</diff>` tags (basic prompt-injection boundary) and lists any Semgrep findings.
  - `_extract_json()` finds the first `{` and last `}`, cleanly ignoring ```` ```json ```` fences or surrounding prose.
  - `_coerce_risk()` / `_coerce_severity()` safely default unrecognized strings to `MEDIUM` / `WARNING` instead of crashing.
  - `_clean_suggestion()` strips accidental Markdown code fences and turns `"null"`/`"none"`/empty strings into `None`.
  - `parse_review_response()` splits incoming `semgrep_findings` into `kept` vs `dismissed` using `dismissed_rule_ids`, then returns `findings = kept + ai_findings`.

---

### 13.3 Eval Harness — `gitowl/eval/`

- **`__init__.py`:** Imports `mock_provider` (side-effect registering `eval-mock`), loads `<name>.diff` + `<name>.expected.json` pairs (`load_cases()` fails loudly with `FileNotFoundError` if a label file is missing), and runs every case through the **real** `review_diff(..., semgrep_findings=[])`.
- **`scoring.py`:** Pure math module. `match()` greedily pairs each `ExpectedBug` with the first unmatched `Finding` on the same file within `line_tolerance` (default `2`). `Metrics.from_counts()` computes Precision, Recall, and F1; `aggregate()` micro-averages counts across all cases.
- **`mock_provider.py`:** Independent regex scanner on `+` lines with 5 detectors (`md5`, `eval`, hardcoded secrets, SQL formatting, `pickle.loads`). Deliberately omits `subprocess(..., shell=True)` (plus `command_injection` / `yaml_load` aren't detected) so false negatives are genuinely exercised (`TP=8, FP=0, FN=3, F1=0.842`).
- **`__main__.py`:** CLI wrapper (`python -m gitowl.eval`) supporting `--live` (real `.env` provider), `--cases`, `--json`, and `--fail-under` (used in `ci.yml` with `0.80`).

---

### 13.4 Serverless Playground — `api/` & `playground/web/`

- **`api/review.py`:** Thin FastAPI wrapper for Vercel Python serverless functions. Prepends repo root to `sys.path`, defines Pydantic `ReviewRequest` / `ReviewResponse` / `FindingOut`, caps public abuse at `MAX_LINES = 500` (`413`), maps `ConfigError` → `500` and `AIProviderError` → `502`, and calls `gitowl.reviewer.review_diff(..., semgrep_findings=[])` directly with zero duplicated review logic.
- **`playground/web/src/api.ts`:** Frontend HTTP helper `reviewDiff()` calling `POST /api/review`, custom `ReviewApiError`, TypeScript interfaces mirroring Pydantic models, and `EXAMPLES` (4 ready-to-click diffs: Security bug, Logic bug, Small refactor, Clean change).
- **`playground/web/src/App.tsx`:** Root React component managing `diff`, `loading`, `result`, `error`, and mobile nav state; registers GSAP `ScrollTrigger`; lazy-loads WebGL `Orb` inside `<Suspense>`; wires `HowItWorks`, `Screenshot`, `Try it live`, `Features`, and `Setup`.
- **`playground/web/src/components/DiffInput.tsx`:** Renders example chips and a lightweight custom syntax-highlighted diff editor by stacking a transparent `<textarea>` over a `<pre>` whose `scrollTop`/`scrollLeft` stay synced via `useRef` and whose lines are colored with `useMemo`.
- **`playground/web/src/components/ReviewOutput.tsx`:** Renders the color-coded risk badge, `+added/-removed` stats, summary prose, findings list with severity icons and file:line tags, and suggested code fix blocks.

---

### 13.5 Dashboard & GitHub App — `dashboard/`

- **`prisma/schema.prisma`:** PostgreSQL schema defining NextAuth models (`Account`, `Session`, `User`, `VerificationToken`) plus GitOwl models (`Repository` with composite unique `@@unique([userId, repoId])` for idempotent syncing, and `ReviewLog` tracking `prNumber`, `riskScore`, `tokensUsed`, `cost`, `latency`).
- **`src/lib/prisma.ts`:** Singleton `PrismaClient` cached on `global` during development to avoid exhausting DB connections across Next.js hot reloads. *(Note: `log: ["query"]` should be restricted to dev.)*
- **`src/lib/auth.ts`:** NextAuth configuration combining `PrismaAdapter(prisma)` with `GithubProvider` (`repo` scope) and `session: { strategy: "jwt" }`. Callbacks persist GitHub's `access_token` onto the JWT and expose `session.user.id` + `session.accessToken` to API routes and Server Components.
- **`src/lib/github.ts`:** Uses `@octokit/auth-app` (`createAppAuth`) to create an installation-scoped Octokit instance from `GITHUB_APP_ID`, `GITHUB_PRIVATE_KEY` (converting literal `\\n` env escapes to real newlines), and `installationId`.
- **`src/lib/ai.ts`:** Webhook AI analyzer using `@google/genai`. Builds a structured Markdown prompt, calls `gemini-2.5-flash` (hardcoded — currently ignores `model` arg), extracts risk score (updated to case-insensitive `[HIGH]`/`[LOW]`), posts the comment via callback, and logs tokens/latency in `ReviewLog`. *(In commit `6cef970`, fixed the escaped `\${diff}` bug so the actual PR diff is sent.)*
- **`src/app/api/webhooks/github/route.ts`:** Public webhook endpoint (`maxDuration = 60`). Reads raw `request.text()`, validates `x-hub-signature-256` with HMAC-SHA256 + `crypto.timingSafeEqual`, checks `event === "pull_request"` and `action` in `["opened", "synchronize"]`, verifies the repo is enabled in PostgreSQL, fetches the diff via Octokit, and runs `analyzeDiffAndPostReview()`.
- **`src/app/api/policy/route.ts`:** `GET /api/policy?repo=owner/name` endpoint consumed by Python CLI `gitowl/dashboard.py`. Returns `404` when unregistered (so CLI falls back to `.gitowl.toml`), `403` when disabled (`PolicyDisabled`), and `200` with snake_case `{min_severity, ai_model, ignore_paths}` when enabled.
- **`src/app/api/webhooks/review-completed/route.ts`:** `POST` endpoint saving review logs into PostgreSQL. *(Missing auth & camelCase mismatch with `gitowl/dashboard.py`.)*
- **`src/app/api/repos/sync/route.ts`:** Authenticated `POST` route fetching up to 100 repos from `https://api.github.com/user/repos` using the user's OAuth token and upserting them concurrently via `Promise.all`.
- **`src/app/api/repos/[id]/route.ts`:** Authenticated `PATCH` route that verifies `repo.userId === userId` (returning `403` otherwise) before updating policy fields.
- **`src/app/api/migrate/route.ts`:** Temporary unauthenticated `GET` route executing raw `ALTER TABLE` SQL. **Must be removed in production.**
- **`src/app/page.tsx` + `src/components/HomeClient.tsx`:** Server Component fetches `ReviewLog` rows and computes `totalReviews`, `tokensUsedFormatted`, `costFormatted`, `highRiskPRs`, `bugsCaught`, and last 5 interventions; Client Component renders metric cards (Activity chart is currently a placeholder).
- **`src/app/repositories/page.tsx` + `SyncButton.tsx`:** Server Component lists synced repos; `SyncButton` triggers `POST /api/repos/sync` and calls `router.refresh()`.
- **`src/app/repositories/[id]/page.tsx` + `PolicyClient.tsx`:** Ownership-checked Server Component passing repo record to `PolicyClient`, which manages toggle/select/textarea state and saves via `PATCH /api/repos/[id]`.
- **`src/components/layout/Sidebar.tsx`:** Client Component showing animated active nav indicator (`layoutId`), GitHub avatar, and Sign In / Sign Out buttons using `next-auth/react`.
- **`src/app/analytics/page.tsx` & `src/app/settings/page.tsx`:** Currently placeholder pages ("Coming Soon").
