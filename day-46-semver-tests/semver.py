# Author: Mashhood Ali
"""Semantic Versioning 2.0.0 parser/comparator, the system under test."""
from __future__ import annotations
import re
from dataclasses import dataclass
from functools import total_ordering
_PATTERN = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$")

@total_ordering
@dataclass(frozen=True)
class Version:
    major: int; minor: int; patch: int
    prerelease: tuple[str, ...] = ()
    build: str = ""
    @classmethod
    def parse(cls, text: str) -> "Version":
        m = _PATTERN.match(text.strip())
        if not m: raise ValueError(f"invalid semver: {text!r}")
        pre = tuple(m.group(4).split(".")) if m.group(4) else ()
        return cls(int(m.group(1)), int(m.group(2)), int(m.group(3)), pre, m.group(5) or "")
    def __lt__(self, other: "Version") -> bool:
        core = (self.major, self.minor, self.patch)
        ocore = (other.major, other.minor, other.patch)
        if core != ocore: return core < ocore
        if not self.prerelease and not other.prerelease: return False
        if not self.prerelease: return False   # release > prerelease
        if not other.prerelease: return True
        for a, b in zip(self.prerelease, other.prerelease):
            if a == b: continue
            if a.isdigit() and b.isdigit(): return int(a) < int(b)
            if a.isdigit(): return True        # numeric < alphanumeric
            if b.isdigit(): return False
            return a < b
        return len(self.prerelease) < len(other.prerelease)
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Version): return NotImplemented
        return (self.major, self.minor, self.patch, self.prerelease) == \
               (other.major, other.minor, other.patch, other.prerelease)
    def __hash__(self) -> int:
        return hash((self.major, self.minor, self.patch, self.prerelease))
