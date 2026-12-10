# tests_ai1/test_calc_ai1_iter1.py
import pytest

from calc import letter_grade, gpa, scholarship, total_score


def msg(excinfo):
    return str(excinfo.value)


# ---- letter_grade: exact message (kills None / XX / lower / UPPER variants) ----
@pytest.mark.parametrize(
    "score, expected",
    [
        (101, "Оноо 0-100 хооронд байх ёстой: 101"),
        (-1, "Оноо 0-100 хооронд байх ёстой: -1"),
        (100.5, "Оноо 0-100 хооронд байх ёстой: 100.5"),
    ],
)
def test_letter_grade_error_message_exact(score, expected):
    with pytest.raises(ValueError) as e:
        letter_grade(score)
    assert msg(e) == expected


# ---- gpa ----
def test_gpa_empty_message_exact():
    with pytest.raises(ValueError) as e:
        gpa([])
    assert msg(e) == "Дүнгүй голч бодох боломжгүй"


def test_gpa_invalid_score_propagates_letter_grade_message():
    with pytest.raises(ValueError) as e:
        gpa([90, 150])
    assert msg(e) == "Оноо 0-100 хооронд байх ёстой: 150"


# ---- scholarship: every invalid branch gives the exact message ----
@pytest.mark.parametrize(
    "g, c, v",
    [(-0.1, 10, False), (4.1, 10, False), (3.0, -1, False), (4.1, 10, True)],
)
def test_scholarship_error_message_exact(g, c, v):
    with pytest.raises(ValueError) as e:
        scholarship(g, c, v)
    assert msg(e) == "Буруу оролт"


# ---- total_score: exact message per field ----
@pytest.mark.parametrize(
    "args, expected",
    [
        ((-1, 20, 5, 5, 15), "Ирц 0-10 хооронд"),
        ((11, 20, 5, 5, 15), "Ирц 0-10 хооронд"),
        ((5, -1, 5, 5, 15), "Лаб 0-40 хооронд"),
        ((5, 51, 5, 5, 15), "Лаб 0-40 хооронд"),
        ((5, 20, -1, 5, 15), "Сорил 0-10 хооронд"),
        ((5, 20, 11, 5, 15), "Сорил 0-10 хооронд"),
        ((5, 20, 5, -1, 15), "Сорил 0-10 хооронд"),
        ((5, 20, 5, 11, 15), "Сорил 0-10 хооронд"),
        ((5, 20, 5, 5, -1), "Шалгалт 0-30 хооронд"),
        ((5, 20, 5, 5, 31), "Шалгалт 0-30 хооронд"),
    ],
)
def test_total_score_error_message_exact(args, expected):
    with pytest.raises(ValueError) as e:
        total_score(*args)
    assert msg(e) == expected


# ---- kills `lab > 50` -> `lab > 51` (passes on current code, and on a fixed one) ----
@pytest.mark.parametrize("lab", [51, 51.5, 52, 100])
def test_total_score_lab_well_above_max_raises(lab):
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)


# ---- the first failing check wins (order of validation) ----
def test_total_score_first_invalid_field_reported():
    with pytest.raises(ValueError) as e:
        total_score(11, 51, 11, 11, 31)
    assert msg(e) == "Ирц 0-10 хооронд"
