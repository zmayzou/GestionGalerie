from django.shortcuts import render
# Create your views here.
from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Comment
from django.contrib import messages



class CommentDelete(LoginRequiredMixin, View):

    def post(self, request, id):

        comment = get_object_or_404(
            Comment,
            id=id,
            user=request.user
        )

        photo_id = comment.photo.id

        comment.delete()
        messages.success(request, "Comment deleted successfully")
        return redirect(
            'photo_detail',
            id=photo_id
        )