from data_parser.parser import parse_key_value, slugify

def test_slugify():
    assert slugify("Hello World!") == "hello-world"
    assert slugify("Data & Analysis 2026") == "data-analysis-2026"

def test_parse_key_value_simple():
    res = parse_key_value("foo=bar, num=123")
    assert res == {"foo": "bar", "num": "123"}

def test_parse_key_value_with_commas_in_quotes():
    # This test currently FAILS due to the bug in parser.py!
    raw = 'user=alice, tags="python, machine-learning", city="New York"'
    res = parse_key_value(raw)
    assert res == {
        "user": "alice",
        "tags": "python, machine-learning",
        "city": "New York"
    }
