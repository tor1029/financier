from Unit_Tests import hello

def test_default():
    assert hello() == "hello, world"

def test_argument():
    assert hello("Tor") == "hello, Tor"