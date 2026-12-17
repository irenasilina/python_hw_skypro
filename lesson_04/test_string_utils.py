import pytest
from string_utils import StringUtils

string_utils_t = StringUtils()

# capitalize


@pytest.mark.positive_tests
@pytest.mark.parametrize('text, processed_text', [
    ('hello', 'Hello'),
    ('i like icecream', 'I like icecream'),
])
def test_capitalize_positive(text, processed_text):
    assert string_utils_t.capitalize(text) == processed_text


@pytest.mark.negative_tests
@pytest.mark.parametrize('text, processed_text', [
    ('', ''),
    (' hello', ' hello'),
    ('1 like', '1 like'),
    ('.', '.')
])
def test_capitalize_negative(text, processed_text):
    assert string_utils_t.capitalize(text) == processed_text


# trim
@pytest.mark.positive_tests
@pytest.mark.parametrize('text, processed_text', [
    (' laptop', 'laptop'),
    ('   December', 'December'),
    (' 123', '123'),
    (' , though', ', though')
])
def test_trim_positive(text, processed_text):
    assert string_utils_t.trim(text) == processed_text


@pytest.mark.negative_tests
@pytest.mark.parametrize('text, processed_text', [
    ('Hello', 'Hello'),
    ('laptop', 'laptop'),
    ('123', '123'),
    ('.month', '.month')
])
def test_trim_negative(text, processed_text):
    assert string_utils_t.trim(text) == processed_text


# contains
@pytest.mark.positive_tests
@pytest.mark.parametrize('text, symbol', [
    ('December', 'D'),
    ('December', 'e'),
    ('123', '1'),
    ('12.3', '.'),
    ('12 3', ' '),
    ('February', 'ebr'),
])
def test_contains_positive(text, symbol):
    assert string_utils_t.contains(text, symbol) is True


@pytest.mark.negative_tests
@pytest.mark.parametrize('text, symbol', [
    ('September', 's'),
    ('November', 'E'),
    ('October', 'y'),
    ('February', 'feb'),
    ('123', '8'),
    ('456', '.'),
    ('789', ' '),
    ('December', ''),
    ('', 'f')
])
def test_contains_negative(text, symbol):
    assert string_utils_t.contains(text, symbol) is False


# delete_symbol
@pytest.mark.positive_tests
@pytest.mark.parametrize('text, symbol, result', [
    ('December', 'D', 'ecember'),
    ('November', 'e', 'Novmbr'),
    ('October', 'o', 'Octber'),
    ('Mama', 'M', 'ama'),
    ('August', 'Aug', 'ust'),
    ('October, 2026', ',', 'October 2026'),
    ('May, 2026', ' ', 'May,2026'),
    ('June, 2027', '2027', 'June, '),
])
def test_delete_symbol_positive(text, symbol, result):
    assert string_utils_t.delete_symbol(text, symbol) == result


@pytest.mark.negative_tests
@pytest.mark.parametrize('text, symbol', [
    ('December', 'y'),
    ('November', ''),
    ('', 'o'),
    ('Mama', '.'),
    ('2026', ' '),
    ('May, 2026', 'ma')
])
def test_delete_symbol_negative(text, symbol):
    res = string_utils_t.delete_symbol(text, symbol)
    assert res == text
