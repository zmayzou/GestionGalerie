from django.urls import path
from .views import CommentDelete

urlpatterns = [

    path(
        '<int:id>/delete/',
        CommentDelete.as_view(),
        name='comment_delete'
    ),

]