from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('historia/', views.historia, name='historia'),
    path('xbox-360/', views.xbox360, name='xbox360'),
    path('xbox-one/', views.xboxone, name='xboxone'),
    path('xbox-series-x/', views.seriesx, name='seriesx'),
]