# SPDX-License-Identifier: AGPL-3.0-only
"""Read-only shape check for explicitly structured advisory drafts, not approval."""
import argparse
import hashlib
import json
from pathlib import Path
import re

import yaml

BASES = {"SOURCE_REPORTED", "COMPUTED", "INFERRED", "HYPOTHETICAL", "PROPOSED", "UNKNOWN"}
CLASSES = {
    "CONDITIONAL_KNOWLEDGE_CARD": ("KC-", "NOT AN OPERATING PROCEDURE"),
    "PROCEDURAL_KNOWLEDGE_GUIDE": ("PROC-", "PROCEDURAL DRAFT"),
}


class UniqueKeyLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=True)
        if not isinstance(key, (str, int, float, bool, type(None))) or key in result:
            raise yaml.constructor.ConstructorError(None, None, "Duplicate/unsupported metadata key", key_node.start_mark)
        result[key] = loader.construct_object(value_node, deep=True)
    return result


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def check(path: Path) -> dict:
    data = path.read_bytes()
    text = data.decode("utf-8")
    failures = []
    match = re.match(r"^---\n(.*?)\n---\s*\n(.*)$", text.replace("\r\n", "\n"), re.S)
    metadata = yaml.load(match.group(1), Loader=UniqueKeyLoader) if match else None
    body = match.group(2) if match else ""
    if not isinstance(metadata, dict):
        failures.append("Expected structured draft frontmatter; ordinary prose is outside this check's profile")
    else:
        kind = metadata.get("artifact_class")
        contract = CLASSES.get(kind) if isinstance(kind, str) else None
        if not contract:
            failures.append("Unsupported draft artifact class")
        else:
            prefix, banner = contract
            identity = metadata.get("artifact_id")
            if not isinstance(identity, str) or not re.fullmatch(re.escape(prefix)+r"[A-Za-z0-9][A-Za-z0-9_-]*", identity):
                failures.append("Artifact identity does not match its class")
            if banner not in body.upper():
                failures.append("Missing class-specific visible draft banner")
        if not isinstance(metadata.get("version"), str) or not metadata["version"].strip():
            failures.append("Version must be a nonempty string")
        authority = metadata.get("operational_authority_status")
        if not isinstance(authority, str) or authority not in {"ADVISORY_ONLY", "NOT_APPROVED_FOR_OPERATIONAL_USE"}:
            failures.append("This checker covers advisory drafts only, not approved authoritative artifacts")
        if "NOT APPROVED FOR OPERATIONAL USE" not in body.upper():
            failures.append("Missing visible operational-use boundary")
        claims = metadata.get("claims")
        if not isinstance(claims, list) or not claims:
            failures.append("Structured profile requires actual per-claim annotations")
        else:
            ids = set()
            for claim in claims:
                if not isinstance(claim, dict):
                    failures.append("Claim annotation must be a mapping")
                    continue
                identity = claim.get("id")
                if not isinstance(identity, str) or not identity or identity in ids:
                    failures.append("Claim IDs must be nonempty and unique")
                else:
                    ids.add(identity)
                if not isinstance(claim.get("basis"), str) or claim["basis"] not in BASES:
                    failures.append("Claim basis cannot be review, lifecycle or authority status")
                if not isinstance(claim.get("statement"), str) or not claim["statement"].strip():
                    failures.append("Claim needs its actual statement")
    return {"status": "FAIL" if failures else "PASS", "scope": "Structured advisory-draft shape only", "input_sha256": hashlib.sha256(data).hexdigest(), "approval_proven": False, "semantic_fidelity_verified": False, "failures": failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    args = parser.parse_args()
    try:
        result = check(args.artifact)
    except (OSError, UnicodeError, yaml.YAMLError) as error:
        result = {"status": "FAIL", "scope": "Structured advisory-draft shape only", "error": str(error)}
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
