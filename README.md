# Testing/QA Days 46-50

Daily engineering programs by **Mashhood Ali**. One real, tested program per day, industrial patterns, no toy examples.

## Programs

| Day | Program | What it does |
|---|---|---|
| 46 | [SemVer QA Suite](day-46-semver-tests/) | Spec precedence chain, invalid-input matrix and build-metadata rules tested with pytest; failures name input, expected and actual. |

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
