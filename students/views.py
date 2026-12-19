from django.shortcuts import render


def search(request):
    """İlk açılışta yönlendirme mesajı ile arama ekranını gösterir."""
    context = {
        "message": "Öğrenci numarası giriniz.",
        "student": None,
    }
    return render(request, "students/search.html", context)