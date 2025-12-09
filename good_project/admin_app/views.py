from django.contrib import messages
from django.core.paginator import EmptyPage
from django.shortcuts import render, redirect

from user_app.models import UserProfile, Post, Comment


# Create your views here.
def profiles(request):
    profiles = UserProfile.objects.all()
    return render(request, 'admin/profiles.html', {'profiles': profiles})
def profile_delete(request, user_id):
    profiles = UserProfile.objects.get(id=user_id)

    if request.method == 'POST':
        profiles.delete()

        return redirect('profiles')
    return render(request, 'admin/profile_delete.html', {'profiles': profiles})
def posts_details(request, user_id):

    try:
        posts = Post.objects.get(id=user_id)
        return render(request, 'admin/posts_details.html', {'posts': posts})

    except:
            messages.error(request, 'Post not found')
    return render(request, 'admin/empty_post.html')





def posts_delete(request, user_id):
    posts = Post.objects.get(id=user_id)
    if request.method == 'POST':
        posts.delete()
        return redirect('profiles')
    return render(request, 'admin/posts_delete.html', {'posts': posts})

