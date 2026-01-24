from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

@login_required
def inicio_calendario(request):
    return render(request, 'calendario/inicio.html')

@login_required
def fullCalendar_mock_data(request):
    '''
    eventos = [
        {
            "id": 1,
            "title": "Reunión de equipo",
            "start": "2026-01-10T10:00:00",
            "end": "2026-01-10T11:30:00",
        },
        {
            "id": 2,
            "title": "Entrega de proyecto",
            "start": "2026-01-12",
            "allDay": True,
        },
        {
            "id": 3,
            "title": "Llamada con cliente",
            "start": "2026-01-15T16:00:00",
        },
    ]
    '''

    eventos = [
        {
            "id": 1,
            "title": "Reunión de equipo",
            "start": "2026-01-10",
        },
        {
            "id": 2,
            "title": "Entrega de proyecto",
            "start": "2026-01-12",
            "allDay": True,
        },
        {
            "id": 3,
            "title": "Llamada con cliente",
            "start": "2026-01-15",
        },
    ]

    return JsonResponse(eventos, safe=False)

@login_required
def fullCalendar_test(request):
    return render(request, "calendario/fullCalendar.html")
