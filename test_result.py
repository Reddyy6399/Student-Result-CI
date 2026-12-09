
import pytest
from result import calculate_result

def test_calculate_result():
    result = calculate_result([80, 70, 90])
    assert result["total"] == 240
    assert result["average"] == 80
    assert result["status"] == "Pass"

def test_student_fail():
    result = calculate_result([80, 30, 90])
    assert result["status"] == "Fail"

def test_invalid_number_of_subjects():
    with pytest.raises(ValueError):
        calculate_result([80, 70])

def test_invalid_marks():
    with pytest.raises(ValueError):
        calculate_result([80, 120, 90])

def test_zero_marks():
    result = calculate_result([0, 0, 0])
    assert result["total"] == 0
    assert result["average"] == 0
    assert result["status"] == "Fail"
