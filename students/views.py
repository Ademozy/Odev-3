from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    """Öğrenci numarasına göre arama yapar ve sonucu şablona aktarır."""
    query = request.GET.get("student_no", "")
    student = None

    if query == "":
        message = "Öğrenci numarası giriniz."
    else:
        student = find_student(STUDENTS, query)
        if student is not None:
            message = "Öğrenci bulundu."
        else:
            message = "Öğrenci bulunamadı."

    context = {
        "query": query,
        "message": message,
        "student": student,
    }
    return render(request, "students/search.html", context)