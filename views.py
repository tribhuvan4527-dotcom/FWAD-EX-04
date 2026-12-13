from django.shortcuts import render


def home(request):
    # show the timetable page
    return render(request, 'index.html')
