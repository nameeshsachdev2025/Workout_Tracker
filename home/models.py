from django.db import models
from django.contrib.auth.models import User

class Logs(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="logs")
    workout_type=models.CharField(max_length=100)
    reps=models.IntegerField(null=True, blank=True)
    sets=models.IntegerField(null=True, blank=True)
    duration=models.FloatField(null=True, blank=True)  # in minutes
    timestamp=models.DateTimeField(auto_now_add=True)#when object is created automatically set the time and date 

