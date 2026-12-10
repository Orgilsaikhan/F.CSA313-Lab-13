"""Additional tests that target the surviving mutants: error messages and the lab upper bound."""

import pytest

import calc


def _message(excinfo):
    return str(excinfo.value)


# ---------- error messages (exact match, not re.search) ----------

@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 1000])
def test_letter_grade_error_message_exact(score):
    with pytest.raises(ValueError) as excinfo:
        calc.letter_grade(score)
    assert _message(excinfo) == f"Оноо 0-100 хооронд байх ёстой: {score}"


def test_gpa_empty_error_message_exact():
    with pytest.raises(ValueError) as excinfo:
        calc.gpa([])
    assert _message(excinfo) == "Дүнгүй голч бодох боломжгүй"


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 10),
        (4.01, 10),
        (3.5, -1),
    ],
)
def test_scholarship_error_message_exact(gpa_val, credits):
    with pytest.raises(ValueError) as excinfo:
        calc.scholarship(gpa_val, credits, False)
    assert _message(excinfo) == "Буруу оролт"


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ((-1, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((11, 0, 0, 0, 0), "Ирц 0-10 хооронд"),
        ((0, -1, 0, 0, 0), "Лаб 0-40 хооронд"),
        ((0, 51, 0, 0, 0), "Лаб 0-40 хооронд"),
        ((0, 0, -1, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 11, 0, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, -1, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 11, 0), "Сорил 0-10 хооронд"),
        ((0, 0, 0, 0, -1), "Шалгалт 0-30 хооронд"),
        ((0, 0, 0, 0, 31), "Шалгалт 0-30 хооронд"),
    ],
)
def test_total_score_error_message_exact(args, message):
    with pytest.raises(ValueError) as excinfo:
        calc.total_score(*args)
    assert _message(excinfo) == message


# ---------- lab upper bound (kills the `lab > 51` mutant) ----------

@pytest.mark.parametrize("lab", [51, 51.5, 60])
def test_total_score_lab_above_51_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)
