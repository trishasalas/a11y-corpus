from render import render, guess_lang


def spans_hold(r):
    return all(r.text[L.char_start:L.char_end] == L.anchor_text for L in r.links)


def test_links_render_as_anchor_text_with_spans():
    r = render('<p>Use a <a href="#dfn-keyboard-interface" title="interface used by software">'
               'keyboard interface</a> for <a href="../general/G94">G94</a>.</p>')
    assert r.text == "Use a keyboard interface for G94."
    assert [L.anchor_text for L in r.links] == ["keyboard interface", "G94"]
    assert r.links[0].gloss == "interface used by software"
    assert spans_hold(r)


def test_span_invariant_inside_lists_and_tables():
    r = render('<ul><li>One <a href="a">alpha</a></li><li><a href="b">beta</a> two</li></ul>'
               '<table><tr><th>K</th><td><a href="c">gamma</a></td></tr></table>')
    assert len(r.links) == 3
    assert spans_hold(r)
    assert "- One alpha" in r.text


def test_code_is_fenced_with_its_language():
    r = render('<pre><code class="language-html">&lt;img alt=""&gt;</code></pre>')
    assert r.text == '```html\n<img alt="">\n```'


def test_unlabelled_code_gets_an_inferred_language():
    r = render("<pre>&lt;button&gt;Save&lt;/button&gt;</pre>")
    assert r.text.startswith("```html\n")


def test_inline_code_in_backticks():
    assert render("<p>Set <code>aria-pressed</code>.</p>").text == "Set `aria-pressed`."


def test_ordered_lists_are_numbered():
    assert render("<ol><li>a</li><li>b</li></ol>").text == "1. a\n2. b"


def test_guess_lang():
    assert guess_lang('<div role="dialog">') == "html"
    assert guess_lang("a:focus { outline: 2px solid; }") == "css"
    assert guess_lang("var x = document.getElementById('a');") == "javascript"
    assert guess_lang("import flash.accessibility.*;") == "actionscript"
    assert guess_lang("M u s e u m") == "text"
