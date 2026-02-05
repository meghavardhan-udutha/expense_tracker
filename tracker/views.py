from django.shortcuts import render, redirect
from .models import Expense

# Create your views here.


def index(request):
    expense = Expense.objects.all().order_by('-expense_date')
    context = {
        'expense' : expense
    }
    return render(request, 'index.html', context)

def add(request):
    return render(request, 'add.html')

def add_expense(request):
    amount = request.POST.get('amount')
    category = request.POST.get('category')
    date = request.POST.get('date')
    Expense.objects.create(amount=amount, category = category, expense_date = date)
    return redirect('index')