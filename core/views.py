from django.http import HttpResponse, HttpRequest
from django.shortcuts import render


def error_404(request: HttpRequest, exception: Exception) -> HttpResponse:
    return render(request, "404.html", status=404)
