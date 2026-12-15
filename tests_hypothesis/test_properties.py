"""Hypothesis: calc.py-ийн шинж чанарт суурилсан тестүүд.

Шинж чанарын төрлүүд (Лекц 13-ын каталог):
  муж/инвариант, гаралтын олонлог, алдааны гэрээ, метаморф, монотон.
Оролтыг calc.py-гийн толгойн СПЕЦИФИКАЦИаас авсан.
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

# --- спекийн мужууд: (талбар, доод, дээд) ---
FIELDS = [("att", 0, 10), ("lab", 0, 40), ("quiz1", 0, 10), ("quiz2", 0, 10), ("exam", 0, 30)]
NAMES = [f[0] for f in FIELDS]

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
grade_rank = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}


def valid_field(lo, hi):
    return st.one_of(st.integers(lo, hi), st.floats(lo, hi, allow_nan=False))


def invalid_field(lo, hi):
    """Спекийн мужаас гадуурх утга: заагийн ойролцоо БА хол, доод БА дээд тал."""
    above = st.one_of(st.integers(hi + 1, hi + 100),
                      st.floats(hi, hi + 100, exclude_min=True, allow_nan=False))
    below = st.one_of(st.integers(lo - 100, lo - 1),
                      st.floats(lo - 100, lo, exclude_max=True, allow_nan=False))
    return st.one_of(above, below)


@st.composite
def one_invalid_input(draw):
    """НЭГ талбар мужаас гадуур, бусад нь мужид (доод/дээд талыг хоёуланг нь)."""
    bad = draw(st.sampled_from(NAMES))
    args = {}
    for name, lo, hi in FIELDS:
        args[name] = draw(invalid_field(lo, hi) if name == bad else valid_field(lo, hi))
    return bad, args


@st.composite
def valid_input(draw):
    return {name: draw(valid_field(lo, hi)) for name, lo, hi in FIELDS}


# 1. ГАРАЛТЫН ОЛОНЛОГ
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. МОНОТОН: оноо өсөхөд дүн буурахгүй
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert grade_rank[calc.letter_grade(lo)] <= grade_rank[calc.letter_grade(hi)]


# 3. АЛДААНЫ ГЭРЭЭ: letter_grade мужаас гадуур -> ValueError
@given(score=st.one_of(st.floats(max_value=0, exclude_max=True, allow_nan=False),
                       st.floats(min_value=100, exclude_min=True, allow_nan=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 4. МУЖ/ИНВАРИАНТ ба МЕТАМОРФ: gpa 0..4, жагсаалтын дараалалд үл хамаарна
@given(scores=st.lists(valid_score, min_size=1, max_size=20), data=st.data())
def test_gpa_range_and_permutation_invariant(scores, data):
    g = calc.gpa(scores)
    assert 0 <= g <= 4
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(g)


# 5. ГАРАЛТЫН ОЛОНЛОГ + ИНВАРИАНТ: scholarship; зөрчилтэй бол үргэлж 0
@given(g=st.floats(0, 4, allow_nan=False), credits=st.integers(0, 40), v=st.booleans())
def test_scholarship_values_and_violation(g, credits, v):
    s = calc.scholarship(g, credits, v)
    assert s in {0, 50, 70, 100}
    if v:
        assert s == 0


# 6. МОНОТОН: gpa өсөхөд тэтгэлэг буурахгүй
@given(g1=st.floats(0, 4, allow_nan=False), g2=st.floats(0, 4, allow_nan=False),
       credits=st.integers(0, 40))
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    lo, hi = sorted((g1, g2))
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# 7. МУЖ: хүчинтэй оролтод total_score 0..100 (спек: «ҮРГЭЛЖ 0-100»)
@given(args=valid_input())
def test_total_score_in_0_100(args):
    assert 0 <= calc.total_score(**args) <= 100


# 8. МЕТАМОРФ: сорилуудын дараалал солигдоход нийлбэр өөрчлөгдөхгүй
@given(args=valid_input())
def test_total_score_quiz_swap(args):
    swapped = dict(args, quiz1=args["quiz2"], quiz2=args["quiz1"])
    assert calc.total_score(**args) == pytest.approx(calc.total_score(**swapped))


# 9. АЛДААНЫ ГЭРЭЭ: НЭГ талбар мужаас гадуур (доод/дээд), бусад нь мужид -> ValueError
@pytest.mark.xfail(
    strict=True,
    reason="НУУЦ АЛДАА: calc.total_score нь lab-ыг 0-50 хүртэл зөвшөөрдөг (спек 0-40) -> lab=41 ValueError өгөхгүй",
)
@example(case=("lab", {"att": 0, "lab": 41, "quiz1": 0, "quiz2": 0, "exam": 0}))
@given(case=one_invalid_input())
def test_total_score_invalid_field_raises(case):
    bad, args = case
    with pytest.raises(ValueError):
        calc.total_score(**args)
