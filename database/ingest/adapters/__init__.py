"""
Source adapters. Each exposes `documents(ctx) -> Iterable[Doc]`.

ctx is an ingest.Context: paths to the cached sources, the spine lookups,
and the pinned SHAs.
"""
from .common import Doc, Section, Relation, TestCase  # noqa: F401
