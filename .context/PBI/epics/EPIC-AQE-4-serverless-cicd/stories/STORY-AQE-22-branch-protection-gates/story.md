# STORY-AQE-22: Branch Protection Quality Gate Rules

| Field | Value |
| :--- | :--- |
| **Story Key** | `AQE-22` |
| **Epic** | [`EPIC-AQE-4`](../../epic.md) (`EPIC-AQE-004`) |
| **PRD Ref** | `US 4.4` |
| **SRS Ref** | `FR-016`, `NFR-SEC-003` |
| **Priority** | High |
| **Status** | Done (Configured on GitHub `main`) |
| **Persona** | Sofia Chen (VP of Engineering) |

## User Story

**As an** Engineering Manager (Sofia),  
**I want** GitHub branch protection rules requiring all three Quality Gate layers to pass before merging into `main`,  
**So that** regressions are prevented from entering production.

## Acceptance Criteria

- [x] Branch protection rule enabled on `main` in GitHub repository settings.
- [x] Required status checks include: Gate 0 (`🛡️ Code Quality & Unit Tests`), Layer 1 UI matrix (`chromium`, `firefox`, `webkit`), Layer 2 API (`⚡ Layer 2 API — Contracts & SLAs`), and Layer 3 AI (`🧠 Layer 3 AI — RAG Semantic Evaluation`).
- [x] Branches must be up to date with `main` before merging (`strict: true`).
- [x] Force pushes and branch deletions disabled on `main`.

## Verification

- Configured via GitHub REST API (`PUT /repos/marttinroman/autonomous-qa-engine/branches/main/protection`) on 2026-12-21.
- Note: PR test block can be observed on the next PR targeting `main`.
