from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('login/', views.login),
    path('user/<int:user_id>/', views.user_detail),
    path('user/<int:user_id>/expenses/', views.expenses),
    path('user/<int:user_id>/expenses/<int:expense_id>/', views.delete_expense),
    path('user/<int:user_id>/calendar/', views.calendar_expenses),
    path('user/<int:user_id>/dashboard/', views.dashboard),
]