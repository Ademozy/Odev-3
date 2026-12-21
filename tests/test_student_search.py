"""find_student için birim testleri."""

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_first_student_by_exact_number():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}