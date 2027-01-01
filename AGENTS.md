<a id="townlight_inspections-agent-contract"></a>

# Townlight Inspections Agent Contract

## Governing contract and candidate identity

Scott's bounded completion contract governs. Legacy skills, automatic delegation,
milestone/review loops and generic extra gates require explicit invocation.
Preserve actual product requirements, required CI/release checks, security/data
safeguards and installed acceptance. Reuse unaffected evidence with its limits.

Current distribution: `townlight-inspections` 0.3.0+dev.2; principal import:
`townlight_inspections`. Shared dependency: `townlight-core==1.3.0.dev7`. Use the exact
coordinated source pins and local candidate wheels in the README; never fabricate
renamed historical release URLs. Source tests do not establish installed acceptance
or publication. The original [agent contract](docs/history/pre-naming-2026-11/AGENTS.md)
is retained as history, not current session authorization.

ForkCommons Agent-Ready Standard v1.0 wiring lives in `townlight_inspections/agent_ready.py` (mounted from `townlight_inspections/main.py`) with `install-manifest.json`, `docs/AGENT-API.md`, `docs/llms.txt`, and `tests/test_agent_ready.py`. Keep discovery, public OpenAPI, operator policy/tokens/audit, MCP, and the human-only gates aligned when routes change.

The candidate supports fresh branded databases and fresh profiles only. Preserve
existing data and refuse unmarked legacy initialization; no in-place upgrade or
old import shim is provided. The sole approved old active identifier is
`%LOCALAPPDATA%\CivicSuite` for that profile path only. Other retained old active
identifiers require Scott's approval in the single exception registry. Preserve
historical identities, third-party attribution and standalone CivicCast.

## Source of Truth

- Upstream suite spec: `townlight/townlight/docs/TownlightUnifiedSpec.md`, especially the Townlight Inspections catalog entry and suite-wide non-negotiables.
- Townlight Inspections supports inspection report drafting, repeat-case lookup, notice draft support, and records-ready exports.
- Inspectors own every decision.

## Hard Boundaries

- Townlight Inspections never issues official findings, citations, fines, notices, schedules inspections, or updates an inspection system of record.
- Townlight Inspections never provides legal advice.
- Optional configured photo/audio analysis follows the existing selected provider/model and manual; it produces review-required drafts, never official findings. Do not add providers, change the selected model or rely on production case-system integrations.
- Report and notice drafts must be marked review-required.
- Townlight Inspections depends on Townlight Core; Townlight Core must never depend on Townlight Inspections.
- Townlight Inspections may reference Townlight Code concepts only through the pinned candidate contracts or deterministic sample data; preserve the documented deployment boundary.

## Verification

Run meaningful affected checks and the required `bash scripts/verify-release.sh` release gate. Record actual failures/skips; preserve required CI and installed acceptance.

## CHECK TESTS TWICE RULE (Scott, Dec 10 2026) - every project, every agent, every time

Check every test twice before you run it, dispatch it, or build on it. Every time. No exceptions.
- Check 1: re-read the test against the code it tests. At each step: what process is running, what state exists, what happened just before (stops, restarts, in-memory vs saved state, timing, machine load).
- Check 2: confirm it another way before spending CI time, a long run, or money: a local run, a fixture test, or a written step-by-step trace.
- Only then run it. In your report, say what each check covered.
- Why: bad tests cost Scott time, usage, effort and money (Dec 10 2026: two rounds of hour-long CI exit runs failed only because of test mistakes a careful trace would have caught).
- Put this rule in every brief, handoff and prompt that you give to another agent.
