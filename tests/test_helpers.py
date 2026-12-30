from helpers import safe_float


def test_number_with_point():
    assert safe_float("72,5") == 72.5
    assert safe_float("72.5") == 72.5

def test_text_is_none():    
    assert safe_float("abc") is None    
    assert safe_float("") is None

def test_infinity_is_none():    
    assert safe_float("inf") is None


# your tests here
