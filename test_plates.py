from plates import is_valid

def test_bstart():
    assert is_valid("ab") == True
    assert is_valid("a1") == False
    assert is_valid("1b") == False

def test_length():
    for i in range(5):
        assert is_valid("a" * (i + 2)) == True
    assert is_valid("a") == False
    assert is_valid("a" * 7) == False

def test_numbers():
    assert is_valid("Ab01") == False
    assert is_valid("Ab10c") == False
    assert is_valid("Ab10c2") == False
    assert is_valid("Ab10") == True

def test_punctuation():
    assert is_valid("Aa.") == False
    assert is_valid("Ab") == True
