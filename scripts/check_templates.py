"""Check exported templates locally, without executing any workflow or printing parameter values."""

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SECRET_HEADER = re.compile(r"^(authorization|x-api-?key|x-subscription-token|api_key|client_secret)$", re.I)


def embedded(parameters):
    """Read embedded workflows as JSON only, including the Notion generator's literal."""
    raw = parameters.get("workflowJson", "")
    if isinstance(raw, str) and raw.lstrip().startswith("{"):
        yield json.loads(raw)
    code = parameters.get("jsCode", "")
    marker = "workflowTemplate: {"
    if marker in code:
        start = code.index(marker) + len(marker) - 1
        yield json.JSONDecoder().raw_decode(code[start:])[0]


def check_fields(value):
    if isinstance(value, list):
        for item in value:
            check_fields(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            literal = isinstance(item, str) and item and "{{" not in item and "REPLACE_ME_" not in item
            named_secret = key == "value" and SECRET_HEADER.fullmatch(str(value.get("name", "")))
            if literal and (key.lower() in {"password", "clientsecret", "apikey"} or named_secret):
                raise ValueError("review literal authentication field")
            check_fields(item)


def check(workflow):
    if workflow.get("id") or workflow.get("versionId"):
        raise ValueError("saved workflow or version ID")
    if workflow.get("active") is not False or workflow.get("pinData") or workflow.get("meta", {}).get("instanceId"):
        raise ValueError("active flag, pinned data or instance ID")
    nodes = workflow["nodes"]
    names = {node["name"] for node in nodes}
    if not nodes or len(nodes) != len(names):
        raise ValueError("missing nodes or duplicate node names")
    nested_count = 0
    for node in nodes:
        if node.get("webhookId"):
            raise ValueError("exported webhook ID")
        for reference in node.get("credentials", {}).values():
            if not isinstance(reference, dict) or reference.get("id") is not None:
                raise ValueError("bound credential")
            if not re.fullmatch(r".+ account(?: [1-9][0-9]*)?", reference.get("name", "")):
                raise ValueError("expected a service account label")
        parameters = node["parameters"]
        check_fields(parameters)
        for template in embedded(parameters):
            nested_count += 1 + check(template)
    for source, connections in workflow["connections"].items():
        if source not in names:
            raise ValueError("unknown connection source")
        for ports in connections.values():
            for targets in ports:
                for target in targets or []:
                    if target["node"] not in names:
                        raise ValueError("unknown connection target")
    return nested_count


def main():
    files = sorted(ROOT.glob("*/*.json"))
    if not files:
        sys.exit("No templates found")
    failed = nested = 0
    for path in files:
        try:
            nested += check(json.loads(path.read_text(encoding="utf-8")))
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            reason = str(error) if type(error) is ValueError else type(error).__name__
            print(f"{path.relative_to(ROOT)} — {reason}")
            failed += 1
    print(f"{len(files)} templates, {nested} embedded workflows, {failed} failures")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
