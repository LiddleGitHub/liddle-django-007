'''
app010 urls
2025.10.27
'''
from django.urls import include, path
from . import views

urlpatterns = [
    path('',        views.root, name='index'),

    path('testing/', views.testing, name='testing'),
]