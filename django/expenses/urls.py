from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'expenses', views.ExpenseViewSet)
router.register(r'budgets', views.BudgetViewSet)
router.register(r'bills', views.BillViewSet)
router.register(r'emergency-funds', views.EmergencyFundViewSet)
router.register(r'savings', views.SavingsViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', views.dashboard, name='dashboard'),
]