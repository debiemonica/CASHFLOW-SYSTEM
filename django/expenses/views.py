from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User, Expense
from .serializers import UserSerializer, ExpenseSerializer
from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Sum

@api_view(['POST'])
def register(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=400)
    user = User.objects.create(
        username=username,
        password=make_password(password),
        email=email,
        total_money=0
    )
    return Response(UserSerializer(user).data, status=201)

@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    try:
        user = User.objects.get(username=username)
        if check_password(password, user.password):
            return Response(UserSerializer(user).data)
        return Response({'error': 'Invalid password'}, status=400)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)

@api_view(['GET', 'PUT'])
def user_detail(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)
    if request.method == 'GET':
        return Response(UserSerializer(user).data)
    if request.method == 'PUT':
        total_money = request.data.get('total_money')
        if total_money is not None:
            user.total_money = total_money
            user.save()
        return Response(UserSerializer(user).data)

@api_view(['GET', 'POST'])
def expenses(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)
    if request.method == 'GET':
        date = request.query_params.get('date')
        exp = Expense.objects.filter(user=user)
        if date:
            exp = exp.filter(date=date)
        exp = exp.order_by('-date', '-created_at')
        return Response(ExpenseSerializer(exp, many=True).data)
    if request.method == 'POST':
        amount = float(request.data.get('amount', 0))
        if user.total_money < amount:
            return Response({'error': 'Insufficient funds'}, status=400)
        expense = Expense.objects.create(
            user=user,
            amount=amount,
            category=request.data.get('category'),
            description=request.data.get('description', ''),
            date=request.data.get('date'),
        )
        user.total_money -= amount
        user.save()
        return Response(ExpenseSerializer(expense).data, status=201)

@api_view(['DELETE'])
def delete_expense(request, user_id, expense_id):
    try:
        user = User.objects.get(id=user_id)
        expense = Expense.objects.get(id=expense_id, user=user)
    except (User.DoesNotExist, Expense.DoesNotExist):
        return Response({'error': 'Not found'}, status=404)
    user.total_money += expense.amount
    user.save()
    expense.delete()
    return Response({'message': 'Deleted successfully'})

@api_view(['GET'])
def calendar_expenses(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)
    month = request.query_params.get('month')
    exp = Expense.objects.filter(user=user)
    if month:
        exp = exp.filter(date__startswith=month)
    by_date = {}
    for e in exp:
        d = str(e.date)
        if d not in by_date:
            by_date[d] = {'total': 0, 'count': 0}
        by_date[d]['total'] += float(e.amount)
        by_date[d]['count'] += 1
    return Response(by_date)

@api_view(['GET'])
def dashboard(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=404)
    expenses = Expense.objects.filter(user=user)
    total_spent = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    by_category = list(expenses.values('category').annotate(total=Sum('amount')))
    recent = ExpenseSerializer(expenses.order_by('-created_at')[:5], many=True).data
    return Response({
        'user': UserSerializer(user).data,
        'total_spent': total_spent,
        'remaining': float(user.total_money),
        'by_category': by_category,
        'recent_expenses': recent,
    })