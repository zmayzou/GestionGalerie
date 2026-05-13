from django.db import models
from django.contrib.auth.models import User

class Album(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE
    )

    photos = models.ManyToManyField('Photo.Photo')

    shared_with = models.ManyToManyField(User,related_name='shared_albums',blank=True
    )

    name = models.CharField(max_length=100)

    PRIVACY_CHOICES = [
        ('public', 'Public'),
        ('private', 'Private'),
        ('shared', 'Shared'),
    ]

    privacy = models.CharField(
        max_length=20,
        choices=PRIVACY_CHOICES,
        default='public'
    )

    createdAt = models.DateTimeField(auto_now_add=True)
