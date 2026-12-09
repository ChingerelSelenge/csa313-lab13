
import pytest
from hypothesis import given, strategies as st

import calc


# 1. Output set property:
# letter_grade() нь зөвхөн A, B, C, D, F утгын аль нэгийг буцаана.
@given(score=st.floats(
    min_value=0,
    max_value=100,
    allow_nan=False,
    allow_infinity=False
))
def test_letter_grade_returns_valid_grade(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Error contract property:
# Оноо 0-100 мужийн гадна байвал ValueError үүсгэнэ.
@given(score=st.one_of(
    st.floats(max_value=-0.01, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100.01, allow_nan=False, allow_infinity=False)
))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. Range / invariant property:
# Хоосон биш жагсаалтын GPA үргэлж 0-4 хооронд байна.
@given(scores=st.lists(
    st.integers(min_value=0, max_value=100),
    min_size=1,
    max_size=30
))
def test_gpa_is_between_zero_and_four(scores):
    result = calc.gpa(scores)
    assert 0 <= result <= 4


# 4. Metamorphic property:
# Дүнгийн жагсаалтын дараалал өөрчлөгдсөн ч GPA өөрчлөгдөхгүй.
@given(scores=st.lists(
    st.integers(min_value=0, max_value=100),
    min_size=1,
    max_size=30
))
def test_gpa_is_order_independent(scores):
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


# 5. Error contract property:
# Хоосон жагсаалтад GPA тооцоход ValueError үүснэ.
def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


# 6. Invariant property:
# Зөрчилтэй оюутанд GPA, кредитээс үл хамааран тэтгэлэг 0 байна.
@given(
    gpa_val=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False
    ),
    credits=st.integers(min_value=0, max_value=40)
)
def test_scholarship_is_zero_when_violation(
    gpa_val, credits
):
    assert calc.scholarship(gpa_val, credits, True) == 0


# 7. Output set property:
# Тэтгэлгийн хэмжээ зөвхөн 0, 50, 70, 100 байна.
@given(
    gpa_val=st.floats(
        min_value=0,
        max_value=4,
        allow_nan=False,
        allow_infinity=False
    ),
    credits=st.integers(min_value=0, max_value=40),
    has_violation=st.booleans()
)
def test_scholarship_returns_valid_amount(
    gpa_val, credits, has_violation
):
    assert calc.scholarship(
        gpa_val, credits, has_violation
    ) in {0, 50, 70, 100}


# 8. Monotonic property:
# Кредит болон зөрчлийн төлөв ижил үед GPA өсөхөд
# тэтгэлгийн хэмжээ буурах ёсгүй.
@given(
    lower_gpa=st.integers(min_value=0, max_value=399),
    credits=st.integers(min_value=0, max_value=40)
)
def test_scholarship_is_monotonic_in_gpa(
    lower_gpa, credits
):
    gpa1 = lower_gpa / 100
    gpa2 = (lower_gpa + 1) / 100

    result1 = calc.scholarship(gpa1, credits, False)
    result2 = calc.scholarship(gpa2, credits, False)

    assert result2 >= result1


# 9. Range / invariant property:
# Хүчинтэй оноонуудын нийлбэр 0-100 хооронд байна.
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30)
)
def test_total_score_is_between_zero_and_hundred(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert 0 <= result <= 100


# 10. Error contract property:
# Лабораторийн оноо 40-өөс их байвал ValueError үүсэх ёстой.
# Энэ тест зориуд суулгасан алдааг илрүүлэхэд чиглэнэ.
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=41, max_value=60),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30)
)
def test_total_score_rejects_lab_above_40(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# 11. Error contract property:
# Лабораторийн оноо сөрөг байвал ValueError үүсэх ёстой.
@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=-5, max_value=-1),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30)
)
def test_total_score_rejects_negative_lab(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
