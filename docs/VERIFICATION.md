<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
# Verification record

Version 0.1.0, prepared 2026-12-04. Checks ran locally on Windows (Python 3.13) and Linux (Python 3.12). No fresh host/model trial, tenant installation, knowledge-repository ingestion, retrieval test, or paid provider call was performed.

## Observed local results

| Command/work | Result | Scope |
|---|---|---|
| `python tools/validate.py` | PASS: 131 selected files, six supporting skills, 116 local links | Source syntax/metadata, links, selected inventory and provenance byte binding |
| `python -m unittest discover -s tests -v` | 25 tests passed | Bounded helper, packaging, Antigravity auto-load, draft-shape and release cases |
| Check both synthetic KC/PROC examples | PASS; approval_proven=false; semantic_fidelity_verified=false | Explicit structured advisory-draft contract only |
| Build Codex package | 96 files | Local workspace artifact; no native activation trial |
| Build Antigravity package | 101 files (`AGENTS.md` + 5 `.agents/rules/*.md` + 6 `.agents/skills/*`) | Local auto-load workspace artifact; no live host trial |
| Build Copilot package | 18 files including seven skill ZIPs | Core plus six supporting capabilities; no tenant upload trial |

Helper tests exercised supplied graph structure, Thai labels, dangling-edge rejection, inert label data, CSV mean/count, unchanged input bytes and missing-input rejection. Packaging tests exercised actual curation references/templates, native catalog paths, root SKILL.md, license inventory, preserved MIT notice bytes, reproducible archives, manifest readback, traversal/no-overwrite guards and exclusion of eval/tests/tools from runtime inputs.

Draft checks rejected review/approval status used as a claim basis, mismatched artifact identity/class, operational approval metadata, malformed status types and duplicate status keys. Unknown fields remain unchanged because the checker is read-only. A shape PASS does not check whether a claim is true, whether source lineage is accurate, whether every material statement is annotated, whether a procedural step is semantically justified or whether a reviewer/authority is authentic.

Source-release tests retained development/helper source and excluded generated/private output. An unlisted workspace file was not archived. The Markdown checker distinguished literal code examples from active resource links.

## Not run or not established

- The 14 authored semantic cases, native discovery, appropriate routing/omission and meaning preservation in a fresh Codex, Antigravity or Copilot session.
- Real expert review, causal validation, procedural/operational approval, business value or full policy enforcement.
- Target-repository import, retrieval or appropriate use; source file delivery is separate.
- Optional Excel/plot/DOCX operations, visual layout review or external retrieval.
- Full OKF conformance, a universal graph/state machine, durable registry or approval queue.

Generated host artifacts and the source archive are under ignored dist/. Source/version bindings and reviewed reuse changes are documented separately. Local checks do not certify licensing rights, originality, patent clearance or vendor/tenant support.
