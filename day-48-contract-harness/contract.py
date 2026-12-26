"""Tiny API contract harness: validate a recorded JSON response against a
contract, with failures that name the exact path, expected and actual.
No third-party deps, so it runs in any CI image. Supports types, required
fields, enums, numeric ranges, string patterns, arrays and nested objects;
unknown fields are rejected by default (strict) because silent additions
are how consumers break."""
import re

class ContractError(AssertionError):
    pass

_TYPES = {"string": str, "integer": int, "number": (int, float),
          "boolean": bool, "object": dict, "array": list, "null": type(None)}

def _fail(path, expected, actual):
    raise ContractError(f"{path}: expected {expected}, got {actual!r}")

def validate(value, schema, path="$", strict=True):
    t = schema.get("type")
    if t:
        py = _TYPES[t]
        # bool is a subclass of int: an integer field must not accept True.
        if t in ("integer", "number") and isinstance(value, bool):
            _fail(path, t, value)
        if not isinstance(value, py):
            _fail(path, t, value)
    if "enum" in schema and value not in schema["enum"]:
        _fail(path, f"one of {schema['enum']}", value)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            _fail(path, f">= {schema['minimum']}", value)
        if "maximum" in schema and value > schema["maximum"]:
            _fail(path, f"<= {schema['maximum']}", value)
    if isinstance(value, str):
        if "pattern" in schema and not re.fullmatch(schema["pattern"], value):
            _fail(path, f"match /{schema['pattern']}/", value)
        if "minLength" in schema and len(value) < schema["minLength"]:
            _fail(path, f"length >= {schema['minLength']}", value)
    if isinstance(value, dict):
        for field in schema.get("required", []):
            if field not in value:
                _fail(f"{path}.{field}", "present", "<missing>")
        props = schema.get("properties", {})
        for key, sub in props.items():
            if key in value:
                validate(value[key], sub, f"{path}.{key}", strict)
        if strict:
            for key in value:
                if key not in props:
                    _fail(f"{path}.{key}", "no unknown fields", value[key])
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            _fail(path, f"at least {schema['minItems']} items", len(value))
        if "items" in schema:
            for i, item in enumerate(value):
                validate(item, schema["items"], f"{path}[{i}]", strict)
    return True

def check_cases(cases):
    """cases: [(name, value, schema)] -> (passed, [failure strings])"""
    failures = []
    for name, value, schema in cases:
        try:
            validate(value, schema)
        except ContractError as e:
            failures.append(f"{name}: {e}")
    return len(cases) - len(failures), failures
