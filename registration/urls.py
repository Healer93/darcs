from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.loginView, name='login'),        # root URL shows login page
    path('register_tenant/', views.register_tenant, name='home'),
    path('success/', views.success, name='success'),
    path('registration_success/', views.registration_success, name='registration-success'),
    path('logout', views.logoutView, name='logout'),
    path('payment/', views.make_payment, name='payment' ),
    path('viewpayments/', views.viewpayments, name='viewpayments'),
    path('viewtenants/', views.viewtenants, name='viewtenants'),
    path('dashboard/', views.dashboard, name='dashboard'),
]