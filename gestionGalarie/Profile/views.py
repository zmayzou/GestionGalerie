from django.shortcuts import render
from django.views import View
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from Photo.models import Photo
from Album.models import Album
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from .models import Profile
from .forms import ProfileForm

class UserProfile(View):

    def get(self, request, id):

        profile_user = get_object_or_404(
            User,
            id=id
        )

        photos = Photo.objects.filter(
            user=profile_user
        )

        albums = Album.objects.filter(
            user=profile_user
        )

        return render(
            request,
            'Profile/profile.html',
            {
                'profile_user': profile_user,
                'photos': photos,
                'albums': albums
            }
        )
class ProfileUpdate(LoginRequiredMixin, View):
    def get(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        form = ProfileForm(instance=profile)

        return render(request, 'Profile/profile_update.html', {'form': form})

    def post(self, request):
        profile, created = Profile.objects.get_or_create(user=request.user)
        form = ProfileForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            return redirect('profile', id=request.user.id)

        return render(request, 'Profile/profile_update.html', {'form': form})