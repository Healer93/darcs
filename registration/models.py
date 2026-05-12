from django.db import models

# Create your models here.
class Registration(models.Model):
    photo = models.ImageField(blank=True, null=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    othernames = models.CharField(max_length=100, blank=True, null=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=50)
    nationality = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    residentialaddress = models.CharField(max_length=255)
    id_type = models.CharField(max_length=50)
    id_number = models.CharField(max_length=50, unique=True)
    id_expiry_date = models.DateField()
    property_type = models.CharField(max_length=100)
    property_location = models.CharField(max_length=100)
    property_number = models.CharField(max_length=50, unique=True)
    monthly_amount = models.IntegerField()
    date_of_commencement = models.DateField()
    emergency_contact_name = models.CharField(max_length=100)
    emergency_contact_phone = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
    

class Payment(models.Model):
    year = models.IntegerField()
    month = models.CharField(max_length=50)
    property_number = models.CharField(max_length=50)
    amount_due = models.IntegerField()
    amount_paid = models.IntegerField()
    payment_date = models.DateField(null=True, blank=True)
    receipt_number = models.CharField(max_length=250)

    def __str__(self):
        return f"{self.property_number} {self.year}"
    

class Property(models.Model):
    property_number = models.CharField(max_length=50, unique=True)
    property_type = models.CharField(max_length=100)
    property_location = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.property_number} {self.status}"