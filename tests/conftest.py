import os, sys
from dataclasses import dataclass, field

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INGEST = os.path.join(ROOT, "database", "ingest")
FIXTURES = os.path.join(ROOT, "tests", "fixtures", "sources")
sys.path.insert(0, INGEST)
sys.path.insert(0, os.path.join(ROOT, "database"))


@dataclass
class FakeContext:
    """The parts of load.Context the adapters read, pointed at tests/fixtures/sources."""
    slug_to_sc: dict = field(default_factory=lambda: {"non-text-content": "1.1.1"})
    known_scs: set = field(default_factory=lambda: {"1.1.1", "2.4.2", "4.1.2"})
    known_techs: set = field(default_factory=lambda: {"H37", "G94", "F65"})
    known_terms: set = field(default_factory=lambda: {"dfn-non-text-content"})
    obsolete_scs: set = field(default_factory=set)
    tech_doc_ids: set = field(default_factory=lambda: {"H37"})
    term_aliases: dict = field(default_factory=dict)
    aria_names: set = field(default_factory=lambda: {"role:button", "attr:aria-pressed"})
    sc_techniques: dict = field(default_factory=lambda: {
        "1.1.1": [("sufficient", "H37", "Using alt attributes on img elements", "html"),
                  ("failure", "F65", "Failure of Success Criterion 1.1.1 due to omitting the alt attribute", "failures")]})
    wcag_json: str = ""

    def source_dir(self, name):
        return os.path.join(FIXTURES, name)

    def sha(self, name):
        return "0" * 40


@pytest.fixture
def ctx():
    return FakeContext()
