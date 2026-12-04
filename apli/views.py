from django.shortcuts import render


def inicio(request):
    return render(request, 'inicio.html')


def historia(request):
    return render(request, 'historia.html')


def xbox360(request):
    return render(request, 'xbox360.html')


def xboxone(request):
    return render(request, 'xboxone.html')


def seriesx(request):
    return render(request, 'seriesx.html')