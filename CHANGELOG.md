# Changelog

> Windows delivery: this package is included in [MSI 1.7.0.1](https://github.com/townlight/townlight/releases/tag/townlight-beta-1-windows-1.7.0.1); [installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-beta-1-windows-1.7.0.1/ACCEPTANCE-Windows-1.7.0.1.md) applies only to the identified artifact. Earlier entries retain their original release context.


## [Unreleased]

### Added

- ForkCommons Agent-Ready Standard v1.0 rollout for unreleased `main` (Townlight Core 1.3.0.dev6): runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `inspections_health`), and a bounded persisted agent audit log.
- Level 1 `install-manifest.json` for the signed Windows `townlight-windows-v1.13.0.3` release (ships Townlight Inspections 0.3.0+dev.2 with Townlight Core 1.3.0.dev4).
- `docs/AGENT-API.md` and `docs/llms.txt` agent discovery guides.
- Human-only gates block delegated agent Bearer tokens on the persisted inspection workpaper routes (`POST /api/v1/townlight_inspections/cases/repeat-lookup`, `POST /api/v1/townlight_inspections/reports/draft`, `GET /api/v1/townlight_inspections/reports/{report_id}`, `POST /api/v1/townlight_inspections/context/inspection-review`), the media analysis route (`POST /api/v1/townlight_inspections/media/analyse`), the staff review queue routes (`POST/GET /api/v1/townlight_inspections/staff/reviews`, `PATCH /api/v1/townlight_inspections/staff/reviews/{review_id}`, `GET /api/v1/townlight_inspections/staff/reviews/summary`), Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). The four persisted inspection workpaper routes always require the `X-Townlight-Inspections-Staff-Key` staff key (`TOWNLIGHT_INSPECTIONS_STAFF_API_KEY`) with `X-Townlight-Inspections-Role: staff`, whether or not `TOWNLIGHT_INSPECTIONS_CASE_DB_URL` is configured (without persistence configured the three POST lookup/draft/context routes remain stateless helpers and the `GET` report route returns `503`); the media analysis route, staff review queue routes, and Agent Access controls always require the staff key.
- SHA-pinned `agent-manifest` CI job validating the manifest, Draft 2020-12 schema, and `tests/test_agent_ready.py`.

### Changed

- `pyproject.toml` pins `townlight-core==1.3.0.dev6` on unreleased `main`; Windows 1.13.0.3 continues to ship Townlight Core 1.3.0.dev4.
- `README.md`, `README.txt`, `USER-MANUAL.md`, `USER-MANUAL.txt`, `docs/index.html`, and `AGENTS.md` document the Agent-Ready Standard v1.0 surface.
- Pre-existing debt closure: `POST /api/v1/townlight_inspections/media/analyse` is now a staff-gated route (removed from the public route list, `/robots.txt` allow rules, and public OpenAPI), the four persisted inspection workpaper routes always require the staff key (`X-Townlight-Inspections-Staff-Key` matching `TOWNLIGHT_INSPECTIONS_STAFF_API_KEY` with `X-Townlight-Inspections-Role: staff`), whether or not `TOWNLIGHT_INSPECTIONS_CASE_DB_URL` is configured, legacy workflow action tags are pinned to commit SHAs, and `%0A`/root-path bypass tests were added.

## [0.3.0+dev.2] - Unreleased naming candidate

- License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.
- Rename the principal distribution/import to the Townlight Inspections identities and pair with Townlight Core 1.3.0.dev2.
- Update renamed cross-product consumers and fresh-install schema identities.
- Fresh-install candidate only; no legacy database upgrade or import shim. Existing data and historical release identities are preserved.
- Signed Windows installer acceptance and publication remain pending; source implementation is not installed verification.


All notable changes to Townlight Inspections will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.2.2] - 2026-05-23

- Narrow truth-repair release. No functional upgrade.
- Exists solely to supersede the false v1.0.0 release from 2026-05-21 in
  GitHub's Latest impression.
- CivicCore pin unchanged.

## [0.2.1] - 2026-05-21

### Corrected

- Corrected the false v1.0.0 release label after the independent CivicSuite release-integrity audit found CivicInspect does not meet the Section 2 FINISHED and SHIPPING bar.
- Set the honest current label to v0.2.1 and superseded the mistaken v1.0.0 posture without deleting the historical record.
- Current classification: deterministic scaffold; no real AI layer, full frontend, Alembic migrations, real municipal data/search, or public-use gate.
- CivicInspect must not be described as finished, shipping, city-ready, product-ready, or public-use ready until a future independent audit signs off against the full Section 2 gate.

## [1.0.0] - 2026-05-21

### Added

- CivicInspect v1.0.0 public-use module release truth for inspection support.
- Current browser QA evidence for `/civicinspect`, `/docs/index.html`, loading, success, empty, error, and partial/degraded UI states.
- Agent Pipeline for Codex v0.9.0 policy scaffold for this release run.
- Current release plan evidence tied to the active CivicInspect scope lock.

### Changed

- Promoted package, runtime, docs, tests, and release verifier version truth from the demoted `0.2.0` recovery label to `1.0.0`.
- Kept the CivicCore v1.1.0 release-wheel dependency and shared timing-safe staff-key gate.
- Refreshed public UI copy, focus behavior, responsive layout, and actionable client-side state messages.

### Boundaries

- CivicInspect does not issue official findings, citations, fines, notices, inspection schedules, legal advice, live photo analysis, live LLM calls, or system-of-record updates.
- The earlier `v1.0.0` tag/release posture was superseded by `v0.2.0` recovery truth; this entry is the new active release pass and must be judged by the current run evidence.

## [0.2.0] - 2026-05-11

### Changed

- Bumped CivicCore pin to v1.1.0 and used shared `staff_key_gate` for timing-safe staff review queue auth.

## [0.2.0] - 2026-05-10

- Demoted the false v1.0.0 release label after the external CivicSuite audit found this module was a recovery/foundation module, not a canonical spec-complete v1 product at that time.
- Preserved the useful recovery work while resetting the public package version to 0.2.0.
- Kept the CivicCore v1.0.0 wheel dependency and pinned it with SHA256 for release integrity.
- Superseded the prior public v1.0.0 posture; do not treat that historical tag as production-ready or spec-complete.

## [0.1.1] - 2026-04-28

### Changed

- Aligned CivicInspect to `civiccore==0.3.0` while preserving the v0.1 inspection support foundation behavior.
- Updated release gates, CI wheel install, docs, tests, and browser-visible version copy for the v0.1.1 compatibility release.

## [0.1.0] - 2026-04-27

### Added

- FastAPI package/runtime foundation pinned to `civiccore==0.2.0`.
- Repeat-case lookup helper using deterministic sample case data.
- Inspector-owned report draft helper.
- Notice draft helper with required staff-review actions.
- Records-ready inspection export checklist.
- Accessible public sample UI at `/civicinspect` with browser QA coverage.
- Release gate: tests, docs, placeholder import guard, Ruff, and build artifact checks.

### Not Shipped

- Official findings, citations, fines, notices, inspection scheduling, legal advice, live photo analysis, live LLM calls, and system-of-record integrations.


## Connected candidate 0.3.0+dev.1

Connected desktop candidate 0.3.0+dev.1 adds migrated inspection revisions, original evidence hashes, actual saved repeat cases, public Code citations, server-attributed staff review and private/report versus separately edited Records-copy packets. Native staff authentication and the desktop inspections-preview profile are required. This is source work awaiting required CI and installed acceptance, not a published release. The standalone sample UI and historical 0.2.2 evidence remain unchanged. No official notice issuance, citation, fine, scheduling, image analysis or transcription is added.
