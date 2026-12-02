"""Schema 0 -> 1: rewrite DATA-relative references to the moved data/data/eval tree.

The retention register (data/retention.json) names paths relative to the companion's data
directory. The 0 -> 1 data move turns data/data/eval/... into data/eval/..., so a register entry
reading "data/eval/..." becomes "eval/...". Fee-source captures moved from the companion root are
outside data/, so no DATA-relative reference can name them. Strings are rewritten wherever they
occur in protected_paths and retirements; nothing else changes.
"""

REGISTER = "data/retention.json"
OLD, NEW = "data/eval/", "eval/"


def _rewrite(value):
    if isinstance(value, str):
        return NEW + value[len(OLD):] if value.startswith(OLD) else value
    if isinstance(value, list):
        return [_rewrite(v) for v in value]
    if isinstance(value, dict):
        return {k: _rewrite(v) for k, v in value.items()}
    return value


def migrate(tree, ctx):
    register = tree.get(REGISTER)
    if isinstance(register, dict):
        register = dict(register)
        for key in ("protected_paths", "retirements"):
            if key in register:
                register[key] = _rewrite(register[key])
        tree = dict(tree, **{REGISTER: register})
    return tree
