"""Öğrencilerin testlerden başlayarak tamamlayacağı arama işlevi."""


def find_student(students, student_no):
    """Numarası tam eşleşen öğrenci kaydını veya None döndürür."""
    if not isinstance(student_no, str):
        return None

    cleaned_no = student_no.strip()
    if not cleaned_no:
        return None

    for student in students:
        if student["student_no"] == cleaned_no:
            return dict(student)

    return None