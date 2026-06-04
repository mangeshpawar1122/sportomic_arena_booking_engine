from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .logic import calculate_availability

def home(request):

    result = None

    if request.method == "POST":

        booked = request.POST.getlist("courts")

        result = calculate_availability(booked)

    return render(
        request,
        "booking/index.html",
        {"result": result}
    )