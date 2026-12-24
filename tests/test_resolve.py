import pytest
from resolve import Resolver

R = Resolver(
    slug_to_sc={"non-text-content": "1.1.1", "name-role-value": "4.1.2", "keyboard": "2.1.1"},
    known_terms={"dfn-keyboard-interface", "dfn-labels", "dfn-assistive-technologies"},
    known_techs={"H37", "G94", "F65", "ARIA9"},
    guideline_ids={"keyboard-accessible"},
    term_aliases={"labels": "dfn-labels"},
    aria_names={"role:button", "role:dialog", "attr:aria-pressed"},
)

# (href as written in a real source, anchor text, expected)
CASES = [
    # WCAG glossary
    ("#dfn-keyboard-interface", None, ("term", "dfn-keyboard-interface")),
    ("https://www.w3.org/TR/WCAG22/#dfn-keyboard-interface", None, ("term", "dfn-keyboard-interface")),
    ("#dfn-label", None, ("term", "dfn-labels")),                          # alias written in the wild
    ("", "labels", ("term", "dfn-labels")),                                # href-less <a>term</a>
    # success criteria and Understanding
    ("https://www.w3.org/TR/WCAG22/#non-text-content", None, ("sc", "1.1.1")),
    ("../../Understanding/name-role-value", None, ("understanding", "name-role-value")),
    ("/WAI/WCAG22/Understanding/keyboard", None, ("understanding", "keyboard")),
    ("../../understanding/20/keyboard.html", None, ("understanding", "keyboard")),
    ("keyboard-accessible", None, ("document", "spec:guideline:keyboard-accessible")),
    ("conformance", None, ("document", "understanding:conformance")),
    # techniques
    ("../html/H37", None, ("technique", "H37")),
    ("../failures/F65", None, ("technique", "F65")),
    ("/WAI/WCAG22/Techniques/general/G94", None, ("technique", "G94")),
    ("{{ techniquesUrl }}aria/ARIA9", None, ("technique", "ARIA9")),
    ("../general/G999", None, ("unresolved", None)),
    # ACT
    ("https://www.w3.org/WAI/standards-guidelines/act/rules/image-accessible-name-23a2a8/", None, ("act", "23a2a8")),
    ("image-accessible-name-23a2a8.md", None, ("act", "23a2a8")),
    # ARIA
    ("https://www.w3.org/TR/wai-aria-1.2/#button", None, ("aria", "role:button")),
    ("https://www.w3.org/TR/wai-aria-1.3/#aria-pressed", None, ("aria", "attr:aria-pressed")),
    ("https://www.w3.org/TR/wai-aria-1.3/#dfn-widget", None, ("aria", "aria:dfn-widget")),
    ("https://www.w3.org/TR/wai-aria-1.3/#global_states", None, ("document", "aria-spec:#global_states")),
    # APG pages
    ("https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/", None, ("document", "apg:pattern:dialog-modal")),
    ("https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/", None,
     ("document", "apg:example:dialog-modal/dialog")),
    ("https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/#kbd_roving_tabindex", None,
     ("document", "apg:practice:keyboard-interface")),
    # same page, external, assets
    ("#procedure", None, ("document", "#procedure")),
    ("#", None, ("document", "#")),
    ("https://developer.mozilla.org/en-US/docs/Web/HTML", None, ("external", None)),
    ("../../working-examples/alt-attribute/", None, ("external", None)),
    ("img/example.png", None, ("external", None)),
]


@pytest.mark.parametrize("href,anchor,expected", CASES)
def test_resolve(href, anchor, expected):
    assert R.resolve(href, None, anchor) == expected
