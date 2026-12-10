#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_1():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_70 = calc_.total_score(
        att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60
    )
    assert var_70 == pytest.approx(10.0, abs=0.01, rel=0.01)


def test_2():
    var_0 = set
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-3310.57, lab=15, quiz1=var_0, quiz2=var_0, exam="Y|_KH$iBhZ-\t2\r"
        )


def test_3():
    var_2 = calc_.letter_grade(score=90)
    assert var_2 == "A"


def test_4():
    var_60 = calc_.gpa(scores=[True])
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_70 = calc_.total_score(
        att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60
    )
    assert var_70 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-3310.57)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"EnP1V\xa3\xe1B\x06\xfb^\x13\xaf\x1d\xa0\xd8")


def test_7():
    var_60 = calc_.gpa(scores=[True])
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_70 = calc_.total_score(
        att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60
    )
    assert var_70 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_60)


def test_8():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_86 = calc_.scholarship(gpa_val=3.8, credits=var_60, has_violation={})
    assert var_86 == 50
    var_94 = list
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_86, lab=var_94, quiz1=var_94, quiz2=var_94, exam=var_94
        )


def test_9():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_62 = calc_.scholarship(gpa_val=var_60, credits=var_60, has_violation=var_60)
    assert var_62 == 0


def test_10():
    var_60 = calc_.gpa(scores=[True])
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_70 = calc_.total_score(
        att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60
    )
    assert var_70 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2022, credits=var_60, has_violation=var_70)


def test_11():
    var_7 = {
        '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': True,
        "F": False,
    }
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-821.09, credits=var_7, has_violation=set())


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"X.\x99\x02\xae\xfa")


def test_13():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_74 = set
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=-2082.98, quiz1=var_60, quiz2=var_74, exam=var_60
        )


def test_14():
    var_60 = False
    var_62 = calc_.scholarship(gpa_val=var_60, credits=var_60, has_violation=var_60)
    assert var_62 == 0


def test_15():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60,
            lab=972.8,
            quiz1=-541.1,
            quiz2=var_60,
            exam=lambda *args, **kwargs: True,
        )


def test_16():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_86 = calc_.scholarship(gpa_val=3.8, credits=var_60, has_violation={})
    assert var_86 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_60,
            quiz1=var_86,
            quiz2=b"e\x85\xf84J\xfeP\xa3\x03\xc9>\xd2\xce~a",
            exam={},
        )


def test_17():
    var_71 = bytes
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-3026.32, has_violation=var_71)


def test_18():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_62 = calc_.scholarship(gpa_val=var_60, credits=var_60, has_violation=var_60)
    assert var_62 == 0
    var_65 = calc_.scholarship(gpa_val=var_60, credits=var_62, has_violation=True)
    assert var_65 == 0
    var_69 = calc_.scholarship(gpa_val=var_60, credits=var_60, has_violation=var_62)
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_60, quiz1=-567, quiz2=var_62, exam={212, 3}
        )


def test_19():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=1666.27
        )


def test_20():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_86 = calc_.scholarship(gpa_val=3.8, credits=var_60, has_violation={})
    assert var_86 == 50


def test_21():
    var_60 = calc_.gpa(scores=b"F")
    assert var_60 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_60, quiz1=var_60, quiz2=926.47, exam=b"\xdd"
        )


@pytest.mark.xfail(strict=True)
def test_22():
    var_60 = 1838
    var_86 = calc_.scholarship(gpa_val=3.8, credits=var_60, has_violation={})
    assert var_86 == 100
    var_105 = lambda *args, **kwargs: "A"
    calc_.letter_grade(score=var_105)


def test_23():
    var_60 = calc_.gpa(scores=[True])
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_60, quiz1=var_60, quiz2=-1675.46, exam=var_60
        )


@pytest.mark.xfail(strict=True)
def test_24():
    var_60 = 12.189424351969343
    var_118 = calc_.scholarship(gpa_val=3.8, credits=var_60, has_violation={})
    assert var_118 == 70
    var_132 = calc_.scholarship
    calc_.letter_grade(score=var_132)


def test_25():
    var_60 = calc_.gpa(scores=[True])
    assert var_60 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=-1447
        )
