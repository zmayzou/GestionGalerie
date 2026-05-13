from django.urls import path
from .views import AlbumListe, AlbumDetail,AlbumCreate,MyAlbums,AlbumUpdate,AlbumDelete,AlbumDownload

urlpatterns = [
    
    path('', AlbumListe.as_view(), name='album_list'),
    path('<int:id>/', AlbumDetail.as_view(), name='album_detail'),
    path('create/', AlbumCreate.as_view(), name='album_create'),
    path('myalbums/', MyAlbums.as_view(), name='my_albums'),
    path('<int:id>/edit/', AlbumUpdate.as_view(), name='album_update'),
    path('<int:id>/delete/', AlbumDelete.as_view(), name='album_delete'),
    path('<int:id>/download/', AlbumDownload.as_view(), name='album_download'),

]