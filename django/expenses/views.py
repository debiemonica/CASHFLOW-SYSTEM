from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Expense, Budget, Bill, EmergencyFund, Savings
from .serializers import ExpenseSerializer, BudgetSerializer, BillSerializer, EmergencyFundSerializer, SavingsSerializer
from django.db.models import Sum
import datetime

class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer

class BudgetViewSet(viewsets.ModelViewSet):
    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer

class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = BillSerializer

class EmergencyFundViewSet(viewsets.ModelViewSet):
    queryset = EmergencyFund.objects.all()
    serializer_class = EmergencyFundSerializer

class SavingsViewSet(viewsets.ModelViewSet):
    queryset = Savings.objects.all()
    serializer_class = SavingsSerializer

@api_view(['GET'])
def dashboard(request):
    user_id = request.query_params.get('user_id', 1)
    today = datetime.date.today()
    current_month = today.strftime('%Y-%m')

    expenses = Expense.objects.filter(user_id=user_id, date__startswith=current_month)
    total_expenses = expenses.aggregate(Sum('amount'))['amount__sum'] or 0

    budget = Budget.objects.filter(user_id=user_id, month=current_month).first()
    monthly_limit = budget.monthly_limit if budget else 0
    remaining = monthly_limit - total_expenses

    emergency = EmergencyFund.objects.filter(user_id=user_id).aggregate(Sum('amount'))['amount__sum'] or 0
    savings = Savings.objects.filter(user_id=user_id).aggregate(Sum('amount'))['amount__sum'] or 0

    by_category = expenses.values('category').annotate(total=Sum('amount'))

    upcoming_bills = Bill.objects.filter(user_id=user_id, is_paid=False, due_date__gte=today).order_by('due_date')[:5]

    return Response({
        'total_expenses': total_expenses,
        'monthly_limit': monthly_limit,
        'remaining_budget': remaining,
        'emergency_fund': emergency,
        'savings': savings,
        'expenses_by_category': list(by_category),
        'upcoming_bills': BillSerializer(upcoming_bills, many=True).data,
    })