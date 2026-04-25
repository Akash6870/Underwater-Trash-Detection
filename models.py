from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Waste_collection_agent(models.Model):
    USER_ID=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=225)
    gender=models.CharField(max_length=225)
    dob=models.CharField(max_length=225)
    email=models.EmailField(max_length=225)
    phone=models.CharField(max_length=225)
    photo=models.FileField(upload_to='waste_photo')
    place=models.CharField(max_length=225)
    district=models.CharField(max_length=225)
    state=models.CharField(max_length=225)
    pin=models.CharField(max_length=225)    

class Member(models.Model):
    USER_ID=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=225)
    gender=models.CharField(max_length=225)
    dob=models.CharField(max_length=225)
    email=models.EmailField(max_length=225)
    phone=models.CharField(max_length=225)
    photo=models.FileField(upload_to='member_photo')
    place=models.CharField(max_length=225)
    district=models.CharField(max_length=225)
    state=models.CharField(max_length=225)
    pin=models.CharField(max_length=225) 
    
class Complaint(models.Model):
    USER_ID=models.ForeignKey(Member,on_delete=models.CASCADE)
    Complaint=models.CharField(max_length=225)
    reply=models.CharField(max_length=225)
    date=models.CharField(max_length=225)
    status=models.CharField(max_length=225)

class Feedback(models.Model):
    MEMBER=models.ForeignKey(Member,on_delete=models.CASCADE)
    review=models.CharField(max_length=225)
    rating=models.CharField(max_length=225)
    date=models.CharField(max_length=225)

class Request(models.Model):
    MEMBER=models.ForeignKey(Member,on_delete=models.CASCADE)
    AGENT=models.ForeignKey(Waste_collection_agent,on_delete=models.CASCADE)
    description=models.CharField(max_length=225)
    file=models.FileField(upload_to='waste_request')
    status=models.CharField(max_length=100,default="pending")
    collected_status=models.CharField(max_length=100,default="pending")

class Trash(models.Model):
    MEMBER=models.ForeignKey(Member,on_delete=models.CASCADE)
    file=models.FileField(upload_to='trash')
    result=models.CharField(max_length=225)