#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_0 = calc_.gpa(scores=[True])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_1 = calc_.scholarship(gpa_val=var_0, credits=2140.27, has_violation=var_0)
    assert var_1 == 0
    var_30 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_1)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x0eK\x1c!\xcc\x86\xcc\x9e\xe5\xc6\xe9\xaa")


def test_3():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_15 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_15 == 0


def test_4():
    var_48 = complex
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3514, credits=var_48, has_violation=70)


def test_5():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2939.97,
            lab=[],
            quiz1=set(),
            quiz2=lambda *args, **kwargs: [
                1669,
                "Оноо 0-100 хооронд байх ёстой: ACAШалгалт 0-30 хоорондAОноо 0-100 хооронд байх ёстой: ",
            ],
            exam=2669,
        )


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2, lab=3002, quiz1=set(), quiz2=(-958,), exam={723, "BCDCБуруу оролт"}
        )


def test_7():
    var_0 = dict
    with pytest.raises(ValueError):
        calc_.total_score(att=80, lab=10, quiz1=set(), quiz2=var_0, exam=var_0)


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-624)


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=-826.68,
            quiz1=-528.71,
            quiz2=True,
            exam=complex(980.7, -530.78),
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"U]\n\xc9\x96\xe2")


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"D\x9f\xdd\xf7\xad\xe5\xc2")


def test_12():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_15 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_15 == 0
    var_17 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-1672,
            credits=var_17,
            has_violation=complex(-2448.835152, -2515.657),
        )


def test_13():
    var_0 = calc_.gpa(scores=[0, 1])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_15 = calc_.scholarship(gpa_val=var_0, credits=695.72, has_violation=complex)
    assert var_15 == 0


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=False, credits=-2728, has_violation=complex(372.93, -1851.7)
        )


def test_15():
    var_0 = calc_.gpa(scores=[True])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_30 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_16():
    var_0 = calc_.gpa(scores=[True])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_30 = tuple
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=1377, quiz2=var_30, exam=var_0)


def test_17():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1079.99)


def test_18():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_1 = calc_.scholarship(gpa_val=3.0, credits=var_0, has_violation=0)
    assert var_1 == 50


def test_19():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_1 = calc_.scholarship(gpa_val=3.0, credits=var_0, has_violation=0)
    assert var_1 == 50
    var_30 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_30 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=True, quiz1=var_0, quiz2=var_1, exam=var_30)


def test_20():
    var_0 = calc_.gpa(scores=[True])
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-1415.21, quiz2=repr, exam=None)


def test_21():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_0, quiz1=var_0, quiz2=-319, exam=())
