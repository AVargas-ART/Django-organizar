from django.urls import path
from . import views

urlpatterns = [
    path('horarios/', views.lista_horarios, name='lista_horarios'),
]