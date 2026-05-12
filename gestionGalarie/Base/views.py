from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from .forms import RegisterForm
from Photo.models import Photo
from Album.models import Album
# Create your views here.
class homeView(View):

    def get(self, request):

        latest_photos = Photo.objects.all().order_by('-id')[:6]

        latest_albums = Album.objects.all().order_by('-id')[:3]

        return render(
            request,
            'base/home.html',
            {
                'latest_photos': latest_photos,
                'latest_albums': latest_albums
            }
        )

class UserLoginView(LoginView):
    template_name = 'base/login.html'


class UserLogoutView(LogoutView):
    pass

class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        return render(request, 'base/register.html', {'form': form})

    def post(self, request):
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

        return render(request, 'base/register.html', {'form': form})