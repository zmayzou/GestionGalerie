from django.db import models
from django.contrib.auth.models import User

class Comment(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    photo = models.ForeignKey(
        'Photo.Photo',
        on_delete=models.CASCADE
    )

    content = models.TextField()

    createdAt = models.DateTimeField(auto_now_add=True)