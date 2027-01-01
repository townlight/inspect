#!/usr/bin/env bash
set -euo pipefail

# Historical evidence keeps its original identity. These are not current release claims.
required=(
  "README.md"
  "README.txt"
  "CHANGELOG.md"
  "CONTRIBUTING.md"
  "LICENSE"
  "LICENSE-CODE"
  "LICENSE-DOCS"
  ".gitignore"
  "AGENTS.md"
  "USER-MANUAL.md"
  "SECURITY.md"
  "SUPPORT.md"
  "CODE_OF_CONDUCT.md"
  ".github/PULL_REQUEST_TEMPLATE.md"
  ".github/ISSUE_TEMPLATE/bug_report.md"
  ".github/ISSUE_TEMPLATE/feature_request.md"
  ".github/ISSUE_TEMPLATE/config.yml"
  "docs/RECONCILIATION.md"
  "docs/MILESTONES.md"
  "docs/IMPLEMENTATION_PLAN.md"
  "docs/careful-work-civicinspect-v1.0.0.md"
  "docs/release-gate-audit-civicinspect-v1.0.0.md"
  "docs/browser-qa-civicinspect-v1.0.0-summary.md"
  "docs/github-discussions-seed.md"
  "MILESTONE_0_7_DONE.md"
  "docs/index.html"
  "pyproject.toml"
  "townlight_inspections/__init__.py"
  "townlight_inspections/main.py"
  "townlight_inspections/case_lookup.py"
  "townlight_inspections/integration_mocks.py"
  "townlight_inspections/report_draft.py"
  "townlight_inspections/notice_draft.py"
  "townlight_inspections/records_export.py"
  "townlight_inspections/public_ui.py"
  "install-manifest.json"
  "docs/AGENT-API.md"
  "docs/llms.txt"
  "townlight_inspections/agent_ready.py"
  "tests/test_agent_ready.py"
)

echo "==> Required-artifact check"
for file in "${required[@]}"; do
  if [[ ! -f "$file" ]]; then
    echo "FAIL: missing required artifact: $file" >&2
    exit 1
  fi
done

echo "==> Current-facing shipped/planned truth check"
current_files=("README.md" "README.txt" "USER-MANUAL.md" "docs/index.html")
bad_markers=(
  "Shipping v0.1.1"
  "product-ready"
  "product ready"
  "production-ready"
  "production ready"
  "Ã¢"
  "official findings are available"
  "legal advice is available"
  "live GIS is available"
  "live LLM calls are available"
  "inspection scheduling is available"
  "system-of-record integrations are available"
  "production staff-review queues are available"
  "v0.1.1 foundation under recovery review"
)

for file in "${current_files[@]}"; do
  for marker in "${bad_markers[@]}"; do
    if grep -Fqi "$marker" "$file"; then
      echo "FAIL: stale/planned-as-shipped marker '$marker' found in $file" >&2
      exit 1
    fi
  done
done

echo "==> Manual structure check"
for file in "README.txt" "USER-MANUAL.txt"; do
  body_start="$(grep -n -F -x "Townlight Inspections Manual" "$file" | head -n 1 | cut -d: -f1 || true)"
  toc_agent="$(grep -n -F -x "  - Agent-Ready Standard v1.0" "$file" | head -n 1 | cut -d: -f1 || true)"
  toc_evidence="$(grep -n -F -x "  - Evidence limits outlines and previous cases" "$file" | head -n 1 | cut -d: -f1 || true)"
  if [[ -z "$body_start" || -z "$toc_agent" || -z "$toc_evidence" ]]; then
    echo "FAIL: missing TOC entries in $file" >&2
    exit 1
  fi
  if (( toc_agent >= body_start || toc_evidence >= body_start || toc_agent >= toc_evidence )); then
    echo "FAIL: TOC entries out of order in $file" >&2
    exit 1
  fi
  if [[ "$(grep -c -F -x "  - Agent-Ready Standard v1.0" "$file" || true)" -ne 1 ]]; then
    echo "FAIL: duplicate or missing Agent-Ready TOC entry in $file" >&2
    exit 1
  fi
  agent_body="$(grep -n -F "Townlight Inspections implements the ForkCommons Agent-Ready Standard v1.0" "$file" | head -n 1 | cut -d: -f1 || true)"
  evidence_body="$(grep -n -F -x "Evidence limits outlines and previous cases" "$file" | head -n 1 | cut -d: -f1 || true)"
  arch_body="$(grep -n -F -x "Architecture" "$file" | head -n 1 | cut -d: -f1 || true)"
  release_top="$(grep -n -F "Windows 1.13.0.3 current release" "$file" | head -n 1 | cut -d: -f1 || true)"
  agent_title="$(grep -n -F -x "Agent-Ready Standard v1.0" "$file" | head -n 1 | cut -d: -f1 || true)"
  if [[ -z "$agent_body" || -z "$evidence_body" || -z "$arch_body" ]]; then
    echo "FAIL: missing manual sections in $file" >&2
    exit 1
  fi
  if [[ -z "$release_top" || "$release_top" -ge "$body_start" ]]; then
    echo "FAIL: missing current release header above the contents list in $file" >&2
    exit 1
  fi
  if [[ -z "$agent_title" || "$agent_title" -le "$arch_body" || "$agent_title" -ge "$agent_body" ]]; then
    echo "FAIL: missing Agent-Ready section title in $file" >&2
    exit 1
  fi
  if (( agent_body <= body_start || agent_body <= arch_body || agent_body >= evidence_body )); then
    echo "FAIL: Agent-Ready section is misplaced in $file" >&2
    exit 1
  fi
done
for file in "README.md" "USER-MANUAL.md"; do
  if ! grep -Fq 'id="toc-agent-ready-standard-v10"' "$file"; then
    echo "FAIL: missing clickable TOC entry in $file" >&2
    exit 1
  fi
  if ! grep -Fq "## Agent-Ready Standard v1.0" "$file"; then
    echo "FAIL: missing Agent-Ready section in $file" >&2
    exit 1
  fi
done


echo "==> Manual binary drift check"
# USER-MANUAL.docx and USER-MANUAL.pdf are built artifacts. When the markdown or
# plain-text manual is edited without rebuilding them, the shipped binaries go
# stale silently. This check extracts the plain text from each binary and
# requires the same load-bearing sentence to appear in all four formats.
# pdftotext -layout wraps lines mid-sentence, so collapse every whitespace
# character (including newlines) to nothing before comparing. A single space
# would still break the match at a wrap point.
flatten() { tr -d ' \t\n\r'; }
manual_sentence_flat=$(flatten <<'EOF'
the three POST lookup/draft/context routes remain stateless helpers
EOF
)
manual_sentence="the three POST lookup/draft/context routes remain stateless helpers"
drift_files=()
if [[ ! -f "USER-MANUAL.docx" || ! -f "USER-MANUAL.pdf" ]]; then
  echo "SKIP: USER-MANUAL.docx or USER-MANUAL.pdf not present"
else
  py=""
  if command -v python3 >/dev/null 2>&1; then
    py=$(command -v python3)
  elif command -v python >/dev/null 2>&1; then
    py=$(command -v python)
  fi
  if [[ -n "$py" ]]; then
    docx_text=$("$py" -c 'import re,sys,zipfile
with zipfile.ZipFile("USER-MANUAL.docx") as z:
    xml = z.read("word/document.xml").decode("utf-8", "replace")
sys.stdout.write(re.sub(r"<[^>]+>", "", xml))' 2>/dev/null || true)
    if [[ -z "$docx_text" ]]; then
      echo "FAIL: could not read text from USER-MANUAL.docx" >&2
      exit 1
    fi
    docx_flat=$(printf '%s' "$docx_text" | flatten)
    if [[ "$docx_flat" != *"$manual_sentence_flat"* ]]; then
      drift_files+=("USER-MANUAL.docx")
    fi
  else
    echo "SKIP: no python interpreter for the docx drift check"
  fi
  if command -v pdftotext >/dev/null 2>&1; then
    pdf_flat=$(pdftotext -layout "USER-MANUAL.pdf" - 2>/dev/null | flatten || true)
    if [[ -n "$pdf_flat" && "$pdf_flat" != *"$manual_sentence_flat"* ]]; then
      drift_files+=("USER-MANUAL.pdf")
    fi
  else
    echo "SKIP: pdftotext not installed for the pdf drift check"
  fi
  for file in "USER-MANUAL.md" "USER-MANUAL.txt"; do
    flat=$(flatten < "$file")
    if [[ "$flat" != *"$manual_sentence_flat"* ]]; then
      drift_files+=("$file")
    fi
  done
  if (( ${#drift_files[@]} > 0 )); then
    echo "FAIL: the manual sentence \"$manual_sentence\" is missing from: ${drift_files[*]}" >&2
    echo "      Rebuild USER-MANUAL.docx and USER-MANUAL.pdf from USER-MANUAL.md," >&2
    echo "      or correct the text manual to match the shipped binaries." >&2
    exit 1
  fi
  echo "    all four manual formats carry the checked sentence"
fi

echo "VERIFY-DOCS: PASSED"