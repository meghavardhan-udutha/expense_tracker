from django.urls import path
from .import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/',views.add, name='add'),

    #add expense
    path('addexpense/', views.add_expense, name='addexpense'),
]