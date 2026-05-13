from django import forms
from .models import Album
from Photo.models import Photo


class AlbumForm(forms.ModelForm):

    class Meta:

        model = Album

        fields = [
            'name',
            'privacy',
            'photos',
            'shared_with',
        ]

        widgets = {

            'privacy': forms.RadioSelect(),

            'photos': forms.CheckboxSelectMultiple(),

            'shared_with': forms.CheckboxSelectMultiple(),

        }

    def __init__(self, *args, **kwargs):

        user = kwargs.pop('user', None)

        super().__init__(*args, **kwargs)

        if user:

            self.fields['photos'].queryset = Photo.objects.filter(
                user=user
            )