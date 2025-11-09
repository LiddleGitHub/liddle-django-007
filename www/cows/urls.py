'''
cows urls
2025.10.27
'''
from django.urls import path
from . import views

#  path('items/<int:item_id>/', views.item_detail, name='item_detail'),

urlpatterns = [
    path('', views.cowsmain, name='cowsmain'),

    #path('cows/', views.cows, name='cows'),
    #path('cows/details/<int:id>', views.details, name='details'), # <li>...</li>

    path('cows/', views.all_cows, name='all_cows'),
    path('cow/<int:cow_id>', views.cow_details, name='cow_detail'),

    path('testing/', views.testing, name='testing'),
]