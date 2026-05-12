from django.db import models
from django.contrib.auth.models import User

class Photo(models.Model):
    tags = models.ManyToManyField('Tag.Tag',blank=True)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    title = models.CharField(max_length=100)

    description = models.TextField()

    image = models.ImageField(upload_to='photos/')

    date = models.DateField()

    location = models.CharField(max_length=100)