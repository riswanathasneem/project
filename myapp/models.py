from django.db import models
from django.contrib.auth.models import User

class user_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phoneno=models.BigIntegerField()
    email=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.BigIntegerField()

class Expert_table(models.Model):
    LOGIN=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    photo=models.FileField()
    gender=models.CharField(max_length=100)
    Dob=models.DateField()
    Experience=models.CharField(max_length=100)
    phoneno=models.BigIntegerField()
    email=models.CharField(max_length=100)
    ststus=models.CharField(max_length=100)

class Auction_table(models.Model):
    EXPERT=models.ForeignKey(Expert_table,on_delete=models.CASCADE)
    painting=models.FileField()
    details=models.TextField()
    base_price=models.BigIntegerField()
    ending_date=models.DateField()
    date=models.DateField()
    ststus=models.CharField(max_length=100)


class biding_table(models.Model):
    Auction=models.ForeignKey(Auction_table,on_delete=models.CASCADE)
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    Amount=models.BigIntegerField()
    date = models.DateField()
    ststus = models.CharField(max_length=100)


class feedback_table(models.Model):
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    EXPERT=models.ForeignKey(Expert_table,on_delete=models.CASCADE)
    feedback=models.CharField(max_length=100)
    rating=models.FloatField()
    date = models.DateField()

class complaint_table(models.Model):
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    EXPERT = models.ForeignKey(Expert_table, on_delete=models.CASCADE)
    complaint=models.CharField(max_length=100)
    reply=models.TextField()
    date = models.DateField()

class works_table(models.Model):
    EXPERT = models.ForeignKey(Expert_table, on_delete=models.CASCADE)
    work=models.CharField(max_length=100)
    date= models.DateField()
    details=models.TextField()
    art_style=models.CharField(max_length=100)

class class_schedule(models.Model):
    EXPERT = models.ForeignKey(Expert_table, on_delete=models.CASCADE)
    date = models.DateField()
    from_time = models.TimeField(max_length=100,default='')
    To_time = models.TimeField(max_length=100,default='')
    location = models.CharField(max_length=100,default='')

class work_request_table(models.Model):
    USER=models.ForeignKey(user_table, on_delete=models.CASCADE)
    EXPERT = models.ForeignKey(Expert_table, on_delete=models.CASCADE)
    photo=models.FileField()
    details=models.TextField()
    price=models.BigIntegerField()
    ststus = models.CharField(max_length=100)


class class_request_table(models.Model):
    USER= models.ForeignKey(user_table, on_delete=models.CASCADE)
    EXPERT = models.ForeignKey(Expert_table, on_delete=models.CASCADE)
    request = models.CharField(max_length=100)
    ststus = models.CharField(max_length=100)
    date = models.DateField()








