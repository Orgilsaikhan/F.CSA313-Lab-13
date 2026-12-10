"""Хэсэг B — Hypothesis-ийн шинж чанарт суурилсан тестүүд.

Oracle нь calc.py-гийн толгойн СПЕЦИФИКАЦИ. Шинж чанар бүрийн төрлийг (Лекц 13-ын каталог)
тайлбарт [төрөл] гэж тэмдэглэв:
  [гаралтын олонлог] [алдааны гэрээ] [монотон] [муж/инвариант] [метаморф]

total_score-ийн оролтыг спецификацийн мужаас ӨРГӨН (-5..60) авч үүсгэнэ — хүчингүй
оролт ValueError өгөх ёстойг ч шалгахын тулд. Нуугдсан алдааг илрүүлсэн 2 шинж чанарыг
xfail(strict=True)-ээр тэмдэглэсэн: багц ногоон хэвээр, алдаа засагдвал XPASS → улаан болно.
Сөрөг жишээг харах: `pytest tests_hypothesis --runxfail` (results/hypothesis-red.txt).
"""
import pytest
from hypothesis import assume, given, settings, strategies as st, target

import calc

# Тогтвортой (давтагдах) үр дүн + илүү олон жишээ
settings.register_profile("lab13", max_examples=500, deadline=None, derandomize=True)
settings.load_profile("lab13")

GRADES = {"A", "B", "C", "D", "F"}
RANK = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
score_lists = st.lists(valid_score, min_size=1, max_size=20)
valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False)
valid_credits = st.integers(min_value=0, max_value=40)

# Спецификацийн мужууд: (нэр, доод, дээд)
TOTAL_RANGES = [("att", 0, 10), ("lab", 0, 40), ("quiz1", 0, 10), ("quiz2", 0, 10), ("exam", 0, 30)]
wide = st.integers(min_value=-5, max_value=60)  # спецификациас ӨРГӨН


def in_spec(args):
    return all(lo <= v <= hi for v, (_, lo, hi) in zip(args, TOTAL_RANGES))


# ---------------------------------------------------------------- letter_grade

@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    # [гаралтын олонлог] 0..100 дурын оноо 5 үсгийн аль нэг
    assert calc.letter_grade(score) in GRADES


@given(score=st.one_of(st.floats(max_value=-1e-9, allow_nan=False, allow_infinity=False),
                       st.floats(min_value=100 + 1e-9, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    # [алдааны гэрээ] 0..100-гаас гадуур бол ValueError
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    # [монотон] өндөр оноо хэзээ ч бага үсэг авахгүй
    lo, hi = sorted((a, b))
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


# ------------------------------------------------------------------------- gpa

@given(scores=score_lists)
def test_gpa_within_0_4_and_between_min_max(scores):
    # [муж/инвариант] голч 0..4, бас хамгийн бага/их онооны хооронд
    pts = [RANK[calc.letter_grade(s)] for s in scores]
    g = calc.gpa(scores)
    assert 0 <= g <= 4
    assert min(pts) <= g <= max(pts)


@given(data=st.data(), scores=score_lists)
def test_gpa_permutation_invariant(data, scores):
    # [метаморф] дарааллыг солиход голч өөрчлөгдөхгүй
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


@given(scores=score_lists, k=st.integers(min_value=2, max_value=5))
def test_gpa_duplication_invariant(scores, k):
    # [метаморф] жагсаалтыг k удаа давтахад голч хэвээр
    assert calc.gpa(scores * k) == pytest.approx(calc.gpa(scores))


@given(good=st.lists(valid_score, max_size=5),
       bad=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                     st.floats(min_value=100.001, allow_nan=False, allow_infinity=False)))
def test_gpa_error_contract(good, bad):
    # [алдааны гэрээ] хоосон жагсаалт → ValueError; аль нэг оноо мужаас гадуур → ValueError
    with pytest.raises(ValueError):
        calc.gpa([])
    with pytest.raises(ValueError):
        calc.gpa(good + [bad])


# ----------------------------------------------------------------- scholarship

@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_scholarship_in_valid_set_and_violation_zero(g, c, v):
    # [гаралтын олонлог] {0, 50, 70, 100};  [муж/инвариант] зөрчилтэй бол ҮРГЭЛЖ 0
    r = calc.scholarship(g, c, v)
    assert r in {0, 50, 70, 100}
    if v:
        assert r == 0


@given(g1=valid_gpa, g2=valid_gpa, c1=valid_credits, c2=valid_credits)
def test_scholarship_monotonic_in_gpa_and_credits(g1, g2, c1, c2):
    # [монотон] gpa эсвэл кредит өсөхөд тэтгэлэг буурахгүй
    (glo, ghi), (clo, chi) = sorted((g1, g2)), sorted((c1, c2))
    assert calc.scholarship(glo, clo, False) <= calc.scholarship(ghi, clo, False)
    assert calc.scholarship(glo, clo, False) <= calc.scholarship(glo, chi, False)


@given(g=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                   st.floats(min_value=4.001, allow_nan=False, allow_infinity=False),
                   valid_gpa),
       c=st.integers(min_value=-50, max_value=40), v=st.booleans())
def test_scholarship_error_contract(g, c, v):
    # [алдааны гэрээ] gpa 0..4, credits 0+ гадуур бол ValueError (зөрчилтэй байсан ч)
    assume(not (0 <= g <= 4) or c < 0)
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


# ----------------------------------------------------------------- total_score

@pytest.mark.xfail(strict=True, reason="НУУГДСАН АЛДАА: лаб 41..50 хүлээн авагдаж байна (spec: 0-40)")
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_contract_wide_domain(att, lab, quiz1, quiz2, exam):
    # [алдааны гэрээ] мужид → нийлбэр; аль нэг нь мужаас гадуур → ValueError
    args = (att, lab, quiz1, quiz2, exam)
    if in_spec(args):
        assert calc.total_score(*args) == sum(args)
    else:
        with pytest.raises(ValueError):
            calc.total_score(*args)


@pytest.mark.xfail(strict=True, reason="НУУГДСАН АЛДАА: нийт оноо 100-аас хэтэрч болж байна")
@given(att=wide, lab=wide, quiz1=wide, quiz2=wide, exam=wide)
def test_total_score_always_0_100(att, lab, quiz1, quiz2, exam):
    # [муж/инвариант] хүлээн авсан ямар ч оролтод буцаах утга ҮРГЭЛЖ 0..100
    # v1 (target-гүй) 500 жишээнд ОЛООГҮЙ: >100 болохын тулд 5 оролт бүгд дээд заагтаа
    # ойр байх ёстой — жигд санамсаргүй үүсгэлтэд бараг тохиолдохгүй. target() нь хайлтыг
    # "их нийлбэр" рүү чиглүүлдэг (targeted PBT) → олдоно.
    try:
        r = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    target(r, label="total_score")
    assert 0 <= r <= 100


@given(args=st.tuples(*[st.integers(lo, hi - 1) for _, lo, hi in TOTAL_RANGES]),
       i=st.integers(min_value=0, max_value=4))
def test_total_score_additive(args, i):
    # [метаморф] нэг бүрэлдэхүүнийг +1 болговол (мужид) нийт оноо яг +1
    bumped = list(args)
    bumped[i] += 1
    assert calc.total_score(*bumped) == calc.total_score(*args) + 1
