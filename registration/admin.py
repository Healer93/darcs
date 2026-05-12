from django.contrib.auth.decorators import login_required
from .models import Registration, Payment, Property
from django.http import HttpResponse
from datetime import datetime
from django.contrib import admin, messages
from django.urls import path
from django.shortcuts import render, redirect
from django import forms
import csv
import io

@login_required
# Register your models here.
@admin.register(Registration)
class registrationAdmin(admin.ModelAdmin):
    list_display = (
        'photo',
        'firstname',
        'lastname',
        'othernames',
        'age',
        'gender',
        'nationality',
        'occupation',
        'phone',
        'email',
        'residentialaddress',
        'id_type',
        'id_number',
        'id_expiry_date',
        'property_type',
        'property_location',
        'property_number',
        'monthly_amount',
        'date_of_commencement',
        'emergency_contact_name',
        'emergency_contact_phone',
    
    )
    search_fields = ('firstname', 'lastname', 'property_number', 'id_number')
    list_filter = ('occupation', 'property_type')


    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                'upload-csv/',
                self.admin_site.admin_view(self.upload_tenant_CSV),
                name='registration_upload_csv',
            ),
        ]
        return custom_urls + urls


    change_list_template = "admin/registration_changelist.html"



    def upload_tenant_CSV(self, request):
        if request.method == "POST":
            form = CsvImportForm(request.POST, request.FILES)

            if form.is_valid():
                created_count = 0
                csv_file = request.FILES["csv_file"]

                if not csv_file.name.endswith(".csv"):
                    self.message_user(
                        request,
                        "File is not a CSV file.",
                        level=messages.ERROR
                    )
                    return redirect("..")

                file_data = csv_file.read().decode("utf-8")
                io_string = io.StringIO(file_data)
                reader = csv.reader(io_string)

                next(reader, None)  # skip header

                for row in reader:
                    row = [cell.strip() for cell in row]

                    if len(row) < 21:
                        continue

                    try:
                        age = int(row[4]) if row[4] else 0
                        monthly_amount = int(float(row[17])) if row[17] else 0

                        phone = str(int(float(row[8]))) if row[8] else ""
                        emergency_phone = str(int(float(row[20]))) if row[20] else ""

                        id_expiry_date = (
                            datetime.strptime(row[13], "%m/%d/%Y").date()
                            if row[13] else None
                        )

                        date_of_commencement = (
                            datetime.strptime(row[18], "%m/%d/%Y").date()
                            if row[18] else None
                        )

                        Registration.objects.create(
                            photo=None,  # CSV photo column is empty
                            firstname=row[1],
                            lastname=row[2],
                            othernames=row[3] if row[3] else None,
                            age=age,
                            gender=row[5],
                            nationality=row[6],
                            occupation=row[7],
                            phone=phone,
                            email=row[9],
                            residentialaddress=row[10],
                            id_type=row[11],
                            id_number=row[12],
                            id_expiry_date=id_expiry_date,
                            property_type=row[14],
                            property_location=row[15],
                            property_number=row[16],
                            monthly_amount=monthly_amount,
                            date_of_commencement=date_of_commencement,
                            emergency_contact_name=row[19],
                            emergency_contact_phone=emergency_phone,
                        )
                        created_count += 1

                    except Exception as e:
                        self.message_user(
                            request,
                            f"Skipped row {row}: {e}",
                            level=messages.WARNING
                        )

                self.message_user(
                    request,
                    f"{created_count} Tenants uploaded successfully."
                )
                return redirect("..")

            else:
                self.message_user(
                    request,
                    "Invalid form submission.",
                    level=messages.ERROR
                )
                return redirect("..")

        return redirect("..")

    def download_tenant_data(modeladmin, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="tenant_data.csv"'

        writer = csv.writer(response)
        writer.writerow([
            'photo',
            'firstname',
            'lastname',
            'othernames',
            'age',
            'gender',
            'nationality',
            'occupation',
            'phone',
            'email',
            'residentialaddress',
            'id_type',
            'id_number',
            'id_expiry_date',
            'property_type',
            'property_location',
            'property_number',
            'monthly_amount',
            'date_of_commencement',
            'emergency_contact_name',
            'emergency_contact_phone',
        ])


        for tenant in queryset:
            writer.writerow([
                tenant.photo,
                tenant.firstname,
                tenant.lastname,
                tenant.othernames,
                tenant.age,
                tenant.gender,
                tenant.nationality,
                tenant.occupation,
                tenant.phone,
                tenant.email,
                tenant.residentialaddress,
                tenant.id_type,
                tenant.id_number,
                tenant.id_expiry_date,
                tenant.property_type,
                tenant.property_location,
                tenant.property_number,
                tenant.monthly_amount,
                tenant.date_of_commencement,
                tenant.emergency_contact_name,
                tenant.emergency_contact_phone
            ])

        return response
    
    download_tenant_data.short_description = "Download Tenant CSV Data"
    actions = [download_tenant_data]



@admin.register(Property)
class Property(admin.ModelAdmin):
    list_display = (
        'property_number',
        'property_type',
        'property_location',
        'status'
    )



class CsvImportForm(forms.Form):
    csv_file = forms.FileField()



def parse_date(date_string):
    date_string = date_string.strip()
    
    formats = [
        "%Y-%m-%d",   # 2025-02-12
        "%m/%d/%Y",   # 2/12/2025
        "%d/%m/%Y",   # 12/2/2025
        "%d-%m-%Y",   # 12-02-2025
        "%m-%d-%Y",   # 02-12-2025
        "%B %d, %Y",  # February 12, 2025
        "%b %d, %Y",  # Feb 12, 2025
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_string, fmt).date()
        except ValueError:
            continue

    raise ValueError(f"Unsupported date format: {date_string}")


# This is the Payment Section

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'year',
        'month',
        'property_number',
        'amount_due',
        'amount_paid',
        'receipt_number',
        'payment_date'
    )

    search_fields = ('year', 'month', 'property_number')
    list_filter = ('year', 'month')

    
    change_list_template = "admin/payment_changelist.html"


    

    

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                'upload-csv/',
                self.admin_site.admin_view(self.upload_csv),
                name='registration_payment_upload_csv' 
            ),
        ]
        return custom_urls + urls
    

    def upload_csv(self, request):
        if request.method == "POST":
            form = CsvImportForm(request.POST, request.FILES)

            if form.is_valid():
                created_count = 0
                csv_file = request.FILES["csv_file"]

                if not csv_file.name.endswith(".csv"):
                    self.message_user(
                        request,
                        "File is not a CSV file.",
                        level=messages.ERROR
                    )
                    return redirect("..")

                file_data = csv_file.read().decode("utf-8")
                io_string = io.StringIO(file_data)
                reader = csv.reader(io_string)

                next(reader, None)  # safely skip header

                for row in reader:
                    row = [cell.strip() for cell in row]

                    if len(row) < 7:
                        continue

                    try:
                        Payment.objects.create(
                            year=int(row[0]),
                            month=row[1],
                            property_number=row[2],
                            amount_due=float(row[3]),
                            amount_paid=float(row[4]),
                            receipt_number=row[5],
                            payment_date=parse_date(row[6]),
                        )
                        created_count += 1

                    except Exception as e:
                        self.message_user(
                            request,
                            f"Skipped row {row}: {e}",
                            level=messages.WARNING
                        )

                self.message_user(
                    request,
                    f"{created_count} payments uploaded successfully."
                )
                return redirect("..")

            else:
                self.message_user(
                    request,
                    "Invalid form submission.",
                    level=messages.ERROR
                )
                return redirect("..")

        return redirect("..")   
    

    def download_payment_template(modeladmin, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="payment_template.csv"'

        writer = csv.writer(response)
        writer.writerow([
            'year',
            'month',
            'property_number',
            'amount_due',
            'amount_paid',
            'receipt_number',
            'payment_date'
        ])

        for payment in queryset:
            writer.writerow([
                payment.year,
                payment.month,
                payment.property_number,
                payment.amount_due,
                payment.amount_paid,
                payment.receipt_number,
                payment.payment_date
            ])

        return response

    download_payment_template.short_description = "Download Payment CSV Template"
    actions = [download_payment_template]
