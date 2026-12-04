<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
# Portability

The canonical core/resources are shared; loading and tool access are host-specific. The repository baseline uses HARNESS.md plus catalog paths. Codex binds workspace AGENTS.md and six supporting skills under `.agents/skills`. Antigravity binds workspace `AGENTS.md`, five flat progressive `.agents/rules/*.md` (`trigger: model_decision`), and six supporting skills under `.agents/skills`. Copilot packages one knowledge-curation-core resource skill plus six supporting capabilities, with SKILL.md at each ZIP root. There is no separately duplicated curator and core carrier.

Official mechanisms and check dates are recorded in adapters/*/profile.json. They were checked during development of the reused binding design; a new package still requires actual host trials. Package success does not prove discovery, tool availability or behavior. Do not equate model outputs across hosts.

The conversational baseline needs accessible material, not execution. Graph/CSV calculations use their actual helpers; Excel, plotting and Word require applicable enabled tools/dependencies. If absent, state what was not checked and give useful scoped help. No global installation, model/provider endpoint, cloud service or durable registry is provisioned.

Runtime packages include only core/resources, selected capabilities and licensing/provenance information. Author-side eval answers, tests and tools are excluded. A complete source archive intentionally includes development/evaluation source and is not a single runtime upload.

The packaging design is adapted from a separate author-supplied FDE project but copied resources live here. No user must install that project or resolve a private path. Optional OKF and external source documents remain selected references, not assumed installed integrations.
