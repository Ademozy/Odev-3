"""find_student için birim testleri."""

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_first_student_by_exact_number():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}

def test_s3_find_second_student_not_hardcoded():
    result = find_student(STUDENTS, "20260002")

    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}

def test_s4_unknown_student_returns_none():
    result = find_student(STUDENTS, "99999999")

    assert result is None

def test_s5_partial_number_returns_none():
    result = find_student(STUDENTS, "2026")

    assert result is None


def test_s6_empty_string_returns_none():
    result = find_student(STUDENTS, "")

    assert result is None

import copy


def test_s8_search_does_not_mutate_source_records_or_order():
    original_snapshot = copy.deepcopy(STUDENTS)

    first_call = find_student(STUDENTS, "02026004")
    second_call = find_student(STUDENTS, "02026004")

    assert first_call == {"student_no": "02026004", "full_name": "Oğuz Eren"}
    assert second_call == first_call
    assert STUDENTS == original_snapshot

    # Dönen sözlük üzerinde yapılan değişiklik kaynak veriyi etkilememeli
    first_call["full_name"] = "Değiştirilmiş İsim"
    assert STUDENTS == original_snapshot

def test_e1_trims_surrounding_whitespace_and_handles_whitespace_only():
    assert find_student(STUDENTS, "  20260001  ") == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }
    assert find_student(STUDENTS, "   ") is None