# Feature Test Plan — EPIC-AQE-4: Serverless CI/CD Quality Gate (GitHub Actions)

| Field | Value |
| :--- | :--- |
| **Epic Key** | `AQE-4` (`EPIC-AQE-004`) |
| **Role** | QA Lead / DevOps Strategist |
| **Sync Mode** | Local-First (Jira MCP pending) |
| **Related FRs** | `FR-013` – `FR-016` |
| **Related NFRs** | `NFR-PERF-001`, `NFR-SEC-001`–`003`, `NFR-SCALE-001`–`004` |

## 1. Business Context & KPIs

- **Personas:** Sofia Chen (VP Eng), Marcus Vance (Dev), Alex Rivera (SDET).
- **Business Value:** Continuous automated Quality Gate running all 3 layers in parallel on ephemeral GitHub Actions runners at **$0 fixed cloud cost**.
- **Target KPIs:** Full CI pipeline `< 5 min`; cache hit rate `>= 90%`; `0` secret leaks in logs.

## 2. Technical Architecture & Integration Points

- `.github/workflows/ci.yml`: Gate 0 (`quality-gate-lint`) → parallel fan-out (`layer1-web-ui` matrix, `layer2-rest-api`, `layer3-ai-eval`) → Gate 4 (`publish-testops-report`).
- Branch protection rule on `main` requiring all 6 status checks (`strict: true`).

## 3. Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
| :--- | :---: | :---: | :--- |
| Check-run name mismatch breaks branch protection | Low | Critical | Exact check names verified via GitHub API and PR #1 |
| Cold cache slows CI past 5 min budget | Medium | Medium | Lockfile-keyed caching for Bun, Playwright, and pip |
| Secret exposure in workflow logs or reports | Low | Critical | `::add-mask::` in CI and least-privilege `GITHUB_TOKEN` |

## 4. Critical Analysis & Open Questions (Shift-Left Feedback)

1. **`enforce_admins` policy:** Currently `false` to preserve emergency hotfix override for repo owner; evaluate setting `true` for team environments.
2. **External staging health checks:** Daily cron currently targets `TEST_ENV=local` mock server; switch to `staging` once remote staging URLs and secrets are configured.

## 5. Test Strategy & Story Triage

| Story | Triage | Testing Focus | Automated Evidence |
| :--- | :--- | :--- | :--- |
| `AQE-19` (`FR-013`) | **Full Testing** | Parallel job orchestration, triggers, fail-fast=false | `.github/workflows/ci.yml`, PR #1 |
| `AQE-20` (`FR-014`) | **Code Review (Risk 3)** | Cache keys & invalidation on lockfile changes | `.github/workflows/ci.yml` |
| `AQE-21` (`FR-015`) | **Code Review (Risk 3)** | Daily cron syntax (`0 2 * * *`) & concurrency cancel | `.github/workflows/ci.yml` |
| `AQE-22` (`FR-016`) | **REQUIRE veto (Release Gate)** | Required checks, strict branch update, no force-push | GitHub branch protection API & PR #1 |
