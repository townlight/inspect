"""Agent-Ready Standard v1.0 regression tests for Townlight Inspections."""

from __future__ import annotations

import base64
import hashlib
import json
import os
from pathlib import Path
from typing import Any
from urllib import robotparser

import pytest
import sqlalchemy as sa
from fastapi import FastAPI
from fastapi.testclient import TestClient
from townlight_core import __version__ as CORE_VERSION
from townlight_core.agent_ready import load_policy_from_env

from townlight_inspections import __version__
from townlight_inspections.agent_ready import (
    _DENIED_PREFIXES,
    ENV_PREFIX,
    PUBLIC_ROUTES,
    mount_inspections_agent_ready,
    require_agent_operator,
    resolve_agent_access_path,
)
from townlight_inspections.main import _dispose_case_repository, app
from townlight_inspections.persistence import (
    InspectionCaseRepository,
    inspection_report_records,
    staff_review_queue_records,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
STAFF_HEADERS = {
    "X-Townlight-Inspections-Staff-Key": "test-only-key",
    "X-Townlight-Inspections-Role": "staff",
}
_NOTE_BYTES = b"Field note: overgrown vegetation near the rear alley."
_NOTE_ITEM = {
    "filename": "note.txt",
    "media_type": "text/plain",
    "description": "Field note",
    "content_base64": base64.b64encode(_NOTE_BYTES).decode("ascii"),
    "sha256": hashlib.sha256(_NOTE_BYTES).hexdigest(),
}
PUBLIC_POST_ROUTES = {
    "/api/v1/townlight_inspections/evidence/retain": {"items": [_NOTE_ITEM]},
    "/api/v1/townlight_inspections/notices/draft": {
        "case_id": "case-2026-001",
        "property_reference": "100 Main Street",
        "violation_type": "overgrown vegetation",
        "observations": ["Vegetation observed near alley."],
    },
    "/api/v1/townlight_inspections/integrations/mock/inspection-context": {
        "scenario": "complete-local-context",
        "role": "staff",
        "code_context_id": "code-context-456",
        "case_context_id": "case-context-123",
        "source_date_status": "current",
    },
    "/api/v1/townlight_inspections/export": {
        "title": "Inspection packet",
        "case_id": "case-2026-001",
    },
}
REPEAT_LOOKUP_PAYLOAD = {
    "property_reference": "100 Main Street",
    "violation_type": "nuisance",
}
REPORT_DRAFT_PAYLOAD = {
    "inspection_id": "insp-100",
    "property_reference": "100 Main Street",
    "inspector_notes": "Overgrown vegetation observed.",
    "photo_observations": ["Photo shows rear alley condition."],
    "voice_notes": "Follow-up needed.",
}
INSPECTION_REVIEW_PAYLOAD = {
    "inspection_id": "insp-100",
    "property_reference": "100 Main Street",
    "violation_type": "nuisance",
    "code_context_id": "code-section-1",
    "case_context_id": "case-2026-001",
}
PUBLIC_GET_ROUTES = (
    "/health",
    "/",
    "/townlight_inspections",
)


@pytest.fixture(autouse=True)
def _configured_operator_auth(monkeypatch: pytest.MonkeyPatch) -> Any:
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_STAFF_API_KEY", "test-only-key")
    monkeypatch.delenv("TOWNLIGHT_INSPECTIONS_CASE_DB_URL", raising=False)
    yield


@pytest.fixture(autouse=True)
def _reset_agent_policy() -> Any:
    store = app.state.agent_access_store
    store.update_policy(
        public_agents_enabled=True,
        ai_training_allowed=False,
        delegated_agents_enabled=False,
        rate_limit_per_minute=60,
    )
    yield
    store.update_policy(
        public_agents_enabled=True,
        ai_training_allowed=False,
        delegated_agents_enabled=False,
        rate_limit_per_minute=60,
    )


def _client(ip: str = "198.51.100.20") -> TestClient:
    return TestClient(app, client=(ip, 50000))


def _operator_client() -> TestClient:
    return TestClient(app, client=("127.0.0.1", 50000))


def test_staff_key_is_checked_before_the_request_body_is_validated() -> None:
    """The staff key must reject an unauthenticated caller before body parsing.

    Round-1 finding 3: four workpaper routes read the key inside the handler
    body, so FastAPI validated the request body first and an unauthenticated
    caller that sent a malformed body got 422 back along with the schema it
    needed to build a well-formed one. A dependency runs before body
    validation, so the same call now gets 403 and no schema disclosure.
    """

    client = _client("198.51.100.41")
    calls = (
        ("post", "/api/v1/townlight_inspections/cases/repeat-lookup", {}),
        ("post", "/api/v1/townlight_inspections/reports/draft", {"property_reference": 7}),
        ("post", "/api/v1/townlight_inspections/context/inspection-review", {}),
        ("get", "/api/v1/townlight_inspections/reports/example", None),
    )
    for method, path, body in calls:
        if body is None:
            response = client.request(method, path)
        else:
            response = client.request(method, path, json=body)
        assert response.status_code == 403, (path, response.status_code, response.text)
        assert response.json()["detail"]["message"] == "Staff role required.", (
            path,
            response.text,
        )
        assert "fix" in response.json()["detail"], (path, response.text)

    # A body that is valid in shape but carries a bad key is still refused.
    wrong = client.post(
        "/api/v1/townlight_inspections/cases/repeat-lookup",
        headers={"X-Townlight-Inspections-Role": "staff"},
        json=REPEAT_LOOKUP_PAYLOAD,
    )
    assert wrong.status_code == 403, wrong.text
    assert wrong.json()["detail"]["message"] == "Staff API key is missing or invalid.", wrong.text


def test_staff_key_headers_are_declared_in_the_served_openapi() -> None:
    """Every gated route must advertise both staff headers in its own contract.

    Reading the key inside the handler body hid the headers from the served
    schema, so an integrator had no way to learn what a gated route expects.
    """

    schema = app.openapi()["paths"]
    gated = (
        ("/api/v1/townlight_inspections/cases/repeat-lookup", "post"),
        ("/api/v1/townlight_inspections/reports/draft", "post"),
        ("/api/v1/townlight_inspections/context/inspection-review", "post"),
        ("/api/v1/townlight_inspections/reports/{report_id}", "get"),
        ("/api/v1/townlight_inspections/media/analyse", "post"),
    )
    for path, method in gated:
        parameters = schema[path][method].get("parameters", [])
        names = {parameter["name"] for parameter in parameters}
        assert "X-Townlight-Inspections-Role" in names, (path, sorted(names))
        assert "X-Townlight-Inspections-Staff-Key" in names, (path, sorted(names))


def test_discovery_endpoints_and_public_openapi() -> None:
    client = _client("198.51.100.21")
    health = client.get("/health")
    assert health.status_code == 200
    payload = health.json()
    assert payload["status"] == "ok"
    assert payload["service"] == "townlight_inspections"
    assert payload["version"] == __version__
    assert payload["townlight_core_version"] == CORE_VERSION

    robots = client.get("/robots.txt")
    assert robots.status_code == 200
    robots_text = robots.text
    assert "# ForkCommons Agent-Ready Standard v1.0" in robots_text
    assert "Content-Signal: search=yes, ai-input=yes, ai-train=no" in robots_text
    assert robots_text.index("Allow:") < robots_text.index("Disallow:")
    for route in PUBLIC_POST_ROUTES:
        assert f"Allow: {route}" in robots_text, route

    parser = robotparser.RobotFileParser()
    parser.parse(robots_text.splitlines())
    assert parser.can_fetch("*", "/health")
    assert parser.can_fetch("*", "/llms.txt")
    assert parser.can_fetch("*", "/townlight_inspections")
    assert parser.can_fetch("*", "/api/v1/public/openapi.json")
    assert parser.can_fetch("*", "/api/v1/townlight_inspections/evidence/retain")
    assert parser.can_fetch("*", "/api/v1/townlight_inspections/export")
    assert not parser.can_fetch("*", "/api/v1/townlight_inspections/media/analyse")
    assert not parser.can_fetch("*", "/api/v1/townlight_inspections/cases/repeat-lookup")
    assert not parser.can_fetch("*", "/api/v1/townlight_inspections/reports/draft")
    assert not parser.can_fetch("*", "/api/v1/townlight_inspections/reports/r-001")
    assert not parser.can_fetch("*", "/api/v1/townlight_inspections/context/inspection-review")
    assert not parser.can_fetch("*", "/api/v1/townlight_inspections/staff/reviews")
    assert not parser.can_fetch("*", "/api/v1/agent/mcp")
    assert not parser.can_fetch("*", "/openapi.json")
    assert not parser.can_fetch("*", "/docs")
    assert not parser.can_fetch("*", "/redoc")

    llms = client.get("/llms.txt")
    assert llms.status_code == 200
    assert "Townlight Inspections" in llms.text
    assert __version__ in llms.text
    for route in PUBLIC_ROUTES:
        assert route in llms.text
    for route in PUBLIC_POST_ROUTES:
        assert f"- POST `{route}`\n" in llms.text, route
        assert f"- `{route}`\n" not in llms.text, route
    assert "operator controls are API-only on unreleased `main`, dedicated UI/CLI pending" in llms.text
    assert "Policy changes and token administration" in llms.text
    assert "Municipal publication windows" not in llms.text
    assert "host module supplies operator UI controls" not in llms.text
    assert "## Operator Control Surface Status" in llms.text
    assert "Turning public agent access off also returns 403" in llms.text
    assert "Persisted inspection workpaper routes" in llms.text
    assert "Staff review queue routes" in llms.text
    assert "API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`) are blocked for agent Bearer tokens." in llms.text
    assert "agent tokens are blocked on all four" in llms.text
    assert "All four always require the `X-Townlight-Inspections-Staff-Key` staff key" in llms.text
    assert "without a login check" not in llms.text
    assert "Media analysis route" in llms.text
    assert "None of the four routes check for a login" not in llms.text
    assert "TOWNLIGHT_INSPECTIONS_STAFF_API_KEY" in llms.text
    assert "- `/api/v1/townlight_inspections/cases/repeat-lookup`\n" not in llms.text
    assert "- `/api/v1/townlight_inspections/reports/draft`\n" not in llms.text

    public_openapi = client.get("/api/v1/public/openapi.json")
    assert public_openapi.status_code == 200
    schema = public_openapi.json()
    assert set(schema["paths"]) == set(PUBLIC_GET_ROUTES)
    assert "securitySchemes" not in schema.get("components", {})
    for item in schema["paths"].values():
        for operation in item.values():
            assert "security" not in operation
    for denied in (
        "/api/v1/townlight_inspections/cases/repeat-lookup",
        "/api/v1/townlight_inspections/reports",
        "/api/v1/townlight_inspections/media/analyse",
        "/api/v1/townlight_inspections/context/inspection-review",
        "/api/v1/townlight_inspections/staff",
    ):
        assert denied in _DENIED_PREFIXES, denied
    for private_path in (
        "/api/v1/townlight_inspections/cases/repeat-lookup",
        "/api/v1/townlight_inspections/reports/draft",
        "/api/v1/townlight_inspections/reports/{report_id}",
        "/api/v1/townlight_inspections/media/analyse",
        "/api/v1/townlight_inspections/context/inspection-review",
        "/api/v1/townlight_inspections/staff/reviews",
        "/api/v1/agent/policy",
        "/api/v1/agent/tokens",
        "/api/v1/agent/audit",
        "/api/v1/agent/mcp",
    ):
        assert private_path not in schema["paths"], private_path
    for post_only_public in PUBLIC_POST_ROUTES:
        assert post_only_public not in schema["paths"], post_only_public

    full_paths = app.openapi()["paths"]
    for route in PUBLIC_ROUTES:
        assert route in full_paths, f"runtime app missing public route {route}"

    static_llms = (REPO_ROOT / "docs" / "llms.txt").read_text(encoding="utf-8")
    assert llms.text.splitlines() == static_llms.splitlines()
    static_api = (REPO_ROOT / "docs" / "AGENT-API.md").read_text(encoding="utf-8")
    for route in PUBLIC_ROUTES:
        assert route in static_llms
        assert route in static_api
    for route in PUBLIC_POST_ROUTES:
        assert f"- POST `{route}`\n" in static_llms, route
        assert f"- `{route}`\n" not in static_llms, route
    assert "Municipal publication windows" not in static_llms
    assert "Policy changes and token administration" in static_llms
    assert "## Operator Control Surface Status" in static_llms
    assert "Media analysis route" in static_llms
    assert "townlight_core_version" in static_api
    assert "1.3.0.dev6" in static_api
    assert "TOWNLIGHT_INSPECTIONS_STAFF_API_KEY" in static_api
    assert "townlight-inspections.json" in static_api

    manifest = json.loads((REPO_ROOT / "install-manifest.json").read_text(encoding="utf-8"))
    assert manifest["product"] == "Townlight Inspections"
    assert manifest["version"] == "1.13.0.3"
    assert manifest["agent_readiness_level"] == 1
    assert manifest["unreleased_main_level"] == 3
    assert manifest["public_endpoints"]["api_base"] == "/api/v1/townlight_inspections"
    windows = manifest["platforms"][0]
    assert "townlight-windows-v1.13.0.3" in windows["download_url"]
    assert "townlight-windows-v1.13.0.3" in windows["checksums_url"]
    assert "-PassThru" in windows["headless_bootstrap"]
    assert "exit $p.ExitCode" in windows["headless_bootstrap"]
    assert "API docs (/openapi.json, /docs, /redoc, /favicon.ico, /docs/oauth2-redirect); agent tokens blocked" in manifest[
        "human_only_gates"
    ]


def test_public_agents_off_switch_and_persisted_routes_still_work() -> None:
    public_client = _client("198.51.100.22")
    operator_client = _operator_client()
    assert public_client.get("/").status_code == 200
    assert public_client.get("/townlight_inspections").status_code == 200
    assert public_client.get("/health").status_code == 200
    assert public_client.get("/robots.txt").status_code == 200

    policy = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": False},
    )
    assert policy.status_code == 200, policy.text
    assert policy.json()["public_agents_enabled"] is False

    robots = public_client.get("/robots.txt")
    assert robots.status_code == 200
    assert "Content-Signal: search=no, ai-input=no, ai-train=no" in robots.text
    assert "Disallow: /" in robots.text

    for path in (
        "/llms.txt",
        "/api/v1/public/openapi.json",
        "/",
        "/townlight_inspections",
    ):
        response = public_client.get(path)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"

    for path, payload in PUBLIC_POST_ROUTES.items():
        response = public_client.post(path, json=payload)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"

    assert public_client.get("/health").status_code == 200
    assert public_client.get("/robots.txt").status_code == 200

    # Persisted inspection workpaper routes remain reachable when public agents are off.
    repeat = public_client.post(
        "/api/v1/townlight_inspections/cases/repeat-lookup",
        headers=STAFF_HEADERS,
        json=REPEAT_LOOKUP_PAYLOAD,
    )
    assert repeat.status_code == 200, repeat.text
    assert repeat.json()["repeat_case_count"] == 2
    report = public_client.post(
        "/api/v1/townlight_inspections/reports/draft",
        headers=STAFF_HEADERS,
        json=REPORT_DRAFT_PAYLOAD,
    )
    assert report.status_code == 200, report.text
    assert report.json()["report_id"] is None
    context = public_client.post(
        "/api/v1/townlight_inspections/context/inspection-review",
        headers=STAFF_HEADERS,
        json=INSPECTION_REVIEW_PAYLOAD,
    )
    assert context.status_code == 200, context.text
    assert (
        public_client.get(
            "/api/v1/townlight_inspections/reports/example", headers=STAFF_HEADERS
        ).status_code
        == 503
    )
    media = public_client.post(
        "/api/v1/townlight_inspections/media/analyse",
        headers=STAFF_HEADERS,
        json={"items": [_NOTE_ITEM]},
    )
    assert media.status_code == 200, media.text


def test_public_rate_limit_and_health_exemption() -> None:
    operator_client = _operator_client()
    policy = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"rate_limit_per_minute": 1},
    )
    assert policy.status_code == 200

    client = _client("198.51.100.23")
    first = client.get("/townlight_inspections")
    assert first.status_code == 200
    second = client.get("/townlight_inspections")
    assert second.status_code == 429
    assert int(second.headers["retry-after"]) >= 1
    assert second.json()["error"]["code"] == "public_rate_limited"
    assert client.get("/health").status_code == 200
    assert client.get("/robots.txt").status_code == 200

    # Discovery and public routes (including public compute POST routes) share one bucket.
    for path in (
        "/llms.txt",
        "/api/v1/public/openapi.json",
        "/",
    ):
        limited = client.get(path)
        assert limited.status_code == 429, path
        assert int(limited.headers["retry-after"]) >= 1
        assert limited.json()["error"]["code"] == "public_rate_limited"
    for path, payload in PUBLIC_POST_ROUTES.items():
        limited_post = client.post(path, json=payload)
        assert limited_post.status_code == 429, path
        assert int(limited_post.headers["retry-after"]) >= 1
        assert limited_post.json()["error"]["code"] == "public_rate_limited"

    # Persisted inspection workpaper routes are not subject to the public bucket.
    repeat = client.post(
        "/api/v1/townlight_inspections/cases/repeat-lookup",
        headers=STAFF_HEADERS,
        json=REPEAT_LOOKUP_PAYLOAD,
    )
    assert repeat.status_code == 200
    media = client.post(
        "/api/v1/townlight_inspections/media/analyse",
        headers=STAFF_HEADERS,
        json={"items": [_NOTE_ITEM]},
    )
    assert media.status_code == 200

    # A different client address gets its own bucket.
    other = _client("198.51.100.29")
    assert other.get("/").status_code == 200
    other_limited = other.get("/")
    assert other_limited.status_code == 429
    assert other_limited.json()["error"]["code"] == "public_rate_limited"


def test_delegated_mcp_lifecycle_audit_and_revocation() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "inspections-test-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    token_id = minted.json()["token"]["id"]
    agent_headers = {"Authorization": f"Bearer {token}"}
    agent_client = _client("198.51.100.24")

    disabled = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert disabled.status_code == 403
    assert disabled.json()["error"]["code"] == "delegated_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"delegated_agents_enabled": True},
    )
    assert enabled.status_code == 200

    init = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
    )
    assert init.status_code == 200
    assert init.json()["result"]["serverInfo"]["name"] == "Townlight Inspections"

    notified = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "method": "notifications/initialized"},
    )
    assert notified.status_code == 202

    tools = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    )
    tool_names = {tool["name"] for tool in tools.json()["result"]["tools"]}
    assert tool_names == {"inspections_health"}

    call_health = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "inspections_health", "arguments": {}},
        },
    )
    assert call_health.status_code == 200
    health_payload = json.loads(call_health.json()["result"]["content"][0]["text"])
    assert health_payload["status"] == "ok"
    assert health_payload["service"] == "townlight_inspections"
    assert health_payload["version"] == __version__
    assert health_payload["townlight_core_version"] == CORE_VERSION

    for _ in range(5):
        ping = agent_client.post(
            "/api/v1/agent/mcp",
            headers=agent_headers,
            json={"jsonrpc": "2.0", "id": 5, "method": "ping"},
        )
        assert ping.status_code == 200

    audit = operator_client.get("/api/v1/agent/audit", headers=STAFF_HEADERS)
    assert audit.status_code == 200
    audit_payload = audit.json()
    assert audit_payload["ping_count"] >= 5
    entries = audit_payload["entries"]
    assert any(entry["path_or_tool"] == "mcp:tool:inspections_health" for entry in entries)
    for entry in entries:
        assert {"token_id", "token_name", "method", "path_or_tool", "outcome", "status_code"} <= set(
            entry
        )

    tokens = operator_client.get("/api/v1/agent/tokens", headers=STAFF_HEADERS)
    assert tokens.status_code == 200
    assert token not in tokens.text

    revoked = operator_client.delete(
        f"/api/v1/agent/tokens/{token_id}",
        headers=STAFF_HEADERS,
    )
    assert revoked.status_code == 200
    after_revoke = agent_client.post(
        "/api/v1/agent/mcp",
        headers=agent_headers,
        json={"jsonrpc": "2.0", "id": 6, "method": "tools/list"},
    )
    assert after_revoke.status_code == 401
    assert after_revoke.json()["error"]["code"] == "agent_token_revoked"


def test_human_only_gate_blocks_agent_tokens_on_persisted_staff_and_control_routes() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "human-gate-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201
    agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}
    agent_client = _client("198.51.100.25")

    for method, path, payload in (
        ("POST", "/api/v1/townlight_inspections/cases/repeat-lookup", REPEAT_LOOKUP_PAYLOAD),
        ("POST", "/api/v1/townlight_inspections/reports/draft", REPORT_DRAFT_PAYLOAD),
        ("GET", "/api/v1/townlight_inspections/reports/r-001", None),
        ("POST", "/api/v1/townlight_inspections/context/inspection-review", INSPECTION_REVIEW_PAYLOAD),
        ("POST", "/api/v1/townlight_inspections/media/analyse", {"items": [_NOTE_ITEM]}),
        (
            "POST",
            "/api/v1/townlight_inspections/staff/reviews",
            {
                "inspection_id": "insp-100",
                "property_reference": "100 Main Street",
                "reason": "Needs review",
            },
        ),
        ("GET", "/api/v1/townlight_inspections/staff/reviews", None),
        (
            "PATCH",
            "/api/v1/townlight_inspections/staff/reviews/r-001",
            {"status": "resolved"},
        ),
        ("GET", "/api/v1/townlight_inspections/staff/reviews/summary", None),
        ("GET", "/api/v1/agent/policy", None),
        ("PUT", "/api/v1/agent/policy", {}),
        ("GET", "/api/v1/agent/tokens", None),
        ("POST", "/api/v1/agent/tokens", {"name": "x", "scopes": ["read"]}),
        ("DELETE", "/api/v1/agent/tokens/tok-001", None),
        ("GET", "/api/v1/agent/audit", None),
        ("GET", "/openapi.json", None),
        ("GET", "/docs", None),
        ("GET", "/redoc", None),
        ("GET", "/favicon.ico", None),
        ("GET", "/docs/oauth2-redirect", None),
    ):
        response = agent_client.request(method, path, headers=agent_headers, json=payload)
        assert response.status_code == 403, f"{method} {path} returned {response.status_code}"
        assert response.json()["detail"] == "This operation requires a human operator session."

    # Discovery and public routes remain reachable with an agent Bearer token.
    for path in (
        "/health",
        "/robots.txt",
        "/llms.txt",
        "/api/v1/public/openapi.json",
        "/",
        "/townlight_inspections",
    ):
        assert agent_client.get(path, headers=agent_headers).status_code == 200, path
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = agent_client.post(path, headers=agent_headers, json=payload)
        assert response.status_code == 200, f"{path} returned {response.status_code}: {response.text}"


def test_persisted_workpaper_routes_are_human_only_with_database_configured(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    db_path = tmp_path / "townlight-inspections-agent-ready.db"
    db_url = f"sqlite+pysqlite:///{db_path.as_posix()}"
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_CASE_DB_URL", db_url)
    _dispose_case_repository()
    try:
        operator_client = _operator_client()
        minted = operator_client.post(
            "/api/v1/agent/tokens",
            headers=STAFF_HEADERS,
            json={"name": "persistence-gate-agent", "scopes": ["read"]},
        )
        assert minted.status_code == 201, minted.text
        agent_headers = {"Authorization": f"Bearer {minted.json()['bearer_token']}"}
        agent_client = _client("198.51.100.27")

        for path, payload in (
            ("/api/v1/townlight_inspections/cases/repeat-lookup", REPEAT_LOOKUP_PAYLOAD),
            ("/api/v1/townlight_inspections/reports/draft", REPORT_DRAFT_PAYLOAD),
            ("/api/v1/townlight_inspections/context/inspection-review", INSPECTION_REVIEW_PAYLOAD),
        ):
            blocked = agent_client.post(path, headers=agent_headers, json=payload)
            assert blocked.status_code == 403, path
            assert blocked.json()["detail"] == (
                "This operation requires a human operator session."
            )
        assert not db_path.exists()

        repository = InspectionCaseRepository(db_url=db_url)
        try:
            with repository.engine.begin() as connection:
                report_count = connection.execute(
                    sa.select(sa.func.count()).select_from(inspection_report_records)
                ).scalar_one()
                staff_count = connection.execute(
                    sa.select(sa.func.count()).select_from(staff_review_queue_records)
                ).scalar_one()
            assert report_count == 0
            assert staff_count == 0

            # Without the staff key, human requests are refused and write no rows.
            for path, payload in (
                ("/api/v1/townlight_inspections/cases/repeat-lookup", REPEAT_LOOKUP_PAYLOAD),
                ("/api/v1/townlight_inspections/reports/draft", REPORT_DRAFT_PAYLOAD),
                ("/api/v1/townlight_inspections/context/inspection-review", INSPECTION_REVIEW_PAYLOAD),
            ):
                refused = operator_client.post(path, json=payload)
                assert refused.status_code == 403, path
                assert refused.json()["detail"]["message"] == "Staff role required."
            refused_get = operator_client.get("/api/v1/townlight_inspections/reports/r-001")
            assert refused_get.status_code == 403
            with repository.engine.begin() as connection:
                report_count = connection.execute(
                    sa.select(sa.func.count()).select_from(inspection_report_records)
                ).scalar_one()
                staff_count = connection.execute(
                    sa.select(sa.func.count()).select_from(staff_review_queue_records)
                ).scalar_one()
            assert report_count == 0
            assert staff_count == 0

            # A human POST writes report and staff review rows.
            saved_report = operator_client.post(
                "/api/v1/townlight_inspections/reports/draft",
                headers=STAFF_HEADERS,
                json=REPORT_DRAFT_PAYLOAD,
            )
            assert saved_report.status_code == 200, saved_report.text
            report_id = saved_report.json()["report_id"]
            assert report_id
            assert saved_report.json()["staff_review_id"]
            fetched_report = operator_client.get(
                f"/api/v1/townlight_inspections/reports/{report_id}",
                headers=STAFF_HEADERS,
            )
            assert fetched_report.status_code == 200
            assert fetched_report.json()["inspection_id"] == "insp-100"

            repeat = operator_client.post(
                "/api/v1/townlight_inspections/cases/repeat-lookup",
                headers=STAFF_HEADERS,
                json=REPEAT_LOOKUP_PAYLOAD,
            )
            assert repeat.status_code == 200, repeat.text
            assert repeat.json()["repeat_case_count"] == 2
            context = operator_client.post(
                "/api/v1/townlight_inspections/context/inspection-review",
                headers=STAFF_HEADERS,
                json=INSPECTION_REVIEW_PAYLOAD,
            )
            assert context.status_code == 200, context.text
            assert context.json()["repeat_case_count"] == 2

            with repository.engine.begin() as connection:
                report_count = connection.execute(
                    sa.select(sa.func.count()).select_from(inspection_report_records)
                ).scalar_one()
                staff_count = connection.execute(
                    sa.select(sa.func.count()).select_from(staff_review_queue_records)
                ).scalar_one()
            assert report_count == 1
            assert staff_count == 1

            # With public agents OFF, a human POST to the persisted routes still succeeds.
            off = operator_client.put(
                "/api/v1/agent/policy",
                headers=STAFF_HEADERS,
                json={"public_agents_enabled": False},
            )
            assert off.status_code == 200
            still_saved = operator_client.post(
                "/api/v1/townlight_inspections/reports/draft",
                headers=STAFF_HEADERS,
                json=REPORT_DRAFT_PAYLOAD,
            )
            assert still_saved.status_code == 200, still_saved.text
            assert still_saved.json()["report_id"]
        finally:
            repository.engine.dispose()
    finally:
        _dispose_case_repository()


def test_operator_requires_human_staff_session_in_default_mode(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client = _client("198.51.100.26")
    monkeypatch.delenv("TOWNLIGHT_INSPECTIONS_STAFF_API_KEY", raising=False)
    unconfigured = client.get("/api/v1/agent/policy")
    assert unconfigured.status_code == 503
    assert "Staff API key auth is not configured." in unconfigured.text
    assert "TOWNLIGHT_INSPECTIONS_STAFF_API_KEY" in unconfigured.text

    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_STAFF_API_KEY", "test-only-key")
    missing = client.get("/api/v1/agent/policy")
    assert missing.status_code == 403
    assert missing.json()["detail"]["message"] == "Staff role required."

    wrong_role = client.get(
        "/api/v1/agent/policy",
        headers={
            "X-Townlight-Inspections-Staff-Key": "test-only-key",
            "X-Townlight-Inspections-Role": "viewer",
        },
    )
    assert wrong_role.status_code == 403
    assert wrong_role.json()["detail"]["message"] == "Staff role required."

    wrong_key = client.get(
        "/api/v1/agent/policy",
        headers={
            "X-Townlight-Inspections-Staff-Key": "not-the-key",
            "X-Townlight-Inspections-Role": "staff",
        },
    )
    assert wrong_key.status_code == 403
    assert wrong_key.json()["detail"]["message"] == "Staff API key is missing or invalid."

    # An agent Bearer token cannot administer Agent Access.
    agent_token_headers = {"Authorization": "Bearer tl_agent_not-a-real-token"}
    agent_policy = client.get("/api/v1/agent/policy", headers=agent_token_headers)
    assert agent_policy.status_code == 403
    assert agent_policy.json()["detail"] == "This operation requires a human operator session."

    allowed = client.get("/api/v1/agent/policy", headers=STAFF_HEADERS)
    assert allowed.status_code == 200
    assert allowed.json()["public_agents_enabled"] is True

    app.dependency_overrides[require_agent_operator] = lambda: "override-operator"
    try:
        overridden = client.get("/api/v1/agent/policy")
        assert overridden.status_code == 200
    finally:
        app.dependency_overrides.pop(require_agent_operator, None)


def test_env_policy_typo_fails_closed_and_sidecar_precedence(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    policy = load_policy_from_env("TOWNLIGHT_INSPECTIONS")
    assert policy.public_agents_enabled is True
    assert policy.ai_training_allowed is False
    assert policy.delegated_agents_enabled is False
    assert policy.rate_limit_per_minute == 60

    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_PUBLIC_AGENTS_ENABLED", "tru")
    typo_policy = load_policy_from_env("TOWNLIGHT_INSPECTIONS")
    assert typo_policy.public_agents_enabled is False

    override = tmp_path / "override.json"
    profile_root = tmp_path / "profile"
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_AGENT_ACCESS_PATH", str(override))
    monkeypatch.setenv("TOWNLIGHT_PROFILE_ROOT", str(profile_root))
    # When both are set, the explicit agent-access override wins.
    assert resolve_agent_access_path() == override

    monkeypatch.delenv("TOWNLIGHT_INSPECTIONS_AGENT_ACCESS_PATH")
    assert (
        resolve_agent_access_path()
        == profile_root / "agent-access" / "townlight-inspections.json"
    )

    monkeypatch.delenv("TOWNLIGHT_PROFILE_ROOT")
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_TESTING", "1")
    testing_path = resolve_agent_access_path()
    assert testing_path.parent.name == "townlight-agent-access"
    assert testing_path.name.startswith("townlight-inspections-")

    monkeypatch.delenv("TOWNLIGHT_INSPECTIONS_TESTING")
    monkeypatch.delenv("LOCALAPPDATA", raising=False)
    if os.name == "nt":
        assert resolve_agent_access_path().name == "townlight-inspections.json"


def test_mount_uses_townlight_inspections_env_prefix_for_default_policy(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    assert ENV_PREFIX == "TOWNLIGHT_INSPECTIONS"
    monkeypatch.setenv(
        "TOWNLIGHT_INSPECTIONS_AGENT_ACCESS_PATH", str(tmp_path / "agent-access.json")
    )
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_PUBLIC_AGENTS_ENABLED", "false")
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_AI_TRAINING_ALLOWED", "true")
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_DELEGATED_AGENTS_ENABLED", "true")
    monkeypatch.setenv("TOWNLIGHT_INSPECTIONS_AGENT_RATE_LIMIT_PER_MINUTE", "17")

    fresh_app = FastAPI()
    store = mount_inspections_agent_ready(fresh_app)
    policy = store.policy()
    assert policy.public_agents_enabled is False
    assert policy.ai_training_allowed is True
    assert policy.delegated_agents_enabled is True
    assert policy.rate_limit_per_minute == 17

    # A different prefix must not pick up TOWNLIGHT_INSPECTIONS_* values.
    other = load_policy_from_env("OTHER_MODULE")
    assert other.public_agents_enabled is True
    assert other.ai_training_allowed is False
    assert other.delegated_agents_enabled is False
    assert other.rate_limit_per_minute == 60


def test_root_path_prefix_enforces_public_policy_and_mcp() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "root-path-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"delegated_agents_enabled": True, "public_agents_enabled": False},
    )
    assert enabled.status_code == 200

    prefixed = TestClient(app, client=("198.51.100.30", 50000), root_path="/inspections")
    off_page = prefixed.get("/inspections/townlight_inspections")
    assert off_page.status_code == 403
    assert off_page.json()["error"]["code"] == "public_agents_disabled"

    mcp = prefixed.post(
        "/inspections/api/v1/agent/mcp",
        headers={"Authorization": f"Bearer {token}"},
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert mcp.status_code == 200, mcp.text
    assert {tool["name"] for tool in mcp.json()["result"]["tools"]} == {"inspections_health"}


def test_trusted_proxy_isolates_resident_public_rate_limit_buckets() -> None:
    from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

    operator_client = _operator_client()
    policy = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"rate_limit_per_minute": 1},
    )
    assert policy.status_code == 200

    proxied = ProxyHeadersMiddleware(app, trusted_hosts=["172.30.0.1"])
    gateway_client = TestClient(proxied, client=("172.30.0.1", 50000))
    resident_a = gateway_client.get(
        "/townlight_inspections",
        headers={"X-Forwarded-For": "203.0.113.10"},
    )
    assert resident_a.status_code == 200
    resident_b = gateway_client.get(
        "/townlight_inspections",
        headers={"X-Forwarded-For": "203.0.113.11"},
    )
    assert resident_b.status_code == 200
    resident_a_again = gateway_client.get(
        "/townlight_inspections",
        headers={"X-Forwarded-For": "203.0.113.10"},
    )
    assert resident_a_again.status_code == 429
    assert resident_a_again.json()["error"]["code"] == "public_rate_limited"

    # An untrusted peer cannot rotate X-Forwarded-For to get fresh buckets.
    untrusted = TestClient(proxied, client=("198.51.100.40", 50000))
    first = untrusted.get(
        "/townlight_inspections",
        headers={"X-Forwarded-For": "203.0.113.20"},
    )
    assert first.status_code == 200
    second = untrusted.get(
        "/townlight_inspections",
        headers={"X-Forwarded-For": "203.0.113.21"},
    )
    assert second.status_code == 429
    assert second.json()["error"]["code"] == "public_rate_limited"


def test_media_analyse_requires_staff_key() -> None:
    client = _client("198.51.100.28")
    payload = {"items": [_NOTE_ITEM]}
    missing = client.post("/api/v1/townlight_inspections/media/analyse", json=payload)
    assert missing.status_code == 403
    assert missing.json()["detail"]["message"] == "Staff role required."
    wrong_key = client.post(
        "/api/v1/townlight_inspections/media/analyse",
        headers={
            "X-Townlight-Inspections-Role": "staff",
            "X-Townlight-Inspections-Staff-Key": "wrong-key",
        },
        json=payload,
    )
    assert wrong_key.status_code == 403
    assert wrong_key.json()["detail"]["message"] == "Staff API key is missing or invalid."
    allowed = client.post(
        "/api/v1/townlight_inspections/media/analyse",
        headers=STAFF_HEADERS,
        json=payload,
    )
    assert allowed.status_code == 200, allowed.text


class _UvicornRootPath:
    """Simulate uvicorn setting scope['path'] = root_path + request path."""

    def __init__(self, target_app: Any, root_path: str) -> None:
        self.app = target_app
        self.root_path = root_path

    async def __call__(self, scope: Any, receive: Any, send: Any) -> None:
        if scope["type"] == "http":
            scope = dict(scope)
            scope["root_path"] = self.root_path
            scope["path"] = self.root_path + scope["path"]
        await self.app(scope, receive, send)


def test_trailing_newline_path_cannot_bypass_public_policy_or_rate_limit() -> None:
    operator_client = _operator_client()
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    client = _client("198.51.100.41")
    for path in (
        "/townlight_inspections%0A",
        "/llms.txt%0A",
        "/api/v1/public/openapi.json%0A",
    ):
        response = client.get(path)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = client.post(path + "%0A", json=payload)
        assert response.status_code == 403, path
        assert response.json()["error"]["code"] == "public_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    app.state.public_rate_limiter.reset()

    limited_client = _client("198.51.100.42")
    first = limited_client.post(
        "/api/v1/townlight_inspections/export%0A",
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_inspections/export"],
    )
    assert first.status_code != 429, first.text
    for _ in range(2):
        limited = limited_client.post(
            "/api/v1/townlight_inspections/export%0A",
            json=PUBLIC_POST_ROUTES["/api/v1/townlight_inspections/export"],
        )
        assert limited.status_code == 429, limited.text
        assert limited.json()["error"]["code"] == "public_rate_limited"

    other = _client("198.51.100.43")
    first_page = other.get("/townlight_inspections%0A")
    assert first_page.status_code in {200, 404}, first_page.text
    second_page = other.get("/townlight_inspections%0A")
    assert second_page.status_code == 429
    assert second_page.json()["error"]["code"] == "public_rate_limited"


def test_trailing_slash_root_path_enforces_public_policy_rate_limit_and_mcp() -> None:
    operator_client = _operator_client()
    minted = operator_client.post(
        "/api/v1/agent/tokens",
        headers=STAFF_HEADERS,
        json={"name": "trailing-slash-root-agent", "scopes": ["read"]},
    )
    assert minted.status_code == 201, minted.text
    token = minted.json()["bearer_token"]
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"delegated_agents_enabled": True, "public_agents_enabled": False},
    )
    assert off.status_code == 200

    prefixed = TestClient(app, client=("198.51.100.31", 50000), root_path="/inspections/")
    for path in (
        "/inspections//townlight_inspections",
        "/inspections//llms.txt",
        "/inspections//api/v1/public/openapi.json",
    ):
        response = prefixed.get(path)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"
    for path, payload in PUBLIC_POST_ROUTES.items():
        response = prefixed.post("/inspections/" + path, json=payload)
        assert response.status_code == 403, (path, response.text)
        assert response.json()["error"]["code"] == "public_agents_disabled"

    mcp = prefixed.post(
        "/inspections//api/v1/agent/mcp",
        headers={"Authorization": f"Bearer {token}"},
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"},
    )
    assert mcp.status_code == 200, mcp.text
    assert {tool["name"] for tool in mcp.json()["result"]["tools"]} == {"inspections_health"}

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    app.state.public_rate_limiter.reset()
    limited = TestClient(app, client=("198.51.100.32", 50000), root_path="/inspections/")
    first = limited.post(
        "/inspections//api/v1/townlight_inspections/export",
        json=PUBLIC_POST_ROUTES["/api/v1/townlight_inspections/export"],
    )
    assert first.status_code != 429, first.text
    for _ in range(2):
        blocked = limited.post(
            "/inspections//api/v1/townlight_inspections/export",
            json=PUBLIC_POST_ROUTES["/api/v1/townlight_inspections/export"],
        )
        assert blocked.status_code == 429, blocked.text
        assert blocked.json()["error"]["code"] == "public_rate_limited"


def test_odd_root_path_values_enforce_public_policy_and_rate_limit() -> None:
    operator_client = _operator_client()
    off = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": False},
    )
    assert off.status_code == 200

    for index, root_path in enumerate(("inspections", "inspections/", "//inspections")):
        wrapped = _UvicornRootPath(app, root_path)
        client = TestClient(wrapped, client=(f"198.51.100.{60 + index}", 50000))
        for path in ("/", "/townlight_inspections", "/llms.txt", "/api/v1/public/openapi.json"):
            response = client.get(path)
            assert response.status_code == 403, (root_path, path, response.text)
            assert response.json()["error"]["code"] == "public_agents_disabled"
        post_response = client.post(
            "/api/v1/townlight_inspections/export",
            json=PUBLIC_POST_ROUTES["/api/v1/townlight_inspections/export"],
        )
        assert post_response.status_code == 403, (root_path, post_response.text)
        assert post_response.json()["error"]["code"] == "public_agents_disabled"

    enabled = operator_client.put(
        "/api/v1/agent/policy",
        headers=STAFF_HEADERS,
        json={"public_agents_enabled": True, "rate_limit_per_minute": 1},
    )
    assert enabled.status_code == 200
    for index, root_path in enumerate(("inspections", "inspections/", "//inspections")):
        app.state.public_rate_limiter.reset()
        wrapped = _UvicornRootPath(app, root_path)
        client = TestClient(wrapped, client=(f"198.51.100.{70 + index}", 50000))
        first = client.get("/townlight_inspections")
        assert first.status_code == 200, (root_path, first.text)
        second = client.get("/townlight_inspections")
        assert second.status_code == 429, (root_path, second.text)
        assert second.json()["error"]["code"] == "public_rate_limited"
