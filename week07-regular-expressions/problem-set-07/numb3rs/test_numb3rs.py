from numb3rs import validate

def test_validate_out_of_range():
    assert validate("266.266.266.266") == False

def test_validate_negative():
    assert validate("-1.-1.-1.-1") == False

def test_validate_correct():
    assert validate("1.1.1.1") == True

def test_validate_missing():
    assert validate("1.1.1") == False
    assert validate("") == False

def test_validate_too_much():
    assert validate("1.1.1.1.1.1") == False

def test_validate_edge_cases():
    assert validate("0.0.0.0") == True
    assert validate("255.255.255.255") == True

def test_validate_different():
    assert validate("222.111.100.100") == True
    assert validate("0.244.200.256") == False
    assert validate("000.001.002.003") == False
