#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_49 = calc_.gpa(scores={80})
    assert var_49 == pytest.approx(3.0, abs=0.01, rel=0.01)


def test_1():
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=None)
    assert var_60 == 0
    var_92 = calc_.total_score(
        att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60
    )
    assert var_92 == 0
    var_93 = calc_.letter_grade(score=var_92)
    assert var_93 == "F"
    var_94 = dict
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2072,
            lab=var_93,
            quiz1=var_94,
            quiz2=var_93,
            exam=b"\x94J\xa4\x9f\xb7\xd1\x87L\xf1<\x12z\xa9",
        )


def test_2():
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=None)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=(350, 1745.1, False))


def test_3():
    var_49 = calc_.gpa(scores=(False, True))
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=var_49
    )
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_5():
    var_49 = calc_.gpa(scores={80})
    assert var_49 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_53 = calc_.total_score(
        att=var_49, lab=var_49, quiz1=var_49, quiz2=var_49, exam=True
    )
    assert var_53 == pytest.approx(13.0, abs=0.01, rel=0.01)


def test_6():
    var_4 = (-503.3, 0)
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_4)


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"F\x88\xd7|\xac)\xef\xbc\xb1")


def test_8():
    var_10 = 60
    var_12 = calc_.letter_grade(score=var_10)
    assert var_12 == "D"
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


def test_9():
    var_60 = calc_.scholarship(gpa_val=True, credits=False, has_violation=2356)
    assert var_60 == 0


def test_10():
    var_56 = lambda *args, **kwargs: 1
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1676.01, credits=var_56, has_violation=var_56)


def test_11():
    var_60 = calc_.scholarship(gpa_val=4, credits=True, has_violation=())
    assert var_60 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60,
            lab=var_60,
            quiz1={
                "Оноо 0-100 хооронд байх ёстой: ": "Nl^j>.TK",
                "Шалгалт 0-30 хооронд": 3.0,
                "Оноо 0-100 хооронд байх ёстой: ": 'Ирц 0-10 хоорондC\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\nCОноо 0-100 хооронд байх ёстой: ',
            },
            quiz2=True,
            exam=var_60,
        )


@pytest.mark.xfail(strict=True)
def test_12():
    var_49 = calc_.gpa(scores={False, False, 100})
    assert var_49 == pytest.approx(2.0, abs=0.01, rel=0.01)
    calc_.total_score(att=var_49, lab=tuple, quiz1=var_49, quiz2=var_49, exam=True)


def test_13():
    var_60 = calc_.scholarship(gpa_val=4, credits=True, has_violation=())
    assert var_60 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_60,
            quiz1=var_60,
            quiz2={"B": False, "C": "Ирц 0-10 хоорондCD"},
            exam=(),
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-4285.92,
            credits=[2170.37, "Оноо 0-100 хооронд байх ёстой: ", -3194.33],
            has_violation={"Оноо 0-100 хооронд байх ёстой: ": 2341, "C": True},
        )


def test_15():
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=None)
    assert var_60 == 0


def test_16():
    var_0 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=1872, quiz1=[], quiz2=var_0, exam=var_0)


def test_17():
    var_60 = calc_.scholarship(gpa_val=True, credits=False, has_violation=2356)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=var_60, quiz1=-5542.97, quiz2=var_60, exam=var_60
        )


def test_18():
    var_49 = calc_.gpa(scores={80})
    assert var_49 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_58 = lambda *args, **kwargs: [
        "G2 _\x0b+R%C\x0by",
        "D,Оноо 0-100 хооронд байх ёстой: ",
    ]
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3.0, credits=-1761.14, has_violation=var_58)


def test_19():
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=None)
    assert var_60 == 0
    var_67 = lambda *args, **kwargs: "BDCDA"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_60, lab=-5112, quiz1=var_67, quiz2=var_67, exam=var_67
        )


def test_20():
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=None)
    assert var_60 == 0
    var_73 = 1745.08
    with pytest.raises(ValueError):
        calc_.total_score(att=var_60, lab=var_60, quiz1=True, quiz2=var_73, exam=var_73)


def test_21():
    var_60 = calc_.scholarship(gpa_val=False, credits=False, has_violation=float)
    assert var_60 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_60, lab=var_60, quiz1=var_60, quiz2=-1, exam=var_60)


def test_22():
    var_60 = calc_.scholarship(gpa_val=4, credits=True, has_violation=())
    assert var_60 == 50


def test_23():
    var_49 = calc_.gpa(scores={80})
    assert var_49 == pytest.approx(3.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_49, lab=var_49, quiz1=var_49, quiz2=False, exam=1424)


def test_24():
    var_60 = calc_.scholarship(gpa_val=True, credits=True, has_violation=None)
    assert var_60 == 0
    var_92 = calc_.total_score(
        att=var_60, lab=var_60, quiz1=var_60, quiz2=var_60, exam=var_60
    )
    assert var_92 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_92, lab=3.0, quiz1=var_60, quiz2=False, exam=-561.24)
