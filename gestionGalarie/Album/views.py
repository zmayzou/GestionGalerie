from .forms import AlbumForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.shortcuts import render, get_object_or_404
from django.views import View
from .models import Album
from django.http import HttpResponseForbidden
from django.contrib import messages
from io import BytesIO
from django.http import HttpResponse
import os
import zipfile

class AlbumListe(View):
    def get(self, request):
        albums = Album.objects.all()
        return render(request, 'Album/album_list.html', {'albums': albums})


from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View

class AlbumDetail(View):

    def get(self, request, id):

        album = get_object_or_404(
            Album,
            id=id
        )

        # PUBLIC

        if album.privacy == 'public':

            return render(
                request,
                'Album/album_detail.html',
                {'album': album}
            )

        # PRIVATE

        if album.privacy == 'private':

            if request.user != album.user:

                messages.error(
                    request,
                    "This album is private."
                )

                return redirect(
                    'album_list'
                )

        # SHARED

        if album.privacy == 'shared':

            if (
                request.user != album.user
                and request.user not in album.shared_with.all()
            ):

                messages.error(
                    request,
                    "This album is shared only with selected users."
                )

                return redirect(
                    'album_list'
                )

        return render(
            request,
            'Album/album_detail.html',
            {'album': album}
        )
class AlbumCreate(LoginRequiredMixin, View):

    def get(self, request):
        form = AlbumForm(user=request.user)
        return render(request, 'Album/album_create.html', {'form': form})

    def post(self, request):
        form = AlbumForm(
            request.POST,
            user=request.user
            )

        if form.is_valid():
            album = form.save(commit=False)
            album.user = request.user
            album.save()
            form.save_m2m()
            messages.success(request, "Album uploaded successfully")
            return redirect('album_list')

        return render(request, 'Album/album_create.html', {'form': form})
    
class MyAlbums(LoginRequiredMixin, View):
    def get(self, request):
        albums = Album.objects.filter(user=request.user)
        return render(request, 'Album/my_albums.html', {'albums': albums})
    
class AlbumUpdate(LoginRequiredMixin, View):

    def get(self, request, id):
        album = get_object_or_404(Album, id=id, user=request.user)
        form = AlbumForm(
            instance=album,
            user=request.user
        )

        return render(request, 'Album/album_update.html', {'form': form})

    def post(self, request, id):
        album = get_object_or_404(Album, id=id, user=request.user)
        form = AlbumForm(
            request.POST,
            instance=album,
            user=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Album updated successfully")
            return redirect('my_albums')

        return render(request, 'Album/album_update.html', {'form': form})


class AlbumDelete(LoginRequiredMixin, View):

    def post(self, request, id):
        album = get_object_or_404(Album, id=id, user=request.user)
        album.delete()
        messages.success(request, "Album deleted successfully")
        return redirect('my_albums')
    
class AlbumDownload(View):

    def get(self, request, id):

        album = get_object_or_404(Album, id=id)

        zip_buffer = BytesIO()

        with zipfile.ZipFile(zip_buffer, "w") as zip_file:

            for photo in album.photos.all():

                if photo.image:

                    image_path = photo.image.path

                    image_name = os.path.basename(image_path)

                    zip_file.write(
                        image_path,
                        image_name
                    )

        zip_buffer.seek(0)

        response = HttpResponse(
            zip_buffer,
            content_type="application/zip"
        )

        response["Content-Disposition"] = f'attachment; filename="{album.name}.zip"'

        return response