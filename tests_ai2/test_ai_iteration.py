import math
import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ============================================================
# 1. Additional letter_grade() tests
# ============================================================

@pytest.mark.parametrize(
    "score",
    [
        float("nan"),
        float("inf"),
        float("-inf"),
    ],
)
def test_letter_grade_rejects_non_finite_scores(score):
    """
    A valid score must belong to the specified interval [0, 100].
    NaN and infinity cannot represent valid scores in this interval.
    """
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (59.999, "F"),
        (60.001, "D"),
        (69.999, "D"),
        (70.001, "C"),
        (79.999, "C"),
        (80.001, "B"),
        (89.999, "B"),
        (90.001, "A"),
    ],
)
def test_letter_grade_classifies_fractional_scores_around_cutoffs(
    score, expected
):
    """
    Verifies that fractional values immediately around grade cutoffs
    are classified according to the numerical thresholds.
    """
    assert letter_grade(score) == expected


# ============================================================
# 2. Additional gpa() tests
# ============================================================

@pytest.mark.parametrize(
    "scores",
    [
        [float("nan")],
        [float("inf")],
        [float("-inf")],
        [90, float("nan")],
        [90, float("inf")],
        [90, float("-inf")],
    ],
)
def test_gpa_rejects_non_finite_scores(scores):
    """
    Every score contributing to GPA must be within [0, 100].
    A non-finite score must not silently produce a GPA.
    """
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        [0],
        [100],
        [0, 100],
        [59.99, 60, 69.99, 70, 79.99, 80, 89.99, 90, 100],
    ],
)
def test_gpa_always_returns_value_between_zero_and_four(scores):
    """
    GPA is an average of grade points in the interval [0, 4].
    Therefore, every valid GPA must also belong to [0, 4].
    """
    result = gpa(scores)

    assert 0 <= result <= 4


@pytest.mark.parametrize(
    ("scores", "additional_score"),
    [
        ([95, 85], 95),
        ([75, 65], 75),
        ([55, 45], 55),
        ([100, 100], 100),
    ],
)
def test_gpa_responds_consistently_to_adding_duplicate_scores(
    scores, additional_score
):
    """
    Adding another identical score should produce the same GPA
    as adding that score to the original collection explicitly.
    """
    original = gpa(scores)
    extended = gpa(scores + [additional_score])

    expected = (
        sum(
            {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}[
                letter_grade(score)
            ]
            for score in scores + [additional_score]
        )
        / (len(scores) + 1)
    )

    assert extended == pytest.approx(expected)

# ============================================================
# 3. Additional scholarship() tests
# ============================================================

@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 15),
        (4.01, 15),
        (3.5, -1),
        (float("nan"), 15),
        (float("inf"), 15),
        (float("-inf"), 15),
        (3.5, float("nan")),
    ],
)

def test_scholarship_rejects_non_finite_numeric_inputs(
    gpa_val, credits
):
    """
    GPA must be in [0, 4] and credits must be nonnegative.
    Non-finite values cannot satisfy these requirements.
    """
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val",
    [3.0, 3.4, 3.8, 4.0],
)
def test_scholarship_amount_never_decreases_with_more_credits(gpa_val):
    """
    For a fixed GPA, increasing credits must not reduce eligibility
    under the specified scholarship thresholds.
    """
    credit_values = [0, 11, 12, 14, 15, 20]

    amounts = [
        scholarship(gpa_val, credits, False)
        for credits in credit_values
    ]

    assert amounts == sorted(amounts)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.0, 11, 50),
        (3.0, 12, 50),
        (3.4, 11, 50),
        (3.4, 12, 70),
        (3.8, 14, 70),
        (3.8, 15, 100),
    ],
)
def test_scholarship_credit_thresholds_are_independent_of_higher_gpa(
    gpa_val, credits, expected
):
    """
    Verifies the interaction between GPA and credit thresholds,
    including cases where GPA alone is insufficient for a higher tier.
    """
    assert scholarship(gpa_val, credits, False) == expected


# ============================================================
# 4. Additional total_score() tests
# ============================================================

@pytest.mark.parametrize(
    ("component", "maximum"),
    [
        ("attendance", 10),
        ("lab", 40),
        ("quiz1", 10),
        ("quiz2", 10),
        ("exam", 30),
    ],
)
def test_total_score_accepts_each_component_at_its_valid_maximum(
    component, maximum
):
    """
    Tests each component independently at its documented maximum.
    This prevents one component's boundary validation from masking
    another component's incorrect validation.
    """
    values = {
        "attendance": 0,
        "lab": 0,
        "quiz1": 0,
        "quiz2": 0,
        "exam": 0,
    }

    values[component] = maximum

    result = total_score(
        values["attendance"],
        values["lab"],
        values["quiz1"],
        values["quiz2"],
        values["exam"],
    )

    assert result == maximum


@pytest.mark.parametrize(
    ("component", "maximum"),
    [
        ("attendance", 10),
        ("lab", 40),
        ("quiz1", 10),
        ("quiz2", 10),
        ("exam", 30),
    ],
)
def test_total_score_accepts_each_component_at_zero(component, maximum):
    """
    Every score component has zero as a valid lower boundary.
    """
    values = {
        "attendance": 0,
        "lab": 0,
        "quiz1": 0,
        "quiz2": 0,
        "exam": 0,
    }

    result = total_score(
        values["attendance"],
        values["lab"],
        values["quiz1"],
        values["quiz2"],
        values["exam"],
    )

    assert result == 0


@pytest.mark.parametrize(
    ("component", "invalid_value"),
    [
        ("attendance", float("nan")),
        ("attendance", float("inf")),
        ("attendance", float("-inf")),
        ("lab", float("nan")),
        ("lab", float("inf")),
        ("lab", float("-inf")),
        ("quiz1", float("nan")),
        ("quiz1", float("inf")),
        ("quiz1", float("-inf")),
        ("quiz2", float("nan")),
        ("quiz2", float("inf")),
        ("quiz2", float("-inf")),
        ("exam", float("nan")),
        ("exam", float("inf")),
        ("exam", float("-inf")),
    ],
)
def test_total_score_rejects_non_finite_component_values(
    component, invalid_value
):
    """
    Non-finite values must not bypass range validation.
    In particular, NaN can otherwise propagate into the returned total.
    """
    values = {
        "attendance": 0,
        "lab": 0,
        "quiz1": 0,
        "quiz2": 0,
        "exam": 0,
    }

    values[component] = invalid_value

    with pytest.raises(ValueError):
        total_score(
            values["attendance"],
            values["lab"],
            values["quiz1"],
            values["quiz2"],
            values["exam"],
        )


@pytest.mark.parametrize(
    ("base", "increment"),
    [
        ((1, 10, 2, 3, 10), 1),
        ((5, 20, 5, 5, 15), 2),
        ((8, 30, 8, 8, 20), 0.5),
    ],
)
def test_total_score_increases_by_exact_component_increment(
    base, increment
):
    """
    The total is defined as the sum of five independent components.
    Increasing one component by a valid amount must increase the
    total by exactly that amount.
    """
    original = total_score(*base)

    modified = list(base)
    modified[0] += increment

    updated = total_score(*modified)

    assert updated == pytest.approx(original + increment)


@pytest.mark.parametrize(
    "values",
    [
        (1, 10, 2, 3, 10),
        (5, 20, 5, 5, 15),
        (8, 30, 8, 8, 20),
    ],
)
def test_total_score_is_invariant_under_quiz_permutation(values):
    """
    Addition is commutative. Reordering score components must not
    change the sum, provided the corresponding component limits
    remain satisfied.
    """
    att, lab, quiz1, quiz2, exam = values

    original = total_score(att, lab, quiz1, quiz2, exam)

    swapped = total_score(att, lab, quiz2, quiz1, exam)

    assert original == swapped


# ============================================================
# 5. Cross-function integration tests
# ============================================================

@pytest.mark.parametrize(
    ("scores", "credits", "violation", "expected_scholarship"),
    [
        ([95, 95, 95], 15, False, 100),
        ([85, 85, 85], 12, False, 50),
        ([75, 75, 75], 12, False, 0),
        ([55, 55, 55], 15, False, 0),
        ([95, 95, 95], 15, True, 0),
    ],
)
def test_integration_grade_calculation_and_scholarship_eligibility(
    scores, credits, violation, expected_scholarship
):
    """
    Tests the complete data flow:
    numerical scores -> GPA -> scholarship eligibility.
    """
    calculated_gpa = gpa(scores)

    result = scholarship(
        calculated_gpa,
        credits,
        violation,
    )

    assert result == expected_scholarship


@pytest.mark.parametrize(
    ("components", "expected_gpa"),
    [
        ((10, 40, 10, 10, 30), 4.0),
        ((8, 30, 8, 8, 24), 2.0),
        ((7, 20, 7, 7, 19), 1.0),
        ((6, 10, 6, 6, 12), 0.0),
        ((0, 0, 0, 0, 0), 0.0),
    ],
)
def test_integration_total_score_to_gpa(components, expected_gpa):
    """
    Verifies that total_score output can be passed to gpa
    and produces the expected grade-point result.
    """
    score = total_score(*components)

    calculated_gpa = gpa([score])

    assert calculated_gpa == pytest.approx(expected_gpa)