from django.urls import path
from .views import PhotoListe ,PhotoDetail,PhotoCreate,MyPhotos,PhotoDelete,PhotoUpdate

urlpatterns = [
    path('',PhotoListe.as_view(),name='photo_list'),
    path('<int:id>/',PhotoDetail.as_view(),name='photo_detail'),
    path('create/',PhotoCreate.as_view(),name='photo_create'),
    path('myphotos/',MyPhotos.as_view(),name='my_photos'),
    path('<int:id>/delete/',PhotoDelete.as_view(),name='photo_delete'),
    path('<int:id>/edit/', PhotoUpdate.as_view(), name='photo_update'),
]