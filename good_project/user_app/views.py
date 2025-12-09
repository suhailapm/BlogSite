from django import http
from django.contrib import messages, auth
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, update_session_auth_hash
from .forms import UserPic, passwordForm, postForm, commentForm
from .models import UserProfile, Post, Comment
from django.contrib.auth import authenticate, login, logout


# Create your views here.
def createRegistration(request):
        if request.method == 'POST':
            form = UserPic(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                return redirect('password')
        else:
            form = UserPic()
        return render(request, 'user/register.html', {'form': form})


def createpassword(request):
    if request.method == 'POST':
        form = passwordForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = passwordForm()
    return render(request, 'user/password.html', {'form': form})
def login(request):
    if request.method == "POST":
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = auth.authenticate(request, username=username, password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('blogdetails')

            else:
                messages.info(request, 'Username or password is incorrect')
                return redirect('login')


    return render(request,'user/login.html')


def profile(request):
    profile = UserProfile.objects.all()
    return render(request, 'user/profile.html', {'profile': profile})

def update_user(request,user_id):
    profile = UserProfile.objects.get(id=user_id)
    if request.method == 'POST':
        form = UserPic(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('blogdetails')
    else:
        form = UserPic(instance=profile)
    return render(request, 'user/update_user.html', {'form': form, 'profile': profile})
def logout(request):
    auth.logout(request)
    return redirect('login')
def update_password(request,user_id):
    password_profile = UserProfile.objects.get(id=user_id)
    if request.method == 'POST':
        form = passwordForm(request.POST, request.FILES, instance=password_profile)
        if form.is_valid():
            form.save()
            return redirect('blogdetails')
    else:
        form = passwordForm(instance=password_profile)
    return render(request, 'user/update_password.html', {'form': form, 'password_profile': password_profile})
def blogdetails(request):
    posts = Post.objects.all()
    comments = Comment.objects.all()
    paginator = Paginator(posts, 1)
    page_number = request.GET.get('page')
    try:
        page = paginator.get_page(page_number)
    except EmptyPage:
        page = paginator.page(page_number.num_pages)
    return render(request, 'user/blogdetails.html',{'posts':posts,'comments':comments,'page':page})

def createpost(request):

        if request.method == 'POST':
            form = postForm(request.POST, request.FILES)

            if form.is_valid():
                form.save()
                return redirect('blogdetails')
        else:
            form = postForm()
        return render(request, 'user/post.html', {'form': form})
def update_post(request,user_id):
    post_blog = Post.objects.get(id=user_id)
    if request.method == 'POST':
        form = postForm(request.POST,request.FILES,instance=post_blog)
        if form.is_valid():
            form.save()
            return redirect('blogdetails')
    else:
        form = postForm(instance=post_blog)
    return render(request, 'user/update_post.html', {'form': form, 'post': post_blog})
def post_details(request, user_id):
    post = Post.objects.get(id=user_id)
    return render(request, 'user/post_details.html', {'post': post})
def post_delete(request, user_id):
    post = Post.objects.get(id=user_id)
    if request.method == 'POST':
        post.delete()
        return redirect('blogdetails')
    return render(request, 'user/post_delete.html', {'post': post})

def createComment(request):
        comment=Comment.objects.all()
        if request.method == 'POST':
            form = commentForm(request.POST)

            if form.is_valid():
                form.save()
                return redirect('blogdetails')
        else:
            form = commentForm()
        return render(request, 'user/comment_post.html', {'form': form})
def comment_update(request,user_id):
    comment = Comment.objects.get(id=user_id)
    if request.method == 'POST':
        form = commentForm(request.POST, instance=comment)

        if form.is_valid():
            form.save()
            return redirect('blogdetails')
    else:
        form = commentForm(instance=comment)
    return render(request, 'user/update_comment.html', {'form': form})
def delete_comment(request,user_id):
    comment = Comment.objects.get(id=user_id)
    if request.method == 'POST':
        comment.delete()
        return redirect('blogdetails')
    return render(request, 'user/delete_comment.html', {'comment':comment})
def search_blog(request):
    query=None
    posts=None
    if 'q' in request.GET :
        query = request.GET['q']
        posts = Post.objects.filter(Q(title__icontains=query))
    else:
        posts =[]
    return render(request, 'user/search_blog.html', {'query': query, 'posts': posts})

