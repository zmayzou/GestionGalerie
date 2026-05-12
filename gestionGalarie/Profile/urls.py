from django.urls import path
from .views import UserProfile,ProfileUpdate

urlpatterns = [

    path('<int:id>/',UserProfile.as_view(),name='profile'),
    path('edit/', ProfileUpdate.as_view(), name='profile_update'),
    ]