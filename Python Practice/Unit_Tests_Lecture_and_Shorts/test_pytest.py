from Unit_Tests_Lecture_and_Shorts.Unit_Test_Short_pytest import convert
import pytest

def test_conversion():
    assert convert(1) == 149597870700
    assert convert(50) == 7479893535000

def test_error():
    with pytest.raises(TypeError):
        convert("1")


def test_float_conversion():
    assert convert(0.001) == pytest.approx(149597870.691, abs=0.01)