# Testing/QA Days 46-50

Daily engineering programs by **Mashhood Ali**. One real, tested program per day, industrial patterns, no toy examples.

## Programs

| Day | Program | What it does |
|---|---|---|
| 46 | [SemVer QA Suite](day-46-semver-tests/) | Spec precedence chain, invalid-input matrix and build-metadata rules tested with pytest; failures name input, expected and actual. |
| 48 | [API Contract Test Harness](day-48-contract-harness/) | Dependency-free JSON contract validation: types, enums, ranges, patterns, nested arrays, strict unknown-field rejection, path-named failures. |

## Day 46 design notes

Spec precedence chain, invalid-input matrix and build-metadata rules tested with pytest; failures name input, expected and actual.

**Verified run:**

```text
..............                                                           [100%]
14 passed in 0.03s
```

![Day 46 actual test output](docs/screenshots/day-46-output.svg)

Run it:

```bash
cd day-46-semver-tests
pytest -q
```

## Day 48: API Contract Test Harness

[`day-48-contract-harness/`](day-48-contract-harness/) - validates a recorded
API response against a contract with zero third-party dependencies, so it
runs in any CI image. Failures name the exact path, expected and actual
(`$.items[0].qty: expected integer, got True`); unknown fields are rejected
in strict mode because silent additions are how consumers break, and a
boolean never passes as an integer.

![Day 48 actual test output](docs/screenshots/day-48-output.svg)

```bash
cd day-48-contract-harness
python3 -m unittest -v
```
