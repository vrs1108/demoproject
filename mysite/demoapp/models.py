from django.db import models

class Questions(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

class studentInfo(models.Model):
    studentName = models.CharField(max_length=200)
    studentMobileNo = models.CharField(max_length=10)
    studentBranchName = models.CharField(max_length=100)
    studentCollegeName = models.CharField(max_length=200)


# Create your models here.
