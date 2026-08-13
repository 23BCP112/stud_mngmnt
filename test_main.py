from main import get_grade


def test_grade_a_plus():
    assert get_grade(95) == "A+"


def test_grade_a():
    assert get_grade(85) == "A"


def test_grade_b():
    assert get_grade(75) == "B"


def test_grade_c():
    assert get_grade(65) == "C"


def test_grade_d():
    assert get_grade(55) == "D"


def test_grade_f():
    assert get_grade(40) == "F"
