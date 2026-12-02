"""Generate the synthetic config example of every declared document from config.schema.json.

Each value is the field's first synthetic `examples` entry, else its default; optional groups are
included so every field is shown. Never reads a companion.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _value(schema, node):
    while isinstance(node, dict) and "$ref" in node:
        target = schema
        for part in node["$ref"][2:].split("/"):
            target = target[part]
        node = dict(target, **{k: v for k, v in node.items() if k != "$ref"})
    if node.get("examples"):
        return node["examples"][0]
    if "default" in node:
        return node["default"]
    if node.get("type") == "object" and "properties" in node:
        return {k: _value(schema, sub) for k, sub in node["properties"].items()}
    raise ValueError("a config field has neither an example nor a default")


def build() -> dict[str, bytes]:
    schema = json.loads((ROOT / "config.schema.json").read_text(encoding="utf-8"))
    rows = {a["artifact_id"]: a["path_pattern"]
            for a in json.loads((ROOT / "storage.contract.json").read_text(encoding="utf-8"))["artifacts"]}
    out = {}
    for doc, spec in schema["x-config"]["documents"].items():
        name = rows[spec["artifact"]].rsplit("/", 1)[-1] + ".example"
        out[name] = (json.dumps(_value(schema, schema["properties"][doc]), indent=2) + "\n").encode("utf-8")
    return out
