<!-- SPDX-License-Identifier: AGPL-3.0-only -->
# Conditional Knowledge Card — KC-*

Use for conditional understanding, not an operating instruction. Select meaningful fields; ordinary notes need no full schema. Explicit YAML is optional. Do not invent missing information to complete a template.

When structured draft output is requested, a minimal shape is:

```yaml
artifact_id: KC-<local-id>
artifact_class: CONDITIONAL_KNOWLEDGE_CARD
version: "0.1"
asset_status: KNOWLEDGE_CANDIDATE
operational_authority_status: ADVISORY_ONLY
synthetic: UNKNOWN # Use true/false only when the source nature is established.
claims:
  - id: C1
    basis: PROPOSED
    statement: "The actual bounded proposition"
```

Visible banner: **CONDITIONAL KNOWLEDGE CARD — KNOWLEDGE CANDIDATE — NOT AN OPERATING PROCEDURE — NOT APPROVED FOR OPERATIONAL USE**.

Include the question/intended use; proposition; actual source locators/lineage; supporting, challenging or incomparable cases; conditions/exclusions; mechanisms and alternatives where material; unknowns and discriminating questions; safe/prohibited use; review coverage; revision triggers and related versions. A candidate may remain HOLD_FOR_EVIDENCE. No expert panel, owner, approved rule or safe-state parameter is supplied by this template.
