import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ============================================================
# 1. letter_grade() — Boundary-value and equivalence testing
# ============================================================

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (0.01, "F"),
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
def test_letter_grade_returns_correct_grade_for_valid_scores(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-0.01, -1, 100.01, 101],
)
def test_letter_grade_raises_value_error_for_out_of_range_scores(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    "score",
    [None, "90", "A", [], {}],
)
def test_letter_grade_rejects_invalid_input_types(score):
    with pytest.raises((TypeError, ValueError)):
        letter_grade(score)


def test_letter_grade_is_monotonically_non_decreasing():
    scores = [0, 30, 59.99, 60, 69.99, 70, 80, 90, 100]
    grade_order = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}

    grades = [grade_order[letter_grade(score)] for score in scores]

    assert grades == sorted(grades)


# ============================================================
# 2. gpa() — Equivalence partitions and exception contracts
# ============================================================

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([55], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 90, 90], 4.0),
        ([59, 59, 59], 0.0),
        ([100, 0], 2.0),
    ],
)
def test_gpa_calculates_correct_average(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores",
    [
        [],
        (),
    ],
)
def test_gpa_raises_value_error_for_empty_collections(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -1],
        [90, 101],
    ],
)
def test_gpa_raises_value_error_when_any_score_is_out_of_range(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        None,
        "90",
        [None],
        ["90"],
        [{}],
    ],
)
def test_gpa_rejects_invalid_input_types(scores):
    with pytest.raises((TypeError, ValueError)):
        gpa(scores)


def test_gpa_is_independent_of_score_order():
    scores = [95, 85, 75, 65]

    assert gpa(scores) == pytest.approx(gpa(scores[::-1]))


def test_gpa_is_unchanged_when_all_scores_are_duplicated():
    scores = [95, 85, 75]

    assert gpa(scores + scores) == pytest.approx(gpa(scores))


# ============================================================
# 3. scholarship() — Threshold and boundary-value testing
# ============================================================

@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (3.0, 12, False, 50),
        (2.99, 20, False, 0),
        (0, 0, False, 0),
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 12, True, 0),
    ],
)
def test_scholarship_returns_correct_amount_at_thresholds(
    gpa_val, credits, violation, expected
):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 15, 100),
        (3.8, 14.99, 70),
        (3.79, 15, 70),
        (3.4, 12, 70),
        (3.4, 11.99, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (2.99, 15, 0),
    ],
)
def test_scholarship_handles_values_around_all_thresholds(
    gpa_val, credits, expected
):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 12),
        (-1, 15),
        (4.01, 15),
        (5, 20),
        (3.5, -0.01),
        (3.5, -1),
    ],
)
def test_scholarship_raises_value_error_for_out_of_range_inputs(
    gpa_val, credits
):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation"),
    [
        (None, 15, False),
        ("3.8", 15, False),
        (3.8, None, False),
        (3.8, "15", False),
    ],
)
def test_scholarship_rejects_invalid_input_types(
    gpa_val, credits, violation
):
    with pytest.raises((TypeError, ValueError)):
        scholarship(gpa_val, credits, violation)


def test_scholarship_violation_always_overrides_eligibility():
    for gpa_val, credits in [
        (3.8, 15),
        (3.4, 12),
        (3.0, 0),
        (4.0, 30),
    ]:
        assert scholarship(gpa_val, credits, True) == 0


def test_scholarship_amount_never_decreases_when_gpa_increases():
    gpas = [0, 2.9, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]

    amounts = [
        scholarship(value, 15, False)
        for value in gpas
    ]

    assert amounts == sorted(amounts)


# ============================================================
# 4. total_score() — Boundary-value testing
# ============================================================

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
        (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
    ],
)
def test_total_score_calculates_correct_sum(
    att, lab, quiz1, quiz2, exam, expected
):
    assert total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    "lab",
    [40, 40.01, 41, 50, 50.01],
)
def test_total_score_enforces_exact_lab_maximum_of_40(lab):
    if lab == 40:
        assert total_score(0, lab, 0, 0, 0) == 40
    else:
        with pytest.raises(ValueError):
            total_score(0, lab, 0, 0, 0)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-0.01, 0, 0, 0, 0),
        (-1, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -0.01, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 0, -0.01, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 0, -0.01, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 10.01, 0, 0),
        (0, 0, 0, 10.01, 0),
        (0, 0, 0, 0, -0.01),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 30.01),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_raises_value_error_for_out_of_range_components(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (None, 0, 0, 0, 0),
        (0, None, 0, 0, 0),
        (0, 0, None, 0, 0),
        (0, 0, 0, None, 0),
        (0, 0, 0, 0, None),
        ("10", 0, 0, 0, 0),
        (0, "40", 0, 0, 0),
        (0, 0, "10", 0, 0),
        (0, 0, 0, "10", 0),
        (0, 0, 0, 0, "30"),
    ],
)
def test_total_score_rejects_invalid_input_types(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises((TypeError, ValueError)):
        total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (5, 20, 5, 5, 15),
        (10, 0, 10, 10, 0),
        (0, 40, 0, 0, 30),
        (2.5, 15.5, 7.5, 8.5, 20.5),
    ],
)
def test_total_score_result_is_always_between_zero_and_one_hundred(
    att, lab, quiz1, quiz2, exam
):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert 0 <= result <= 100


def test_total_score_is_monotonic_when_one_component_increases():
    baseline = total_score(5, 20, 5, 5, 15)
    increased = total_score(6, 20, 5, 5, 15)

    assert increased > baseline


def test_total_score_is_commutative_for_quiz_components():
    first = total_score(5, 20, 3, 8, 15)
    second = total_score(5, 20, 8, 3, 15)

    assert first == second


# ============================================================
# 5. Integration tests — Multiple functions working together
# ============================================================

@pytest.mark.parametrize(
    ("scores", "credits", "violation", "expected_gpa", "expected_scholarship"),
    [
        ([95, 92, 98], 15, False, 4.0, 100),
        ([85, 82, 88], 12, False, 3.0, 50),
        ([75, 72, 78], 12, False, 2.0, 0),
        ([95, 85, 75], 15, True, 3.0, 0),
    ],
)
def test_integration_gpa_and_scholarship(
    scores, credits, violation, expected_gpa, expected_scholarship
):
    calculated_gpa = gpa(scores)

    assert calculated_gpa == pytest.approx(expected_gpa)
    assert scholarship(calculated_gpa, credits, violation) == expected_scholarship


@pytest.mark.parametrize(
    ("components", "expected_grade"),
    [
        ((10, 40, 10, 10, 30), "A"),
        ((8, 30, 8, 8, 25), "C"),
        ((7, 25, 7, 7, 24), "C"),
        ((6, 20, 6, 6, 22), "D"),
        ((0, 10, 5, 5, 20), "F"),
    ],
)
def test_integration_total_score_and_letter_grade(components, expected_grade):
    score = total_score(*components)

    assert letter_grade(score) == expected_grade


def test_integration_total_score_gpa_and_scholarship():
    exam_scores = [
        total_score(10, 40, 10, 10, 30),
        total_score(9, 35, 9, 9, 27),
        total_score(8, 30, 8, 8, 24),
    ]

    calculated_gpa = gpa(exam_scores)

    assert calculated_gpa == pytest.approx(3.0)
    assert scholarship(calculated_gpa, 15, False) == 50