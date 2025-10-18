from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('categoria/<int:id>/', views.por_categoria, name='por_categoria'),
    path('producto/<int:id>/', views.detalle_producto, name='detalle_producto'),
]