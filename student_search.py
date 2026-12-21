"""Öğrencilerin testlerden başlayarak tamamlayacağı arama işlevi."""


def find_student(students, student_no):
    """Numarası tam eşleşen öğrenci kaydını veya None döndürür."""
    if not student_no:
        return None

    for student in students:
        if student["student_no"] == student_no:
            return dict(student)

    return None