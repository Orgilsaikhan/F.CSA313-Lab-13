# tests_ai1/test_calc_ai1.py
import pytest

from calc import letter_grade, gpa, scholarship, total_score

# [Lab13 засвар] AI-гийн нуугдсан алдааг илрүүлсэн тестүүдийн xfail шалтгаан
BUG = "НУУГДСАН АЛДАА: total_score лаб 41..50-ийг хүлээн авдаг (spec: 0-40)"


# ---------------- letter_grade ----------------
@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"), (0.0, "F"), (59, "F"), (59.99, "F"),
        (60, "D"), (65, "D"), (69.99, "D"),
        (70, "C"), (75, "C"), (79.99, "C"),
        (80, "B"), (85, "B"), (89.99, "B"),
        (90, "A"), (95, "A"), (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------- gpa ----------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 59.99], 2.0),
        ([90, 89.99], 3.5),
        ([100, 100, 100], 4.0),
        ([0, 0], 0.0),
    ],
)
def test_gpa_values(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("empty", [[], ()])
def test_gpa_empty_raises(empty):
    with pytest.raises(ValueError):
        gpa(empty)


@pytest.mark.parametrize("bad", [[-1], [101], [90, 120], [50, -5]])
def test_gpa_invalid_score_raises(bad):
    with pytest.raises(ValueError):
        gpa(bad)


# ---------------- scholarship ----------------
@pytest.mark.parametrize(
    "g, c, v, expected",
    [
        # 100% tier boundaries
        (3.8, 15, False, 100),
        (4.0, 30, False, 100),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        # 70% tier boundaries
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.8, 11, False, 50),
        # 50% tier boundaries
        (3.0, 0, False, 50),
        (3.0, 20, False, 50),
        (2.99, 20, False, 0),
        # none
        (0, 0, False, 0),
        (2.0, 18, False, 0),
        # violation always 0
        (4.0, 30, True, 0),
        (3.4, 12, True, 0),
        (3.0, 0, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_tiers(g, c, v, expected):
    assert scholarship(g, c, v) == expected


@pytest.mark.parametrize("g, c", [(-0.01, 10), (4.01, 10), (-1, 0), (5, 20), (3.0, -1), (3.0, -0.5)])
@pytest.mark.parametrize("v", [False, True])
def test_scholarship_invalid_input_raises(g, c, v):
    with pytest.raises(ValueError):
        scholarship(g, c, v)


# ---------------- total_score ----------------
def test_total_score_typical():
    assert total_score(8, 30, 7, 6, 20) == 71


def test_total_score_all_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (0, 40, 0, 0, 30),
        (10, 0, 10, 10, 0),
        (5, 20, 5, 5, 15),
    ],
)
def test_total_score_always_within_0_100(args):
    assert 0 <= total_score(*args) <= 100


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (9, 39, 9, 9, 29),
        (0, 0, 0, 0, 0),
        (1, 0, 0, 0, 0),
        (0, 1, 0, 0, 0),
        (0, 0, 1, 0, 0),
        (0, 0, 0, 1, 0),
        (0, 0, 0, 0, 1),
    ],
)
def test_total_score_valid_boundaries_accepted(args):
    assert total_score(*args) == sum(args)


@pytest.mark.parametrize(
    "args",
    [
        # attendance 0-10
        (-1, 20, 5, 5, 15), (11, 20, 5, 5, 15), (10.01, 20, 5, 5, 15),
        # lab 0-40 (just above the max, and well above)
        # [Lab13 засвар] 3 тохиолдол нуугдсан алдааг (lab > 50) зөв илрүүлж унасан —
        # эвдэрхий биш тул ХАСААГҮЙ, xfail(strict=True) болгосон (алдаа засагдвал XPASS → улаан)
        (5, -1, 5, 5, 15),
        pytest.param((5, 40.01, 5, 5, 15), marks=pytest.mark.xfail(strict=True, reason=BUG)),
        pytest.param((5, 41, 5, 5, 15), marks=pytest.mark.xfail(strict=True, reason=BUG)),
        pytest.param((5, 50, 5, 5, 15), marks=pytest.mark.xfail(strict=True, reason=BUG)),
        # quiz1
        (5, 20, -1, 5, 15), (5, 20, 11, 5, 15),
        # quiz2
        (5, 20, 5, -1, 15), (5, 20, 5, 11, 15),
        # exam 0-30
        (5, 20, 5, 5, -1), (5, 20, 5, 5, 31), (5, 20, 5, 5, 30.01),
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.xfail(strict=True, reason=BUG)  # [Lab13 засвар] нуугдсан алдааг зөв илрүүлсэн
def test_total_score_lab_over_40_never_exceeds_100():
    # If lab accepted 50, a max-everything input would give 110 (> 100).
    with pytest.raises(ValueError):
        total_score(10, 50, 10, 10, 30)
