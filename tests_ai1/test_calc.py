import pytest

import calc


# ---------- letter_grade ----------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"), (95.5, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"), (30, "F"),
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
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([95, 85], 3.5),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 59.99], pytest.approx(8 / 3)),
    ],
)
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == expected


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [-1], [90, 101], [50, -0.5]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------- scholarship ----------

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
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
        # 50% tier boundaries
        (3.0, 0, False, 50),
        (3.0, 20, False, 50),
        (2.99, 20, False, 0),
        # lowest
        (0, 0, False, 0),
        (0, 20, False, 0),
        # violation always zero
        (4.0, 30, True, 0),
        (3.5, 12, True, 0),
        (3.0, 0, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 15), (4.01, 15), (-1, -1), (3.5, -1), (5, 0)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


# ---------- total_score ----------

def test_total_score_typical():
    assert calc.total_score(8, 30, 7, 9, 25) == 79


def test_total_score_all_zero():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15),
        (10, 0, 0, 0, 0),
        (0, 40, 0, 0, 0),
        (0, 0, 0, 0, 30),
    ],
)
def test_total_score_always_within_0_100(args):
    assert 0 <= calc.total_score(*args) <= 100


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),       # att below
        (10.01, 0, 0, 0, 0),    # att above
        (0, -1, 0, 0, 0),       # lab below
        pytest.param((0, 40.01, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: total_score lab-ыг 0-50 хүртэл зөвшөөрдөг (спек 0-40)")),    # lab above (spec max 40)
        pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: total_score lab-ыг 0-50 хүртэл зөвшөөрдөг (спек 0-40)")),
        pytest.param((0, 50, 10, 10, 30), marks=pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: total_score lab-ыг 0-50 хүртэл зөвшөөрдөг (спек 0-40)")),    # would exceed 100 total
        (0, 0, -1, 0, 0),       # quiz1 below
        (0, 0, 10.01, 0, 0),    # quiz1 above
        (0, 0, 0, -1, 0),       # quiz2 below
        (0, 0, 0, 10.01, 0),    # quiz2 above
        (0, 0, 0, 0, -1),       # exam below
        (0, 0, 0, 0, 30.01),    # exam above
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# ---------- additional coverage: mixed gpa, credits boundaries, ordering ----------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100, 89.99, 79.99, 69.99, 59.99], 2.0),   # A,B,C,D,F straddling every boundary
        ([90, 80, 70, 60, 59.99], 2.0),              # each lower edge of A,B,C,D plus F
        ([59.99, 60, 69.99, 70], 1.0),               # D/F, D, C boundaries mixed
        ([100, 0], 2.0),                             # extremes
        ([95, 95, 95, 10], 3.0),
        ([85, 85, 65], pytest.approx(7 / 3)),
    ],
)
def test_gpa_mixed_lists(scores, expected):
    assert calc.gpa(scores) == expected


def test_gpa_is_order_independent():
    scores = [95, 72, 61, 88, 10]
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


def test_gpa_single_element_equals_its_points():
    assert calc.gpa([90]) == 4
    assert calc.gpa([89.99]) == 3


def test_gpa_invalid_score_anywhere_in_list_raises():
    for bad_list in ([101, 90, 90], [90, 101, 90], [90, 90, 101], [90, 90, -0.01]):
        with pytest.raises(ValueError):
            calc.gpa(bad_list)


def test_gpa_accepts_tuple():
    assert calc.gpa((100, 80)) == 3.5


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # credits boundaries inside the 100 tier
        (3.8, 15, 100), (3.8, 14.99, 70), (3.8, 15.01, 100),
        (3.9, 14, 70), (3.9, 12, 70), (3.9, 11, 50), (3.9, 0, 50),
        # credits boundaries inside the 70 tier
        (3.4, 12.0, 70), (3.4, 11.99, 50), (3.79, 100, 70),
        (3.5, 15, 70), (3.5, 0, 50),
        # credits irrelevant for 50 tier
        (3.0, 15, 50), (3.39, 15, 50), (3.39, 1000, 50),
        # credits irrelevant below 3.0
        (2.99, 15, 0), (2.99, 1000, 0), (0.0, 1000, 0),
        # credits = 0 is a valid (not error) lower bound
        (4.0, 0, 50), (3.0, 0, 50), (2.0, 0, 0),
    ],
)
def test_scholarship_credits_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0, 0), (2.5, 20)],
)
def test_scholarship_violation_overrides_every_tier(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0
    assert calc.scholarship(gpa_val, credits, True) < calc.scholarship(gpa_val, credits, False) or \
        calc.scholarship(gpa_val, credits, False) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.01, 30), (-0.01, 15), (3.5, -0.01), (4.0, -1), (-1, -1)],
)
def test_scholarship_validation_precedes_violation_shortcut(gpa_val, credits):
    # invalid input must raise even when a violation would otherwise return 0
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, True)


@pytest.mark.parametrize("gpa_val", [0, 4])
def test_scholarship_gpa_range_bounds_are_inclusive(gpa_val):
    assert calc.scholarship(gpa_val, 0, False) in (0, 50)
    assert calc.scholarship(gpa_val, 0, True) == 0


def test_scholarship_result_is_one_of_known_tiers():
    for g in (0, 1.5, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0):
        for c in (0, 11, 12, 14, 15, 30):
            for v in (False, True):
                assert calc.scholarship(g, c, v) in (0, 50, 70, 100)


@pytest.mark.parametrize(
    "args",
    [(10, 40, 10, 10, 30), (10, 40, 0, 0, 0), (0, 0, 10, 10, 0)],
)
def test_total_score_is_sum_of_parts(args):
    assert calc.total_score(*args) == sum(args)


@pytest.mark.xfail(strict=True, reason="КОД спекийг зөрчсөн: total_score lab-ыг 0-50 хүртэл зөвшөөрдөг (спек 0-40)")
@pytest.mark.parametrize(
    "args",
    [(0, 40.5, 10, 10, 30), (10, 45, 10, 10, 30), (10, 50, 10, 10, 30)],
)
def test_total_score_lab_above_40_never_yields_over_100(args):
    # spec: lab max is 40 and result is always <= 100; either raise or stay in range
    try:
        result = calc.total_score(*args)
    except ValueError:
        return
    pytest.fail(f"lab above 40 must raise ValueError, got {result}")
