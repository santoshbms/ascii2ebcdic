from ascii2ebcdic.encoder import encode_zoned, encode_comp3

def test_encode_zoned_trailing_positive():
    b = encode_zoned("123", 3, trailing=True)
    assert b[-1] & 0x0F == 0x0C

def test_encode_zoned_trailing_negative():
    b = encode_zoned("-123", 3, trailing=True)
    assert b[-1] & 0x0F == 0x0D

def test_encode_comp3_positive():
    b = encode_comp3("1234", 3)
    assert len(b) == 3

def test_encode_comp3_negative():
    b = encode_comp3("-1234", 3)
    assert len(b) == 3
