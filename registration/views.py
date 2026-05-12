import csv
import io
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from datetime import datetime, date
from django.utils import timezone
from .forms import TenantRegistrationForm, PaymentForm
from .models import Registration, Payment
from django.db.models import Q, Sum, Count
from django.db.models.functions import TruncMonth
import json


# Create your views here.

def loginView(request):
    if request.method=="POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user=authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            return redirect('home')
        
        else:
            messages.error(request, "Invalid login credentials")
            return redirect('login')
        

    return render(request, 'login.html')


def logoutView(request):

    logout(request)

    return redirect ('login')



def logoutView(request):
    
    logout(request)

    return redirect('login')

@login_required
def register_tenant(request):
    if request.method == 'POST':
        form = TenantRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('registration-success')
    else:
        form = TenantRegistrationForm()

    return render(request, 'index.html', {'form': form})


def success(request):
    return render(request, 'success.html')


def registration_success(request):
    return render(request, 'registration_success.html')


def make_payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = PaymentForm()

    return render(request, 'payment.html', {'form': form})


def viewpayments(request):
    payments = Payment.objects.all()
    total_payments = payments.count()

    year = request.GET.get('year')
    month = request.GET.get('month')
    property_number = request.GET.get('property_number')

    if year:
        payments = payments.filter(year=year)
        total_payments = payments.count()

    if month:
        payments = payments.filter(month__icontains=month)
        total_payments = payments.count()

    if property_number:
        payments = payments.filter(property_number__icontains=property_number)
        total_payments = payments.count()
        
    return render(request, 'viewpayments.html', {'payments': payments,
                                                 'total_payments': total_payments})



def viewtenants(request):
    tenants = Registration.objects.all()
    total_tenants = tenants.count()

    id_number = request.GET.get('id_number')
    property_number = request.GET.get('property_number')

    if id_number:
        tenants = tenants.filter(id_number__icontains=id_number)
        total_tenants = tenants.count()

    if property_number:
        tenants = tenants.filter(property_number__icontains=property_number)
        total_tenants = tenants.count()

    return render(request, 'viewtenants.html', {'tenants': tenants,'total_tenants':total_tenants})



def dashboard(request):
    current_year = date.today().year
    selected_year = request.GET.get("year")

    if selected_year:
        selected_year = int(selected_year)
    else:
        selected_year = current_year

    available_years = Payment.objects.dates('payment_date', 'year')

    year_filtered_payments = Payment.objects.filter(
        payment_date__year=selected_year
    )

    total_expected = year_filtered_payments.aggregate(
        total=Sum('amount_due')
    )['total'] or 0
    total_collected = year_filtered_payments.aggregate(
        total=Sum('amount_paid')
    )['total'] or 0
    difference = total_expected - total_collected
    total_tenants = Registration.objects.aggregate(total=Count('id_number'))['total'] or 0

    property_type_qs = (
        Registration.objects
        .values('property_type')
        .annotate(total=Count('id'))
        .order_by('property_type')
    )

    property_type_data = list(property_type_qs)

    monthly_qs = (
        Payment.objects
        .filter(payment_date__year=selected_year)
        .annotate(payment_month=TruncMonth('payment_date'))
        .values('payment_month')
        .annotate(total=Sum('amount_paid'))
        .order_by('payment_month')
    )

    monthly_dict = {
        item['payment_month'].month: float(item['total'])
        for item in monthly_qs
    }

    # Build full 12-month structure
    monthly_data = [
        {"month": month, "total": monthly_dict.get(month, 0)}
        for month in range(1, 13)
    ]

    context = {
        'property_type_data': json.dumps(property_type_data),
        'monthly_data': json.dumps(monthly_data),
        'selected_year': selected_year,
        'available_years': [d.year for d in available_years],
        'total_expected': total_expected,
        'total_collected': total_collected,
        'difference': difference,
        'total_tenants': total_tenants,
    }

    return render(request, 'dashboard.html', context)