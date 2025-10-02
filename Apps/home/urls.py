
from django.urls import path
from . import views

urlpatterns = [
    path('ver/<int:id>/', views.ver_estudiante, name='ver_estudiante'),

    path('', views.index, name='index'),
    path('lista/', views.lista_estudiantes, name='lista_estudiantes'),
    path('nuevo/', views.nuevo_estudiante, name='nuevo_estudiante'),
    path('editar/<int:id>/', views.editar_estudiante, name='editar_estudiante'),
    path('eliminar/<int:id>/', views.eliminar_estudiante, name='eliminar_estudiante'),
    path('lista_publicaciones/', views.lista_publicaciones, name='lista_publicaciones'),
    path('nueva_publicacion/', views.nueva_publicacion, name='nueva_publicacion'),
]
