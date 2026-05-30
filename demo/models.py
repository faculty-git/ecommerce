from django.db import models
import datetime
# Create your models here.
class Tasks(models.Model):
    task_id = models.CharField(max_length=255,primary_key=True)
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    created = models.DateField(default=datetime.date.today)

'''To provide custom table name'''
class Meta:
    db_table="tasks"