# Repository guidance

This is the canonical source for a new portable knowledge curation harness. For requested curation work read HARNESS.md; ordinary repository coding, translation and naming stay direct. No compulsory lifecycle or automatic memory.

Maintain canonical core/resources and generated host bindings separately. Do not read eval/rubric.md as runtime instruction or copy expected outcomes into packages. Use only actual tools and scoped source access. Knowledge/claim/review/authority statuses remain independent.

Checks: `python tools/validate.py` and `python -m unittest discover -s tests -v`. The structured advisory-draft checker is optional author-side tooling. Never claim mechanical PASS proves semantic fidelity or approval. Do not publish, install providers or update external sources during local checks.
