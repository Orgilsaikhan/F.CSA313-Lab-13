import itertools
import sys
from pathlib import Path

import pytest

# Project root (where calc.py lives) is one level above tests_blackbox/.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import calc  # noqa: E402

# [Lab13 засвар] нуугдсан алдааг илрүүлсэн тестүүдийн xfail шалтгаан
BUG = "НУУГДСАН АЛДАА: total_score лаб 41..50-ийг хүлээн авдаг (spec: 0-40)"


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (100.0, "A"),
        (95.5, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
        (0.0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "grades, expected",
    [
        (["A"], 4.0),
        (["B"], 3.0),
        (["C"], 2.0),
        (["D"], 1.0),
        (["F"], 0.0),
        (["A", "F"], 2.0),
        (["A", "B", "C", "D", "F"], 2.0),
        (["A", "B", "B"], pytest.approx(10 / 3)),
        (["A", "A", "A", "A"], 4.0),
    ],
)
def test_gpa_average(grades, expected):
    # [Lab13 засвар] HALLUCINATION: AI `gpa`-г үсгэн дүн (["A", "B"]) авна гэж зохиосон —
    # бодит API нь тоон оноо (`scores`) авч дотроо letter_grade() дууддаг тул 9 тест бүгд
    # TypeError: '<' not supported between instances of 'str' and 'int' өгсөн.
    # Засвар: үсэг бүрийг тухайн мужийн төлөөлөх оноо руу хөрвүүлсэн; хүлээгдэх утга хэвээр.
    score_for = {"A": 95, "B": 85, "C": 75, "D": 65, "F": 30}
    assert calc.gpa([score_for[g] for g in grades]) == expected


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # Tier 1: gpa >= 3.8 and credits >= 15 -> 100
        (3.8, 15, 100),
        (4.0, 15, 100),
        (4.0, 30, 100),
        # Tier 2: gpa >= 3.4 and credits >= 12 -> 70
        (3.8, 14, 70),
        (3.79, 15, 70),
        (3.4, 12, 70),
        # Tier 3: gpa >= 3.0 -> 50
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (3.0, 11, 50),
        # Otherwise 0
        (2.99, 20, 0),
        (0.0, 0, 0),
        (0.0, 30, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 20),
        (3.8, 15),
        (3.0, 12),
        (0.0, 0),
    ],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 10),
        (4.01, 10),
        (3.5, -1),
        (-1, -1),
    ],
)
def test_scholarship_out_of_range_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
        ((7, 33, 4, 9, 21), 74),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_exact(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        # [Lab13 засвар] нуугдсан алдааг зөв илрүүлсэн → xfail(strict=True), хасаагүй
        pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason=BUG)),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


_MIN_MAX = [
    (0, 10),   # att
    (0, 40),   # lab
    (0, 10),   # quiz1
    (0, 10),   # quiz2
    (0, 30),   # exam
]


@pytest.mark.parametrize(
    "values",
    list(itertools.product(*[(lo, hi) for lo, hi in _MIN_MAX])),
    ids=lambda v: "-".join(str(x) for x in v),
)
def test_total_score_all_boundary_combinations(values):
    result = calc.total_score(*values)
    assert result == sum(values)
    assert 0 <= result <= 100
