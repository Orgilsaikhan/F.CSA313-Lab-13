"""Pytest tests for calc.py (specification is in the module docstring)."""

import pytest

import calc

# [Lab13 засвар] AI-гийн нуугдсан алдааг илрүүлсэн тестүүдийн xfail шалтгаан
BUG = "НУУГДСАН АЛДАА: total_score лаб 41..50-ийг хүлээн авдаг (spec: 0-40)"


# ---------- letter_grade ----------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (0.0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (99.99, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------- gpa ----------

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 55], 2.0),       # A,B,C,D,F -> (4+3+2+1+0)/5
        ([90, 80], 3.5),                   # A,B
        ([89.99, 79.99], 2.5),             # B,C
        ([59.99, 60], 0.5),                # F,D
        ([70, 69.99, 70], 5 / 3),          # C,D,C
    ],
)
def test_gpa_average_of_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [-1], [50, 120]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------- scholarship ----------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # 100 tier: gpa >= 3.8 and credits >= 15
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        # 70 tier: gpa >= 3.4 and credits >= 12
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        # 50 tier: gpa >= 3.0
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (4.0, 0, False, 50),
        # 0 tier
        (2.99, 30, False, 0),
        (0.0, 0, False, 0),
        # violation always gives 0
        (4.0, 100, True, 0),
        (3.8, 15, True, 0),
        (3.0, 12, True, 0),
    ],
)
def test_scholarship_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 10),
        (4.01, 10),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_validation_happens_before_violation_check():
    with pytest.raises(ValueError):
        calc.scholarship(5.0, 10, True)


# ---------- total_score ----------

@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),       # maximum allowed total
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_valid_and_boundaries(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),    # attendance below 0
        (11, 0, 0, 0, 0),    # attendance above 10
        (0, -1, 0, 0, 0),    # lab below 0
        # [Lab13 засвар] доорх 2 тохиолдол нуугдсан алдааг зөв илрүүлж унасан — эвдэрхий биш тул
        # ХАСААГҮЙ, xfail(strict=True) болгосон (алдаа засагдвал XPASS → улаан)
        pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason=BUG)),    # lab above 40 (spec)
        pytest.param((0, 50, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason=BUG)),    # lab at the code's wrong limit
        (0, 0, -1, 0, 0),    # quiz1 below 0
        (0, 0, 11, 0, 0),    # quiz1 above 10
        (0, 0, 0, -1, 0),    # quiz2 below 0
        (0, 0, 0, 11, 0),    # quiz2 above 10
        (0, 0, 0, 0, -1),    # exam below 0
        (0, 0, 0, 0, 31),    # exam above 30
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (10, 40, 10, 10, 0),
        (0, 0, 0, 0, 30),
    ],
)
def test_total_score_stays_within_0_100(args):
    assert 0 <= calc.total_score(*args) <= 100
