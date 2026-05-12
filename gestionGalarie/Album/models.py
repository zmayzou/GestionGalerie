from django.db import models
from django.contrib.auth.models import User

class Album(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE
    )

    photos = models.ManyToManyField('Photo.Photo')

    shared_with = models.ManyToManyField(User,related_name='shared_albums',blank=True
    )

    name = models.CharField(max_length=100)

    privacy = models.CharField(max_length=50)

    createdAt = models.DateTimeField(auto_now_add=True)
