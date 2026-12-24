# Author: Mashhood Ali
"""QA suite: spec examples, precedence chain, invalid-input matrix.
Bug-report discipline: every failure names input, expected, actual."""
import pytest
from semver import Version
P = Version.parse
def test_spec_precedence_chain():
    chain = ["1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta",
             "1.0.0-beta.2", "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0"]
    versions = [P(v) for v in chain]
    assert versions == sorted(reversed(versions)), \
        f"expected {chain}, got {[str(v) for v in sorted(reversed(versions))]}"
@pytest.mark.parametrize("bad", ["", "1", "1.2", "01.2.3", "1.02.3", "v1.2.3",
                                 "1.2.3-", "1.2.3-alpha..1", "1.2.3-01", "1.2.x"])
def test_invalid_rejected(bad):
    with pytest.raises(ValueError):
        P(bad)
def test_build_metadata_ignored_in_precedence():
    assert P("1.0.0+build.1") == P("1.0.0+build.2")
    assert hash(P("1.0.0+a")) == hash(P("1.0.0+b"))
def test_numeric_vs_alphanumeric_prerelease():
    assert P("1.0.0-1") < P("1.0.0-alpha")
    assert P("1.0.0-alpha.2") < P("1.0.0-alpha.10")  # numeric, not lexical
def test_core_ordering():
    assert P("2.1.1") > P("2.1.0") > P("2.0.9") > P("1.99.99")
