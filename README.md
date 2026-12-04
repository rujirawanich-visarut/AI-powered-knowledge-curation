<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
# AI-powered Knowledge Curation Harness

**Read experience. Develop conditional knowledge. Preserve the right to revise it.**

A new portable, Polymath-derived harness for AARs, raw narratives, cross-case inquiry, Conditional Knowledge Cards and scoped procedural drafts. It combines a curation core with six supporting capabilities. It does not depend on an FDE Harness installation or a private knowledge repository.

Version **0.1.0 — local pre-release**. [Verification](docs/VERIFICATION.md) distinguishes local checks from unexecuted native-host and behavioral trials. This is not a knowledge approval service, graph database, foundation model or autonomous learning system.

## Start

Open this checkout in a capable host and ask:

> Read HARNESS.md for this knowledge curation task. Start from the material I provide. Preserve reported claims, conditions, counterevidence and unknowns. Choose the smallest useful output; do not turn a hypothesis into an operating instruction or save/publish without the scope I request.

ไทย: “ช่วยอ่าน AAR ชุดนี้ เทียบเงื่อนไขและคิดต่อจากหลักฐาน ถ้าความรู้ยังไม่พร้อมสรุป ให้เก็บคำถามที่ช่วยเปลี่ยนความเข้าใจ ไม่ต้องฝืนทำเป็น Best Practice”

## What it does

- Distinguishes event, intervention, outcome, explanation, evidence and unknowns.
- Tests comparability, source independence, plausible mechanisms, proxies and time horizons.
- Produces Case Notes, Comparisons, Learning Questions, KC drafts, review/readiness packs and requested PROC drafts.
- Preserves claim basis separately from asset status, review, observation, currency, authority and reuse scope.
- Revises only affected knowledge, preserving lineage and limits within authorized storage.

KC and PROC are different artifact families. A reviewed hypothesis can remain hypothetical. Current knowledge can be contested and advisory-only. Saving, importing, retrieval and appropriate use require different evidence.

## Portable packages

Python 3.11+ is needed for local build tools; plain-text conversation needs no Python or cloud service. From the repository:

```text
python tools/build_host_package.py codex --output ../curation-codex-0.1.0
python tools/build_host_package.py antigravity --output ../curation-antigravity-0.1.0
python tools/build_host_package.py copilot --output ../curation-copilot-0.1.0
python tools/build_source_release.py --output dist/ai-knowledge-curation-harness-0.1.0-source.zip
```

Destinations must be new. Read generated HOST.md. The builder neither installs globally nor uploads. Copilot output is separate agent instructions, one curation-core ZIP and six supporting skill ZIPs. Codex uses workspace `AGENTS.md` and `.agents/skills`; Antigravity uses workspace `AGENTS.md`, five progressive `.agents/rules/*.md` (`trigger: model_decision`), and `.agents/skills`. [Portability](docs/portability.md) explains what is and is not tested. The full source archive includes author-side development/evaluation material; do not upload it as one runtime skill.

## Supporting capabilities

Cartographer, Data Explorer, Research Companion, Learning Lab, Story Architect and Document Steward remain bounded capabilities of one agent. Select them by the deliverable using [catalog.json](catalog.json). The compiler used during design is not required for routine curation. No mandatory graph, interview, quiz, full research cycle or skill swarm.

Read the [architecture](docs/architecture.md), [evolution lens](references/knowledge-evolution.md) and [procedural readiness](references/procedural-readiness.md) selectively. Artifact guides are under artifacts/. OKF is optional and is not claimed fully implemented by this release.

## Local checks

```text
python -m pip install -r requirements-dev.txt
python tools/validate.py
python -m unittest discover -s tests -v
python tools/check_knowledge_draft.py examples/KC-SYN-HANDOFF-001.md
```

Dependency installation is explicit, never automatic. Excel/plots/DOCX have separate optional dependencies. The draft checker checks a selected structured **advisory draft** contract, not truth, approval, causal validity or all prose meaning. It is author-side tooling, not an enforcement engine bundled into every host. [eval/README.md](eval/README.md) describes unexecuted semantic probes; expected outcomes are excluded from runtime packages.

## Attribution and release scope

Selected runtime/code/contracts use **AGPL-3.0-only**; designated explanatory documentation uses **CC-BY-SA-4.0**, with retained upstream exceptions. See [LICENSE.md](LICENSE.md), [NOTICE.txt](NOTICE.txt), [license-map.json](license-map.json) and [source provenance](docs/BASELINE_PROVENANCE.json). The split is by file function, not a choice of either license for all files.

The operating reference and evolution lens were adapted selectively; source-version drift and reuse changes are in [source bindings](docs/SOURCE_BINDINGS.md). Private chats, corporate inputs and approval records are not bundled. Attribution and file checks are not originality, ownership or patent-clearance certifications. No institutional/vendor endorsement is asserted.

This local build creates no public GitHub repository or release, and no host/tenant installation. Share the canonical corresponding source with generated distributions and review actual public files before publishing.
