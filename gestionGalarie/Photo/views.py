from django.shortcuts import render , get_object_or_404
from .models import Photo
from django.views import View
from Comment.forms import CommentForm
from Comment.models import Comment
from .forms import PhotoForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.core.paginator import Paginator
from django.contrib import messages


class PhotoListe(View):

    def get(self, request):

        query = request.GET.get('q')
        tag = request.GET.get('tag')

        photos_list = Photo.objects.all()

        if query:
            photos_list = photos_list.filter(
                title__icontains=query
            )

        if tag:
            photos_list = photos_list.filter(
                tags__name=tag
            )

        paginator = Paginator(
            photos_list,
            6
        )

        page_number = request.GET.get('page')

        photos = paginator.get_page(page_number)

        return render(
            request,
            'Photo/photo_list.html',
            {
                'photos': photos,
                'query': query,
                'tag': tag
            }
        )

class PhotoDetail(LoginRequiredMixin,View):
    def get(self,request,id):
        photo = get_object_or_404(Photo,id=id)
        form = CommentForm()
        return render(request,'Photo/photo_detail.html',{'photo':photo,'form':form})

    def post(self, request, id):

        photo = get_object_or_404(Photo, id=id)

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.user = request.user

            comment.photo = photo

            comment.save()
            messages.success(request, "Comment successfully")
        return redirect('photo_detail', id=photo.id)
    
class PhotoCreate(LoginRequiredMixin, View):

    def get(self, request):

        form = PhotoForm()

        return render(
            request,'Photo/photo_create.html',{'form': form})

    def post(self, request):

        form = PhotoForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            photo = form.save(commit=False)

            photo.user = request.user

            photo.save()

            form.save_m2m()
            messages.success(request, "Photo uploaded successfully")
            return redirect('photo_list')

        return render(request,'Photo/photo_create.html',{'form': form})
    
class MyPhotos(LoginRequiredMixin, View):

    def get(self, request):

        photos = Photo.objects.filter(user=request.user)

        return render(
            request,
            'Photo/my_photos.html',
            {'photos': photos}
        )

class PhotoDelete(LoginRequiredMixin, View):

    def post(self, request, id):

        photo = get_object_or_404(Photo, id=id, user=request.user)

        photo.delete()
        messages.success(request, "Photo deleted successfully")
        return redirect('my_photos')
    
class PhotoUpdate(LoginRequiredMixin, View):

    def get(self, request, id):
        photo = get_object_or_404(Photo, id=id, user=request.user)
        form = PhotoForm(instance=photo)

        return render(request, 'Photo/photo_update.html', {'form': form})

    def post(self, request, id):
        photo = get_object_or_404(Photo, id=id, user=request.user)

        form = PhotoForm(request.POST, request.FILES, instance=photo)

        if form.is_valid():
            form.save()
            messages.success(request, "Photo Updated successfully")
            return redirect('my_photos')

        return render(request, 'Photo/photo_update.html', {'form': form})
    
