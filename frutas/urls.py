from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_frutas, name='lista_frutas'),
    path('crear/', views.crear_fruta, name='crear_fruta'),
    path('editar/<int:id>/', views.editar_fruta, name='editar_fruta'),
    path('eliminar/<int:id>/', views.eliminar_fruta, name='eliminar_fruta'),
]
