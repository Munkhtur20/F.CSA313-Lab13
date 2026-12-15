"""calc.py-ийн docstring дахь спецификацид тулгуурласан тестүүд.

Зааг утгууд, алдааны замууд, parametrize-ийг ашиглана.
"""

import sys
from pathlib import Path

import pytest

# Модуль нь төслийн үндэс хавтаст байрлана; pytest-ийг ямар хавтаснаас
# ажиллуулсанаас үл хамааран `import calc` ажиллах ёстой.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import calc  # noqa: E402


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        # A: 90-100
        (100, "A"),
        (95, "A"),
        (90, "A"),
        # B: 80-89.99
        (89.99, "B"),
        (80, "B"),
        # C: 70-79.99
        (79.99, "C"),
        (70, "C"),
        # D: 60-69.99
        (69.99, "D"),
        (60, "D"),
        # F: 0-59.99
        (59.99, "F"),
        (0, "F"),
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
    "scores, expected",
    [
        ([100], 4.0),                    # ганц A
        ([0], 0.0),                      # ганц F
        ([90, 80], 3.5),                 # A + B
        ([95, 85, 75], 3.0),             # A + B + C
        ([95, 85, 75, 65, 55], 2.0),     # A B C D F
        ([59.99, 59.99], 0.0),           # F-ийн зааг хоёулаа
        ([89.99, 79.99], 2.5),           # B + C
    ],
)
def test_gpa_average_of_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("scores", [[101], [-1], [50, 120]])
def test_gpa_invalid_score_propagates_value_error(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100%: gpa >= 3.8 ба credits >= 15
        (3.8, 15, 100),
        (4.0, 15, 100),
        (4.0, 30, 100),
        # 70%: gpa >= 3.4 ба credits >= 12 (3.8 шаардлагад хүрээгүй)
        (3.8, 14, 70),
        (3.8, 12, 70),
        (3.4, 12, 70),
        (3.79, 30, 70),
        # 50%: gpa >= 3.0
        (3.4, 11, 50),
        (3.39, 30, 50),
        (3.0, 0, 50),
        (4.0, 0, 50),
        # 0: бусад
        (2.99, 30, 0),
        (0.0, 0, 0),
        (0.0, 30, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 30), (3.8, 15), (3.0, 12), (0.0, 0)],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 10), (4.01, 10), (4.5, 10), (3.0, -1), (3.0, -0.5)],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

def test_total_score_maximum_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_minimum_is_0():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_sums_components():
    assert calc.total_score(7, 35, 8, 9, 25) == 84


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (0, 40, 0, 0, 30),
        (10, 0, 10, 0, 0),
        (5, 20, 5, 5, 15),
    ],
)
def test_total_score_valid_range_stays_within_0_100(att, lab, quiz1, quiz2, exam):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),    # ирц доод зааг
        (11, 0, 0, 0, 0),    # ирц дээд зааг
        (0, -1, 0, 0, 0),    # лаб доод зааг
        (0, 0, -1, 0, 0),    # сорил 1 доод зааг
        (0, 0, 11, 0, 0),    # сорил 1 дээд зааг
        (0, 0, 0, -1, 0),    # сорил 2 доод зааг
        (0, 0, 0, 11, 0),    # сорил 2 дээд зааг
        (0, 0, 0, 0, -1),    # шалгалт доод зааг
        (0, 0, 0, 0, 31),    # шалгалт дээд зааг
    ],
)
def test_total_score_component_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: total_score lab-ыг 0-50 хүртэл зөвшөөрдөг (спек 0-40)")
@pytest.mark.parametrize("lab", [41, 45, 50])
def test_total_score_lab_above_40_raises(lab):
    # Спецификац: лаб 0-40. Модуль 50 хүртэл зөвшөөрч байна (алдаа).
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


# ---------------------------------------------------------------------------
# Нэмэлт: gpa-ийн холимог жагсаалт, дараалал, scholarship-ийн credits заагууд
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        # Бүх дүнгийн зааг утгууд нэг жагсаалтад: 4+3+2+1+0 = 10 / 5
        ([90, 89.99, 79.99, 69.99, 59.99], 2.0),
        # Тэгш бус тоо: A, F, F -> 4/3
        ([100, 0, 59.99], 4 / 3),
        # B, C -> 2.5 (хоёр дүнгийн холимог)
        ([85, 75], 2.5),
    ],
)
def test_gpa_mixed_scores(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_is_order_independent():
    assert calc.gpa([95, 65, 85]) == pytest.approx(calc.gpa([65, 85, 95]))


def test_gpa_accepts_tuple_input():
    assert calc.gpa((90, 80)) == pytest.approx(3.5)


@pytest.mark.parametrize(
    "scores",
    [
        [59.99, 60, -0.01],          # хүчин төгөлдөр утгуудын дунд буруу оролт
        [100, 100.01],               # дээд зааг дээр гарсан буруу оролт
    ],
)
def test_gpa_rejects_invalid_score_anywhere_in_list(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # Credits заагууд: 15-аас доош бол 100 биш
        (3.8, 14.99, 70),
        (3.8, 0, 50),
        # Credits 12-оос доош бол 70 биш
        (3.4, 11.99, 50),
        (3.5, 0, 50),
        # Credits 0 үед gpa-ийн доод шатлал л үлдэнэ
        (3.0, 0, 50),
        (2.9999, 0, 0),
    ],
)
def test_scholarship_credits_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("gpa_val", [-0.01, 4.01])
def test_scholarship_violation_with_invalid_gpa_raises(gpa_val):
    # Спец нь "зөрчилтэй бол 0" гэж бичсэн ч модуль оролтыг эхлээд шалгадаг
    # (ValueError түрүүлнэ). Энэ нь тайлбарлагдсан зан төлөв; спец нь энэ
    # дарааллыг тодорхой заагаагүй тул харгалзах тэмдэглэл болгон үлдээв.
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, 10, True)


@pytest.mark.parametrize("credits", [-1, -0.01])
def test_scholarship_violation_with_negative_credits_raises(credits):
    with pytest.raises(ValueError):
        calc.scholarship(3.5, credits, True)
