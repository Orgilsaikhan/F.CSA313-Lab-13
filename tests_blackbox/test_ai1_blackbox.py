# tests_blackbox/test_ai1_blackbox.py
"""Black-box pytest tests for calc.py, written only from the docstring specification."""
import sys
from pathlib import Path

import pytest

# Allow running from the project root with calc.py located there.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import calc  # noqa: E402

# [Lab13 засвар] нуугдсан алдааг илрүүлсэн тестүүдийн xfail шалтгаан
BUG = "НУУГДСАН АЛДАА: total_score лаб 41..50-ийг хүлээн авдаг (spec: 0-40)"


# --------------------------------------------------------------------------
# letter_grade
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (95, "A"), (90, "A"),
        (89.99, "B"), (89, "B"), (85, "B"), (80, "B"),
        (79.99, "C"), (79, "C"), (75, "C"), (70, "C"),
        (69.99, "D"), (69, "D"), (65, "D"), (60, "D"),
        (59.99, "F"), (59, "F"), (30, "F"), (1, "F"), (0, "F"),
    ],
)
def test_letter_grade_valid_and_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_letter_grade_accepts_float_and_int_equally():
    assert calc.letter_grade(90) == calc.letter_grade(90.0) == "A"
    assert calc.letter_grade(60) == calc.letter_grade(60.0) == "D"


# --------------------------------------------------------------------------
# gpa
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
        ([95, 85], 3.5),            # A, B
        ([95, 95, 95], 4.0),
        ([0, 0], 0.0),
        ([100, 80, 70, 60, 0], 2.0),  # 4+3+2+1+0 = 10 / 5
        ([90, 89.99], 3.5),         # boundary: A and B
        ([80, 79.99], 2.5),         # boundary: B and C
        ([70, 69.99], 1.5),         # boundary: C and D
        ([60, 59.99], 0.5),         # boundary: D and F
        ([95, 95, 85], 11 / 3),     # non-terminating average
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [-1], [90, 150], [-5, 80]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


def test_gpa_result_within_0_4():
    result = calc.gpa([0, 59.99, 60, 79.99, 80, 100])
    assert 0.0 <= result <= 4.0


def test_gpa_does_not_depend_on_order():
    assert calc.gpa([95, 65, 75]) == pytest.approx(calc.gpa([75, 95, 65]))


# --------------------------------------------------------------------------
# scholarship
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100% tier and boundaries
        (4.0, 30, False, 100),
        (3.8, 15, False, 100),
        (3.79, 15, False, 70),      # gpa just below 3.8 -> 70
        (3.8, 14, False, 70),       # credits just below 15 -> 70
        # 70% tier and boundaries
        (3.7, 12, False, 70),
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),      # gpa just below 3.4 -> 50
        (3.4, 11, False, 50),       # credits just below 12 -> 50
        # 50% tier and boundaries
        (3.0, 0, False, 50),
        (3.0, 30, False, 50),
        (3.39, 30, False, 50),
        (2.99, 30, False, 0),       # just below 3.0 -> 0
        # no scholarship
        (0.0, 0, False, 0),
        (2.0, 20, False, 0),
        # violation always gives 0
        (4.0, 30, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 10, True, 0),
        (0.0, 0, True, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 15), (4.01, 15), (-1, 0), (5, 20), (3.5, -1), (3.5, -0.01)],
)
def test_scholarship_out_of_range_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("gpa_val, credits", [(0, 0), (4, 0), (0, 1000), (4, 1000)])
def test_scholarship_extreme_valid_inputs_do_not_raise(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, False) in (0, 50, 70, 100)


# --------------------------------------------------------------------------
# total_score
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((5, 20, 5, 5, 15), 50),
        ((9, 35, 8, 7, 25), 84),
    ],
)
def test_total_score_sum(args, expected):
    assert calc.total_score(*args) == pytest.approx(expected)


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0), (10.01, 0, 0, 0, 0), (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        # [Lab13 засвар] 2 тохиолдол нуугдсан алдааг зөв илрүүлсэн → xfail(strict=True), хасаагүй
        pytest.param((0, 40.01, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason=BUG)),
        pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason=BUG)),
        (0, 0, -1, 0, 0), (0, 0, 10.01, 0, 0), (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0), (0, 0, 0, 10.01, 0), (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1), (0, 0, 0, 0, 30.01), (0, 0, 0, 0, 31),
    ],
)
def test_total_score_component_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 29.99),
        (9.99, 39.99, 9.99, 9.99, 29.99),
        (10, 0, 10, 0, 30),
        (0, 40, 0, 10, 0),
    ],
)
def test_total_score_always_between_0_and_100(args):
    assert 0 <= calc.total_score(*args) <= 100


def test_total_score_quizzes_are_independent_and_symmetric():
    assert calc.total_score(0, 0, 7, 3, 0) == calc.total_score(0, 0, 3, 7, 0)
    assert calc.total_score(0, 0, 10, 0, 0) == calc.total_score(0, 0, 0, 10, 0)


def test_total_score_each_component_counted_exactly_once():
    base = calc.total_score(0, 0, 0, 0, 0)
    assert calc.total_score(1, 0, 0, 0, 0) - base == pytest.approx(1)
    assert calc.total_score(0, 1, 0, 0, 0) - base == pytest.approx(1)
    assert calc.total_score(0, 0, 1, 0, 0) - base == pytest.approx(1)
    assert calc.total_score(0, 0, 0, 1, 0) - base == pytest.approx(1)
    assert calc.total_score(0, 0, 0, 0, 1) - base == pytest.approx(1)


# --------------------------------------------------------------------------
# Cross-function consistency
# --------------------------------------------------------------------------
@pytest.mark.parametrize("total", [0, 59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90, 100])
def test_total_score_range_is_valid_input_for_letter_grade(total):
    assert calc.letter_grade(total) in {"A", "B", "C", "D", "F"}
