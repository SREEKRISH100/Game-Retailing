from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class UserReg(models.Model):
    first_name = models.CharField(max_length = 20)
    last_name = models.CharField(max_length = 20)
    contact = models.CharField(max_length = 20)
    email = models.EmailField()
    address = models.CharField(max_length = 50)
    user = models.ForeignKey(User,on_delete=models.CASCADE,null = True)

class LabReg(models.Model):
    name = models.CharField(max_length = 20)
    last_name = models.CharField(max_length = 20)
    contact = models.CharField(max_length = 20)
    email = models.EmailField()
    address = models.CharField(max_length = 50)
    proof = models.FileField(null = True)
    user = models.ForeignKey(User,on_delete=models.CASCADE,null = True)

class DeliveryReg(models.Model):
    first_name = models.CharField(max_length = 20)
    last_name = models.CharField(max_length = 20)
    contact = models.CharField(max_length = 20)
    email = models.EmailField()
    address = models.CharField(max_length = 50)
    proof = models.FileField()
    user = models.ForeignKey(User,on_delete=models.CASCADE,null = True)

class Products(models.Model):
    lab = models.ForeignKey(LabReg, on_delete=models.CASCADE)
    Name = models.CharField(max_length = 100)
    description = models.CharField(max_length = 200)
    ram = models.CharField(max_length = 50,null = True)
    storage = models.CharField(max_length = 50,null = True)
    proccesor = models.CharField(max_length = 50,null = True)
    gpu = models.CharField(max_length = 50,null = True)
    priceperday = models.IntegerField()
    status = models.CharField(max_length=50)
    image = models.FileField()
    
class Productbookings(models.Model):
    prod = models.ForeignKey(Products, on_delete=models.CASCADE)
    user = models.ForeignKey(UserReg,on_delete = models.CASCADE)
    deliv = models.ForeignKey(DeliveryReg,on_delete = models.CASCADE,null=True)
    fromdate = models.DateField()
    todate = models.DateField()
    totalamt = models.IntegerField()
    status = models.CharField(max_length=50)
    feed_status = models.BooleanField(null=True)
    deliv_status = models.CharField(max_length=50,default="Not delivered")
    date_added = models.DateField(auto_now_add=True,null=True)

class Pbstatus(models.Model):
    prodbookin = models.ForeignKey(Productbookings, on_delete=models.CASCADE)
    status = models.IntegerField()
    # 0 = requested
    # 1 = approved
    # 2 = paid
    # 3 = allocated
    # 4 = delivered
    # 5 = returned
    # 6 = feedback added
    # 7 = completed

class Payment(models.Model):
    date = models.DateField(auto_now_add = True)
    time = models.TimeField(auto_now = True)
    bookin = models.ForeignKey(Productbookings,on_delete = models.CASCADE,null=True)
    status = models.CharField(max_length=20,default="Succesfull")

class Feedback(models.Model):
    date = models.DateField(auto_now_add = True)
    time = models.TimeField(auto_now = True)
    bookin = models.ForeignKey(Productbookings,on_delete = models.CASCADE)
    message = models.CharField(max_length=200)

    
    # --------------------------------------------------------------------------------------


