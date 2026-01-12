from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def plantilla(request):
    return render(request, 'core/plantilla.html')

@login_required
def inicio(request):
    return render(request, 'core/inicio.html')
