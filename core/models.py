from django.db import models

class Alumni(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    batch = models.CharField(max_length=10)
    job = models.CharField(max_length=100)