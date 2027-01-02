Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the release notes and acceptance record.

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished inspections-preview candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

This module is released as part of the Townlight Windows suite. For the current release, see Townlight Windows 1.13.0.3.

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. See the acceptance record.

Windows 1.9.2.1 historical Suite release

This component remains part of Townlight’s Windows desktop suite; 1.9.2.1 is not a standalone release of this repository. See the signed release for the exact integrated source, installer identity and acceptance limits.

Acceptance used synthetic data and a test portal on the physical Windows host with a clean Windows Sandbox guest on the same PC. It does not establish recovery under another Windows account, on a production portal or in city network operation, direct MSI upgrade from an earlier version, new hardware or broadcast acceptance, or PDF/UA and full assistive-technology review.

Release and downloads · Acceptance and limits

Townlight for Windows 1.13.0.3 (signed public beta)

- Townlight Inspections Manual
  - Contents
  - Using this manual
  - Beta identity
  - First run
  - Daily workflow
  - Connected workflows
  - Architecture
  - Agent-Ready Standard v1.0
  - Evidence limits outlines and previous cases
  - Technical specifications
  - Configuration and administration
  - API and integration examples
  - MCP and automation boundary
  - Security and permissions
  - Backup recovery and maintenance
  - Troubleshooting
  - Verified workflows and limits
  - Terms of service and license
  - Glossary
  - Alphabetical subject index
  - Source and document control

Townlight Inspections Manual

Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

All 31 sources, formats and handoffs · Installed acceptance.

The release acceptance summary and corresponding-source archive identify the exact packaged component sources, artifact hashes and installed evidence for Windows 1.13.0.3.

Townlight Beta 1 · Windows 1.13.0.3 documentation

Contents

- Using this manual
- Beta identity
- First run
- Daily workflow
- Connected workflows
- Architecture
- Agent-Ready Standard v1.0
- Evidence limits outlines and previous cases
- Technical specifications
- Configuration and administration
- API and integration examples
- MCP and automation boundary
- Security and permissions
- Backup recovery and maintenance
- Troubleshooting
- Verified workflows and limits
- Terms of service and license
- Glossary
- Alphabetical subject index
- Source and document control

Using this manual

Townlight Inspections helps inspectors and authorized reviewing staff. Inspections retains original evidence, supplied observations and optional configured photo/audio analysis, then supports reviewed case workpapers and a separate Records copy. Automatic output is a draft for inspector review.

Staff should begin with First run and Daily workflow. Administrators should also read Architecture, Technical specifications, Configuration, Security and Recovery. Developers can use the API reference and the examples. The table of contents and alphabetical subject index link to the relevant sections in the HTML edition; the PDF preserves headings and searchable text. An editable Word edition is included with the same documentation companion.

Beta identity

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Identity                            Value
  ----------------------------------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Documentation                       Townlight Beta 1

  Windows MSI version                 1.13.0.3

  Product component                   townlight-inspections 0.3.0+dev.2

  Principal import package            townlight_inspections

  Native desktop source version       1.13.0-3

  Published MSI checksums             SHA-256 checksums and Windows acceptance summary

  Current owned software license      Code: Apache-2.0; documents: CC BY 4.0

  Acceptance composition              Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

First run

Fresh installation

For a new city, install the signed Townlight Windows 1.13.0.3 MSI and complete first-run under the intended named Windows account with an empty database and a new profile. Current release acceptance: the acceptance and limits record.

1.  Download the signed MSI, matching source companion and checksums from the public Windows release.
2.  Verify the MSI hash and Authenticode publisher before installation. See the Windows acceptance summary for the tested setup.
3.  Launch Townlight under the intended Windows account and choose storage folders. On the setup screen, choose the profile labeled Townlight Inspections candidate (it installs all 23 modules): Core, Records, Meetings, Code, Access, Notice, Zoning, Planning, Permitting, Inspections, Boards & Commissions, Contracts, Procurement, Data, Budget, Grants, 311, Communications, Parks, Utilities, Library, Elections and Safety.
4.  Enter the city profile, time zone and contacts. Create the first named local administrator, sign in and choose protected backup storage. Continue without local AI is valid for the deterministic workflows.
5.  Select Run Health Check, then choose Finish setup; in System Health, if Prepare Records appears, choose it and follow its prompts, otherwise skip it.
6.  Create named staff through Settings. Import authorized sources using each product’s source library. All examples in this package are synthetic; they are not municipal authority.
7.  Set up Station during first run with the profile labeled Townlight Inspections candidate or with Meetings and Records selected. On an existing installation, open Settings → Modules → Townlight Station → Set up meeting recording. Configure vision explicitly only if automatic photo drafting is selected.

Daily workflow

1. Create the case

Enter the property/case context and inspector observations. Keep staff-only notes and identifiers in their intended fields. Save before moving away from the workspace.

2. Retain originals

Add original supported files using the existing evidence control. Inspect the filename, size and retained hash. Preserve originals separately from any derivative draft.

3. Choose supplied or automatic text

Use supplied photo observations and a supplied voice summary for deterministic work. If configured, Analyse originals calls the image-capable provider and bundled audio transcriber. Read unavailable/failed results as such; do not label supplied text automatic.

4. Review the analysis and citations

Compare automatic wording to the original evidence. Correct errors, uncertainty and Code citations. A model output is neither an official finding nor a notice.

5. Save and record review

Save the case and explicitly record inspector/staff review of that revision. Later edits create a draft requiring renewed review. Retain the case history.

6. Prepare the Records copy

Separately edit and review the public summary. Preview the Records copy and confirm that private observations, property/address detail and staff notes are excluded according to its contract.

7. Hand off exact bytes

Attach the reviewed copy to an existing Records request. Inspect its attachment/hash in Records. Attachment does not issue an enforcement action or approve a public-records response.

Working safely

Use your own named account and save before leaving a screen. A saved draft is durable; unsaved form text may not be. If a write has an unknown result, reopen its record before repeating it.

Read source jurisdiction, dates, citation, version and visibility. A copied source hash identifies exact bytes, not their legal applicability. If a source changes or permission is removed, resolve the source problem rather than substituting stale cached content.

Keep originals and derivatives separate. Review the intended audience before export. A public summary excludes private fields only through the applicable copy contract and your review. A renamed private packet is still private content.

Drafting, review, approval, attachment, export, fulfillment and publication are separate operations. A Townlight workpaper does not itself adopt law, issue a permit, impose a fine or release a records response. The responsible staff member records the applicable decision.

Connected workflows

Consumes cited Code and Core contracts; supplies a reviewed copy to Records. It does not imply an automatic permit-system or enforcement-system writeback.

  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Direction                           Material
  ----------------------------------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Input                               Inspector-supplied text, original supported photographs or audio, a configured image-capable provider when photo analysis is selected, and permitted Code authority.

  Output                              Retained evidence with provenance, editable automatic drafts where configured, reviewed cases and exact audience-specific packets.
  ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Product boundary

The bundled processor-based transcription engine executes raw-audio transcription. Automatic photo analysis requires explicit vision configuration; missing configuration reports unavailable. Synthetic execution proves that adapters run, not field recognition accuracy. No official citation/fine issuance, inspection scheduling or enforcement-system writeback is provided.

Architecture

Townlight Inspections architecture and evidence flow
The drawing shows the principal staff/evidence path. Native commands carry trusted identity to Python business services; PostgreSQL and retained original files hold durable state. A downstream copy does not silently transfer decision authority. Station has its own configured authority/media boundary, database and mutable files. The connected-workflow text supplies the drawing’s reading order and accessibility alternative.

Agent-Ready Standard v1.0

Townlight Inspections implements the ForkCommons Agent-Ready Standard v1.0 (https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- Signed Windows release townlight-windows-v1.13.0.3: Level 1. install-manifest.json describes the signed MSI, checksums, silent install, headless bootstrap, and /health probe; the MSI ships Townlight Inspections 0.3.0+dev.2 with Townlight Core 1.3.0.dev4.
- Unreleased main (Townlight Core 1.3.0.dev7): Level 3. Adds /robots.txt, /llms.txt, /api/v1/public/openapi.json, operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, POST /api/v1/agent/mcp (tool inspections_health), and a bounded persisted audit log. On unreleased main, Townlight Inspections 0.3.0+dev.2 depends on townlight-core==1.3.0.dev7.
- Public routes: GET /health (exempt), GET /, GET /townlight_inspections, and the public inspection helper POST routes (POST /api/v1/townlight_inspections/evidence/retain, POST /api/v1/townlight_inspections/notices/draft, POST /api/v1/townlight_inspections/integrations/mock/inspection-context, POST /api/v1/townlight_inspections/export).
- Operator controls (API-only on unreleased main; dedicated UI/CLI pending): /api/v1/agent/policy, /api/v1/agent/tokens, DELETE /api/v1/agent/tokens/{id}, and /api/v1/agent/audit, secured by the X-Townlight-Inspections-Staff-Key staff key (TOWNLIGHT_INSPECTIONS_STAFF_API_KEY) with X-Townlight-Inspections-Role: staff. Delegated agent access is off until a scoped tl_agent_... Bearer token is minted and enabled.
- Human-only gates: delegated agent Bearer tokens are blocked on the persisted inspection workpaper routes (POST /api/v1/townlight_inspections/cases/repeat-lookup, POST /api/v1/townlight_inspections/reports/draft, GET /api/v1/townlight_inspections/reports/{report_id}, POST /api/v1/townlight_inspections/context/inspection-review), the media analysis route (POST /api/v1/townlight_inspections/media/analyse), the staff review queue routes (POST/GET /api/v1/townlight_inspections/staff/reviews, PATCH /api/v1/townlight_inspections/staff/reviews/{review_id}, GET /api/v1/townlight_inspections/staff/reviews/summary), Agent Access controls, and API docs (/openapi.json, /docs, /redoc, /favicon.ico, /docs/oauth2-redirect). The four persisted inspection workpaper routes always require the X-Townlight-Inspections-Staff-Key staff key (TOWNLIGHT_INSPECTIONS_STAFF_API_KEY) with X-Townlight-Inspections-Role: staff, whether or not TOWNLIGHT_INSPECTIONS_CASE_DB_URL is configured (without persistence configured the three POST lookup/draft/context routes remain stateless helpers and the GET report route returns 503); the media analysis route, staff review queue routes, and Agent Access controls always require the staff key. Turning public agent access off returns 403 public_agents_disabled on the shared public routes and discovery for human visitors until it is turned back on; /health, /robots.txt, the persisted inspection workpaper routes, the media analysis route, and the staff review queue routes keep working.

See docs/AGENT-API.md and docs/llms.txt for the full route and policy reference.

Agent-Ready architecture

Public agent or delegated MCP agent -> Discovery (/robots.txt, /llms.txt, /api/v1/public/openapi.json) -> Public routes (/, /health, /townlight_inspections, public helper POST routes)
Public agent or delegated MCP agent -> POST /api/v1/agent/mcp (scoped Bearer token, default off)
Human operator (staff key) -> Agent Access API (policy, tokens, audit) -> Agent Access sidecar (policy, tokens, audit log) -> Public-agent OFF switch and shared rate limit -> Public routes
Agent Access sidecar -> POST /api/v1/agent/mcp

Evidence limits outlines and previous cases

Select supported original files

The retained-original contract accepts the following MIME types, up to 10,000,000 bytes per original. This is a decimal byte limit, not 10 MiB. An unsupported type or oversized file is refused; preserve the original outside the import and choose a supported derivative deliberately rather than changing its filename to disguise the type.

  ---------------------------------------------------------------------------------------------
  Material                            Accepted MIME types
  ----------------------------------- ---------------------------------------------------------
  Photographs                         image/jpeg, image/png, image/webp

  Audio                               audio/webm, audio/ogg, audio/wav, audio/mpeg, audio/mp4

  Plain text                          text/plain

  Document                            application/pdf
  ---------------------------------------------------------------------------------------------

The case input bounds evidence to ten items; the browser’s upload-body guard can be more restrictive when encoding/combining files. Read the actual refusal and reduce the selected batch rather than assuming the per-file limit guarantees the entire request will fit. Accepted retention of text/PDF does not promise photo analysis of that format. Configure an image-capable vision model for photographs. The bundled processor-based transcription engine handles supported raw audio when provisioned; an optional transcription adapter is a separately configured alternative. Missing configuration is unavailable, not a fabricated successful analysis.

Retain the original filename, MIME type, byte count and SHA256. Compare generated observations/transcript with the evidence, correct the draft and record review of the saved case revision. Supplied photo observations or a supplied voice summary must remain labeled supplied text.

Find earlier retained cases

Use the existing repeat-case lookup or authenticated POST /desktop/v1/inspections/repeat-cases with:

    {"property_reference":"Synthetic parcel A"}

Use the same property reference as the saved synthetic case. The mounted implementation matches the normalized property reference against saved case heads, verifies each revision hash and returns up to 50 entries with entity/revision identity, title and review state, plus sample_data: false. Empty results mean no matching retained cases in this store. This is separate from the lower-level townlight_inspections.case_lookup.lookup_repeat_cases helper, which returns sample context and is not the mounted saved-case query. Neither route queries an external enforcement system. Keep any real prior case identity and facts separate from a model’s proposed narrative. No GIS capture or external enforcement-system connection is implied.

Prepare an outline for review

The mounted POST /desktop/v1/inspections/notice-draft accepts the same InspectionInput shape as the saved workflow, not an arbitrary notice recipient or enforcement command. For example:

    {"title":"Synthetic review","property_reference":"Synthetic parcel A","inspection_reference":"SYN-001","dataset_kind":"fictional","inspector_notes":"Synthetic loose panel observed","photo_observations":["Synthetic panel appears loose"],"voice_notes":"Inspector supplied summary"}

Inspect the returned draft/outline and its limitations. The lower-level townlight_inspections.notice_draft.draft_notice takes case identity, property reference, violation type and supplied observations. This source helper supplies a reviewable outline; it does not issue a citation, serve notice, choose an official fine or make an enforcement determination. Where no native button exists, technical staff use the current authenticated API rather than an invented screen.

Revise the saved case’s notice_draft only after checking the actual evidence and applicable Code source. Save and record review again; a new revision does not inherit the previous review. The staff packet and separately reviewed Records copy retain their existing audience/exclusion rules. A drafted outline is neither a Records release nor proof that a notice was delivered.

Source contracts: the Inspections media-analysis, case-lookup and notice-draft components, workflow models and the shared runtime inspections bridge.

Technical specifications

Runtime and storage

The 1.9.1.1 physical Station camera and microphone test applies only to that historical release. Current Windows 1.13.0.3 acceptance is documented in the release summary. Its native shell uses Rust 2021, Tauri 2 and Microsoft WebView2; browser assets are JavaScript built with Vite 8.4.2. This describes the native desktop frontend; Station has a separate React operator, specified below or in its product manual. Canonical business workflows use bundled CPython 3.13.5, FastAPI, Pydantic, SQLAlchemy and Alembic, with PostgreSQL 17 / PostGIS and managed original files. Bundled dependency versions are recorded with the release evidence. Package minimum Python requirements can differ from the bundled executable; the metadata reference preserves both. No stack rewrite is implied by the beta label.

The native transport is fixed to loopback 127.0.0.1:15480; PostgreSQL uses the configured local runtime port (default 15432). Optional local model service defaults to 127.0.0.1:15434. Those are deployment defaults, not internet endpoints. The runtime has health, module and readiness endpoints; readiness is stronger than process existence. The task queue is the existing local Core task infrastructure, not an assertion that a separate Redis service is required for this desktop composition.

The default native profile is %LOCALAPPDATA%\CivicSuite; the historical directory name remains part of compatibility. Do not rename it to Townlight. A configured TOWNLIGHT_PROFILE_ROOT must be absolute. Local configuration and secrets live under that profile; protected managed files and database state must be backed up coherently. Source/runtime identity is distinct from a product’s display label.

Data and consistency

Original evidence files and hashes; media analysis records; observations and voice summaries; Code citations; case revisions; review records; private packets and separately edited Records copies.

Versioned saves use expected prior revision identifiers where defined. Reopen and reconcile on conflict. Exact exports and handoffs use source IDs, current visibility, revision and SHA256. Review belongs to the saved revision and does not transfer silently to edited text. Database changes use the owning product’s migrations; a request or readiness check is not an authorization to mutate schema.

Capacity and platform statements

This beta has synthetic single-profile workflow evidence. It does not have a published benchmark for concurrent staff capacity, minimum RAM/CPU, large-source limits or a field SLA. Do not turn a developer machine’s specification into a supported minimum. The release download lists the exact MSI size; allow additional disk for extracted runtime, database, originals, exports, media and backups. Select equipment/storage after sizing those actual workloads.

The exact runtime payload lock records pinned files, sizes and hashes. The component metadata records shipped dependency declarations. These references are more precise than a manually copied dependency list. Third-party and historical license notices must accompany their matching payloads.

Configuration and administration

Native deployment configuration

Use Setup, Settings and System Health for supported staff operation. Administrators provision folders, backup storage, named accounts and the city profile. Select the profile labeled Townlight Inspections candidate (it installs all 23 modules) for the bounded desktop composition, including Access and Notice. Station remains a separate service boundary. Do not use a standalone product’s demo server as a substitute for the installed workspace.

Technical deployments use TOWNLIGHT_PRODUCT_PROFILE, TOWNLIGHT_PROFILE_ROOT, DATABASE_URL, TOWNLIGHT_RUNTIME_PORT, PORTAL_MODE and the runtime-managed secret files. Treat database URLs and native session proofs as secrets. The installed native domain runtime explicitly refuses non-loopback binding. PORTAL_MODE=private is the accepted posture; changing it does not by itself commission an internet portal, authentication provider or reverse proxy.

The isolated documentation exporter sets a fictional profile and unusable synthetic database origin only to read schemas; those values are not deployment configuration. Keep deployment values in the intended process/account scope. An already-running process does not automatically inherit later environment edits.

Optional media analysis configuration

TOWNLIGHT_INSPECTIONS_VISION_PROVIDER accepts ollama, openai or anthropic. Select an actually image-capable model through TOWNLIGHT_INSPECTIONS_VISION_MODEL; an Ollama endpoint may use TOWNLIGHT_INSPECTIONS_VISION_BASE_URL. TOWNLIGHT_INSPECTIONS_VISION_THINK accepts true/false/low/medium/high where that configured adapter uses it. Keep provider credentials in protected deployment configuration, never in a source bundle. Missing vision configuration returns unavailable rather than invented observations.

TOWNLIGHT_INSPECTIONS_TRANSCRIBER selects the transcription provider; the installed build uses the bundled processor-based path. The owning transcriber assets and retained notices must stay with it. A provider result remains an editable draft with original evidence retained. The separate transcription adapter is not an automatically enabled Townlight server.

API and integration examples

Native command example

The following JavaScript belongs in the existing trusted Townlight frontend/development environment with invoke imported from @tauri-apps/api/core. It is not a command for an arbitrary web page or an instruction for nontechnical staff. IDs must come from records created in an isolated synthetic exercise.

    import { invoke } from '@tauri-apps/api/core';
    const result = await invoke('inspections_domain_request', {request: {operation: 'cases', offset: 0}});
    console.log(result);

Trusted local HTTP example

An administrator/developer can inspect an already-configured isolated runtime from a trusted local process. The request needs the X-Townlight-Session header of a test account that is signed in. Set $headers in your own test setup. Do not copy the session of a staff member. Do not use real city data in development examples. A read response does not prove approval or publication.

    Invoke-RestMethod -Uri 'http://127.0.0.1:15480/desktop/v1/inspections/evidence/supported-types' -Headers $headers
    Remove-Variable headers

A synthetic write with subsequent readback

This example demonstrates the existing Meetings HTTP contract in an isolated exercise. It is intentionally fictional. It does not start a service. Set $headers as in the example above. If a write times out, inspect current records before repeating it.

    $body = @{
      title = 'Synthetic documentation exercise'
      scheduled_start = '2026-11-05T18:00:00-07:00'
      location = 'Synthetic room'
      meeting_type = 'regular'
    } | ConvertTo-Json
    $meeting = Invoke-RestMethod -Method Post `
      -Uri 'http://127.0.0.1:15480/desktop/v1/meetings/meetings' `
      -Headers $headers -ContentType 'application/json' -Body $body
    Invoke-RestMethod `
      -Uri ('http://127.0.0.1:15480/desktop/v1/meetings/meetings/' + $meeting.id) `
      -Headers $headers
    Remove-Variable headers

This write requires Meetings to be enabled and the signed-in staff role to permit it. It is a cross-suite integration example; for this product’s request models, use the complete technical reference below.

Complete technical contract

Read the Inspections API reference for every documented operation, request field, constraint, response declaration and source supplement. Download the OpenAPI JSON for tools. For Station this is the suite-side schema only; its separate service contract is documented in the API supplement. The reference directory includes configuration/source inventories, dependency declarations, native command contracts, MCP signatures and candidate evidence.

MCP and automation boundary

Windows 1.13.0.3 has no agent endpoint. The next Windows release adds Agent Access: one MCP endpoint at POST /api/v1/agent/mcp on the Townlight computer. It is off until an administrator turns it on and makes a key. An agent can look and save drafts. People approve, release, publish, send, pay and delete. See the Agent Access guide. There is no townlight mcp command.

Other ways to connect are the documented HTTP APIs, source bundle imports, exact exports and the Station CLI.

The bundled transcription code includes a optional transcription adapter as a separate source capability. It offers job-based transcribe_media, get_transcript, list_jobs, get_job_status and export_transcript, and additional tools declared in that adapter. It uses stdio first and optional Streamable HTTP, with the MCP SDK as an optional extra. It is not automatically launched, authenticated as Townlight staff or accepted as a Townlight product MCP deployment. This documentation does not add such a service.

For a transcription client already provisioned separately, an illustrative tool call is:

    {"name":"get_job_status","arguments":{"job_id":"synthetic-existing-job-id"}}

Use a job ID returned by that transcription service. This example does not create a Townlight record or bypass its review/Records handoff. The exact optional adapter tool signatures are supplied in the MCP source reference. This optional transcription adapter does not turn Station meeting capture into live speech recognition.

Security and permissions

Use your own named account and save before leaving a screen. A saved draft is durable; unsaved form text may not be. If a write has an unknown result, reopen its record before repeating it.

Read source jurisdiction, dates, citation, version and visibility. A copied source hash identifies exact bytes, not their legal applicability. If a source changes or permission is removed, resolve the source problem rather than substituting stale cached content.

Keep originals and derivatives separate. Review the intended audience before export. A public summary excludes private fields only through the applicable copy contract and your review. A renamed private packet is still private content.

Drafting, review, approval, attachment, export, fulfillment and publication are separate operations. A Townlight workpaper does not itself adopt law, issue a permit, impose a fine or release a records response. The responsible staff member records the applicable decision.

The native session is validated and mapped to a persisted SQL identity. An editable actor/reviewer label is not authentication. Product/module permissions and source visibility apply at the server boundary. Revoked/unavailable authority fails closed for new Station operations; a previous permission result is not a perpetual authorization.

Use protected local folders, account permissions and credential storage. Never include the native session file, database passwords, provider keys or unredacted support bundles in a public issue or generated public documentation. A local public view is not automatically a secured internet deployment. Keep network exposure and real equipment acceptance specific to the chosen beta site.

Backup recovery and maintenance

Save work and use Core’s canonical Backup Now before maintenance. That operation stops writers. Preserve the coherent profile/database/document backup and its receipt, then use Start to resume. A source export is not a full backup.

Use Restore Latest Backup through the supported controls. If the result says Restore needs service start, use Start, then Check, and reopen a known record. Do not repeat restore merely because services need to start. The Windows 1.6.0.1 Beta 1 fresh-install acceptance verified that a fulfilled request survived restore and a post-backup marker did not.

Keep Station’s dedicated database and media evidence together in its own backup. Core’s native-profile backup must not be assumed to include an external Station data directory. Stop writers during a coordinated backup. Preserve failed media attempts and logs.

On failure, record the time, selected composition, component/installer versions and exact message. Check System Health for stopped, starting, ready or failed dependencies. Use the existing Retry control after readiness; do not create duplicate business records to refresh a stale view. Share only a redacted diagnostic bundle. Preserve secrets, original evidence, recovery material and unrelated installations.

Troubleshooting

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Symptom                       Likely meaning                                                           Next action
  ----------------------------- ------------------------------------------------------------------------ --------------------------------------------------------------------------------------------------
  Workspace absent              Wrong product composition or unavailable canonical runtime.              Check selected composition; activate through Prepare Records; wait for readiness.

  Cannot sign in / 401          Missing or expired named account session.                                Sign in normally; reopen a Station launch ticket if applicable.

  Permission denied / 403       Account, module, source or browser-origin permission.                    Ask the authorized administrator to inspect the intended permission; do not invent role headers.

  Save conflict / 409           The saved revision, expected source hash or lifecycle changed.           Keep edits, reopen current state and reconcile deliberately.

  Invalid input / 422           Required field, format, geometry, source envelope or state is invalid.   Read the field detail and correct the input/source; preserve originals.

  Service unavailable / 503     Database, schema, connected source or configuration unavailable.         Inspect System Health and the named dependency. Preserve work; retry only after readiness.

  Export refused                Missing exact review, approval, audience or source authorization.        Read the refusal and complete the owning product’s explicit decision.

  Restore needs service start   The snapshot was restored but services have not resumed.                 Use Start, then Check and verify a saved record; do not blindly repeat restore.

  Photo analysis unavailable    No configured image-capable vision service.                              Use supplied observations or have an administrator configure the existing adapter.

  Automatic text is incorrect   Model recognition is uncertain or wrong.                                 Compare original evidence, edit and record inspector review before any official use.
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Verified workflows and limits

Earlier release: Windows 1.6.0.1 Beta 1

The table lists selected synthetic workflows recorded in the original Windows 1.6.0.1 Beta 1 Sandbox run. Station’s later delivery had separate Windows 1.6.0.1 acceptance. The Windows 1.8.0.1 acceptance summary recorded the workflows and upgrade path exercised on the previous 1.8.0.1 MSI.

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Product                 Recorded result         Precisely exercised
  ----------------------- ----------------------- --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Inspections             PASS                    Retained original/hash, supplied observations and voice summary, saved/reviewed case/readback, separate exact Records copy and private handoff; address exclusion; native workspace.

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

The Windows 1.8.0.1 acceptance covered the tested installation paths and selected synthetic workflows, including Boards & Commissions, Contracts, and Procurement. Earlier results applied to their original builds. City field acceptance, physical equipment and network commissioning, Station automatic provisioning, and comprehensive UI and role coverage were outside the 1.8.0.1 checks.

Terms of service and license

Scope and status

These terms describe the Townlight Beta 1 software and this documentation package. This public Windows beta is for evaluation. No uptime commitment, support response time, indemnity, data-processing agreement or paid service is created by these documents. A separate signed agreement, if any, governs services it actually provides.

Software license and rights

Current Townlight-owned distributions identified in this release use Apache-2.0 for code and CC BY 4.0 for documents. The full license is supplied with this documentation and with the source companion. The license governs rights to run, copy, modify and convey the covered software; these operational terms do not add restrictions to those rights. Historical grants and dependency licenses retain their own terms. CivicCast remains a separate product and is not relicensed by this documentation work.

When conveying covered software, retain applicable notices and provide the corresponding source and installation/build information required by the license. When you distribute the software, follow the notice and attribution requirements in section 4 of the Apache License 2.0: retain the license, copyright and NOTICE notices, and state significant changes. The companion archive identifies the source for this release; a link to a different public branch is not a substitute for the matching source. Read the supplied license for the complete conditions. See the Apache License 2.0.

Data ownership and access

Importing a document does not transfer its ownership or grant permission to publish it. The operating organization controls its accounts, access decisions, lawful source use, retention and review/release policy. Keep resident information, credentials, private notes and restricted evidence in their authorized locations. Documentation examples contain fictional data. No real city account, credential or record is required to exercise these examples in an isolated test environment.

Local operation and external processors

The accepted beta workflow is local and uses named staff accounts. Station has separate storage and credentials. Configure backup destinations and optional model/network providers deliberately. A configured external provider may receive submitted prompts, images or audio according to that configuration and provider’s terms; this documentation does not promise that every optional configuration is offline. An email outbox or local public view does not establish external delivery or an internet deployment. This static documentation site has no analytics, account collection or remote font dependency.

Staff decisions and source applicability

Staff verify the jurisdiction, source currency, permissions, citations and proposed audience. Model output and generated guidance require review. No draft is automatically an official legal interpretation, zoning determination, permit approval, fee assessment, enforcement notice or records-release decision. Official permit fee authority remains with the adopted source and responsible organization; imported amounts do not become a new authoritative calculation.

Beta operation and recovery

For an existing city, make and verify a backup, close Townlight, run the signed Windows 1.13.0.3 MSI, then reopen Townlight under the same Windows account and existing profile. Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. See the acceptance record.

Warranty and liability

The covered software’s warranty and liability conditions are those in sections 7 and 8 of the supplied Apache License 2.0 and any applicable separate written undertaking. This documentation creates no additional warranty or limitation beyond those terms. Third-party software is subject to its retained license notices. Nothing here removes rights that applicable law makes nonwaivable.

Support and incident reporting

Use the project’s existing SUPPORT and SECURITY guidance for its matching repository. Report reproducible behavior with the version, operation and redacted logs. Do not put credentials, resident records or unredacted evidence in a public issue. Coordinate sensitive reports through the channel designated in SECURITY. No new support address or service commitment is invented here.

Ending a beta exercise and document changes

When an organization ends testing, it controls retention/export and removes access according to its policy. Uninstall may retain data; back up and inspect the selected removal options. Ending an exercise does not revoke rights already granted by the license. Later software/documentation versions must identify their changed release and scope; historical receipts retain their original identities. These terms do not claim that a city has accepted a contract merely by reading a manual.

Glossary

  ---------------------------------------------------------------------------------------------------------------------------------------------------------
  Term                                Meaning
  ----------------------------------- ---------------------------------------------------------------------------------------------------------------------
  Approval                            An explicit authorized decision on the saved text/artifact. It is separate from saving or attachment.

  Canonical record                    The owning product’s retained identity and saved version, rather than an editable copied label.

  Composition                         The selected set of desktop modules; the profile labeled Townlight Inspections candidate (it installs all 23 modules) is the profile Windows 1.13.0.3 installs.

  Corresponding source                The source/build material matching the delivered covered program, subject to its license.

  Derivative / Records copy           A separately prepared document with its own intended audience and hash.

  Hash / SHA256                       A fingerprint of exact bytes. It detects change; it does not establish legal authority.

  Idempotency                         Repeating the same identified request has the same intended effect; changing its payload can be refused.

  IPC                                 The native desktop command boundary between its browser interface and Rust host.

  MCP                                 Model Context Protocol; no direct Townlight product server is enabled by this beta (unreleased main adds POST /api/v1/agent/mcp, off by default).

  Original                            Retained source bytes. A reviewed derivative does not replace them.

  Provenance                          Source, version, date, actor and relationship information retained with evidence.

  Revision                            An immutable saved version. Later edits do not inherit an earlier review automatically.

  Snapshot                            A fixed audience-specific copy tied to a source/reviewed revision.

  Station                             Townlight’s separate media boundary using a pinned CivicCast-derived engine; standalone CivicCast remains separate.
  ---------------------------------------------------------------------------------------------------------------------------------------------------------

Alphabetical subject index

- Accounts and authentication — Security and permissions.
- License and source — Terms of service and license.
- API contracts — API and integration examples.
- Architecture — Architecture.
- Backup — Backup recovery and maintenance.
- Beta version — Beta identity.
- Configuration — Configuration and administration.
- Evidence and acceptance — Verified workflows and limits.
- Fees and official decisions — Terms of service and license.
- First run — First run.
- Handoffs and audience — Connected workflows.
- MCP — MCP and automation boundary.
- Originals and provenance — Security and permissions.
- Recovery — Backup recovery and maintenance.
- Staff procedures — Daily workflow.
- Station configuration — Configuration and administration.
- Technical stack — Technical specifications.
- Troubleshooting — Troubleshooting.

Operating subject links

- Evidence limits outlines and previous cases — Evidence limits outlines and previous cases.
- Find earlier retained cases — Find earlier retained cases.
- Prepare an outline for review — Prepare an outline for review.
- Select supported original files — Select supported original files.

Source and document control

This edition is authored from the immutable corresponding-source companion, the generated installed-domain schema and the retained workflow receipts. The current software versions and signed artifacts are unchanged.

Workflow subject index

- Choose supplied or automatic text — Daily workflow, step 3.

- Create the case — Daily workflow, step 1.

- Hand off exact bytes — Daily workflow, step 7.

- Prepare the Records copy — Daily workflow, step 6.

- Retain originals — Daily workflow, step 2.

- Review the analysis and citations — Daily workflow, step 4.

- Save and record review — Daily workflow, step 5.

- Source inventory and file hashes

- All component metadata

- Installed domain OpenAPI

- Workflow matrix

- Full Apache-2.0 license text

Source package installation

Use locally built wheels from the exact component sources in the corresponding-source companion and verify their hashes. Do not relabel historical release assets. **Developer and package-maintainer check only.** Installing these Python packages from locally built wheels is a developer/package check; the signed Windows MSI and its installed acceptance remain separate.

In a new Windows virtual environment, replace the example wheel-directory path with your locally built wheel directory from the matching pinned source and verify its SHA256 manifest. Use townlight_core-1.3.0.dev4-py3-none-any.whl for the Windows 1.13.0.3 source; unreleased main requires townlight_core-1.3.0.dev7-py3-none-any.whl.

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    $wheelDir = (Resolve-Path '<built-wheel-directory>').Path
    python -m pip install (Join-Path $wheelDir 'townlight_core-1.3.0.dev4-py3-none-any.whl')
    python -m pip install (Join-Path $wheelDir 'townlight_inspections-0.3.0+dev.2-py3-none-any.whl')
    python -c "import townlight_inspections; from importlib.metadata import version; print(version('townlight-inspections'))"

Expected principal import: townlight_inspections; expected distribution version: 0.3.0+dev.2. For standalone component workflow testing, use a fresh empty database and profile. These component commands do not perform a Windows MSI upgrade. See First run for the supported Windows upgrade.

License and responsible use

Current owned code is Apache-2.0 and documentation is CC BY 4.0. Preserve the full license, matching corresponding source, dependency notices and historical grants. Terms of use do not remove license rights. Source imports do not confer permission to publish third-party material. Review all automatic drafts and use the separate owning-product decision before official action. CivicCast remains independent.

Earlier documentation

Earlier editions are retained in the repository history folder. They describe their original software and license grants. Use the current manual for Townlight for Windows 1.13.0.3.
