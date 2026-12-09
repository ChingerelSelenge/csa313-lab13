import itertools

import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.99, "B"),
        (89, "B"),
        (80, "B"),
        (79.99, "C"),
        (75, "C"),
        (70, "C"),
        (69.99, "D"),
        (65, "D"),
        (60, "D"),
        (59.99, "F"),
        (30, "F"),
        (1, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([89.99], 3.0),
        ([80], 3.0),
        ([79.99], 2.0),
        ([70], 2.0),
        ([69.99], 1.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([100, 0], 2.0),
        ([95, 85, 75, 65, 55], 2.0),
        ([90, 90, 80], (4 + 4 + 3) / 3),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([60, 70], 1.5),
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [90, 101], [-0.01, 80], [50, 80, 100.5]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [[0], [100], [59.99, 90], [10, 20, 30, 95], [89.99, 79.99, 69.99, 59.99]],
)
def test_gpa_result_within_0_and_4(scores):
    assert 0 <= gpa(scores) <= 4


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100% tier boundaries
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 20, False, 100),
        (3.8, 14, False, 70),      # credits just below 15 -> falls to 70% tier
        (3.79, 15, False, 70),     # gpa just below 3.8 -> falls to 70% tier
        # 70% tier boundaries
        (3.7, 12, False, 70),
        (3.4, 12, False, 70),
        (3.4, 14, False, 70),
        (3.4, 11, False, 50),      # credits just below 12 -> 50% tier
        (3.39, 12, False, 50),     # gpa just below 3.4 -> 50% tier
        # 50% tier boundaries (credits irrelevant)
        (3.0, 0, False, 50),
        (3.0, 15, False, 50),
        (3.2, 3, False, 50),
        (3.8, 0, False, 50),
        # no scholarship
        (2.99, 15, False, 0),
        (2.0, 20, False, 0),
        (0, 0, False, 0),
        (0.0, 30, False, 0),
        # violations always give 0
        (4.0, 15, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 0, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_valid(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (-1, 15),
        (4.01, 15),
        (5, 15),
        (3.5, -1),
        (3.5, -0.01),
        (-1, -1),
    ],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input_raises(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, violation)


@pytest.mark.parametrize(
    "gpa_val, credits, violation",
    list(itertools.product([0, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0], [0, 11, 12, 14, 15, 30], [False, True])),
)
def test_scholarship_returns_only_known_amounts(gpa_val, credits, violation):
    assert scholarship(gpa_val, credits, violation) in {0, 50, 70, 100}


# ---------------------------------------------------------------------------
# total_score: valid inputs
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((5, 20, 5, 5, 15), 50),
        ((9, 39, 9, 9, 29), 95),
        ((1, 1, 1, 1, 1), 5),
        ((7.5, 33.5, 8.5, 9.0, 21.5), 80.0),
    ],
)
def test_total_score_valid(args, expected):
    assert total_score(*args) == pytest.approx(expected)


# ---------------------------------------------------------------------------
# total_score: laboratory score must be between 0 and 40
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("lab", [0, 0.01, 1, 20, 39, 39.99, 40])
def test_total_score_lab_valid_range(lab):
    assert total_score(0, lab, 0, 0, 0) == pytest.approx(lab)


@pytest.mark.parametrize("lab", [40.01, 41, 45, 49, 50, 50.01, 100])
def test_total_score_lab_above_40_raises(lab):
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)


@pytest.mark.parametrize("lab", [-0.01, -1, -40, -100])
def test_total_score_lab_negative_raises(lab):
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)


def test_total_score_lab_above_40_would_break_100_cap():
    # With every other component at its max, lab=41 would give 101 > 100.
    with pytest.raises(ValueError):
        total_score(10, 41, 10, 10, 30)


# ---------------------------------------------------------------------------
# total_score: other components, boundaries and invalid values
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("att", [-0.01, -1, 10.01, 11, 100])
def test_total_score_attendance_out_of_range_raises(att):
    with pytest.raises(ValueError):
        total_score(att, 20, 5, 5, 15)


@pytest.mark.parametrize("quiz1", [-0.01, -1, 10.01, 11, 50])
def test_total_score_quiz1_out_of_range_raises(quiz1):
    with pytest.raises(ValueError):
        total_score(5, 20, quiz1, 5, 15)


@pytest.mark.parametrize("quiz2", [-0.01, -1, 10.01, 11, 50])
def test_total_score_quiz2_out_of_range_raises(quiz2):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, quiz2, 15)


@pytest.mark.parametrize("exam", [-0.01, -1, 30.01, 31, 100])
def test_total_score_exam_out_of_range_raises(exam):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, 5, exam)


@pytest.mark.parametrize("att", [0, 10])
@pytest.mark.parametrize("quiz1", [0, 10])
@pytest.mark.parametrize("quiz2", [0, 10])
@pytest.mark.parametrize("exam", [0, 30])
def test_total_score_boundary_combinations_sum(att, quiz1, quiz2, exam):
    assert total_score(att, 40, quiz1, quiz2, exam) == att + 40 + quiz1 + quiz2 + exam


# ---------------------------------------------------------------------------
# total_score: result is ALWAYS within 0..100 for valid inputs
# ---------------------------------------------------------------------------
_ATT = [0, 5, 10]
_LAB = [0, 20, 40]
_QUIZ = [0, 5, 10]
_EXAM = [0, 15, 30]


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    list(itertools.product(_ATT, _LAB, _QUIZ, _QUIZ, _EXAM)),
)
def test_total_score_always_between_0_and_100(att, lab, quiz1, quiz2, exam):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


def test_total_score_max_is_exactly_100():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_min_is_exactly_0():
    assert total_score(0, 0, 0, 0, 0) == 0


# ---------------------------------------------------------------------------
# Integration: total_score -> letter_grade -> gpa -> scholarship
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "args, expected_letter",
    [
        ((10, 40, 10, 10, 30), "A"),
        ((9, 36, 9, 9, 27), "A"),   # 90
        ((9, 35, 9, 9, 27), "B"),   # 89
        ((8, 32, 8, 8, 24), "B"),   # 80
        ((0, 0, 0, 0, 0), "F"),
    ],
)
def test_total_score_feeds_letter_grade(args, expected_letter):
    assert letter_grade(total_score(*args)) == expected_letter


def test_full_pipeline_top_student_gets_full_scholarship():
    scores = [total_score(10, 40, 10, 10, 30), total_score(9, 36, 9, 9, 27)]
    assert scholarship(gpa(scores), 15, False) == 100