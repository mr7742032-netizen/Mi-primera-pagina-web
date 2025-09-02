#blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('crear_post/', views.crear_post, name='crear_post'),
    path('crear_categoria/', views.crear_categoria, name='crear_categoria'),
    path('crear_autor/', views.crear_autor, name='crear_autor'),
    path('buscar_post/', views.buscar_post, name='buscar_post'),
    path('lista_posts/', views.lista_posts, name='lista_posts'),
    path('lista_categorias/', views.lista_c)
]