from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_pilotos, name='lista_pilotos'),
    path('nou/', views.crear_piloto, name='crear_piloto'),
    path('editar/<int:pk>/', views.editar_piloto, name='editar_piloto'),
    path('borrar/<int:pk>/', views.borrar_piloto, name='borrar_piloto'),
]