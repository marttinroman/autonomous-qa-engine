# Acceptance Test Plan — STORY-AQE-22: Branch Protection Quality Gate Rules

- **Story:** `AQE-22` (`US 4.4` / `FR-016`) · **Epic:** `EPIC-AQE-4`
- **Triage Decision:** **REQUIRE veto** (Release gate / repository integrity)

## Refined Acceptance Criteria
1. All 6 required check names match exact GitHub Actions check-run titles (`app_id: 15368`).
2. `strict: true` enforces up-to-date branch before merge.
3. Force pushes and branch deletions disabled on `main`.
4. `Publish Living TestOps Showcase` is intentionally excluded from blocking checks.

## Test Scenarios
| ID | Type | Scenario | Expected Result |
| :--- | :--- | :--- | :--- |
| `ATP-22-01` | Positive | PR #1 with checks pending/passing | UI displays `Required` badge on all 6 checks |
| `ATP-22-02` | Negative | Attempt `git push --force origin main` | Rejected by GitHub branch protection |
| `ATP-22-03` | Negative | Required check fails on PR | Merge button blocked (unless admin bypass used) |
