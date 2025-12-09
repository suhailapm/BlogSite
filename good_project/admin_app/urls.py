from django.urls import path

from admin_app import views

urlpatterns = [
path('profiles/',views.profiles,name='profiles'),
    path('profile_delete/<int:user_id>/',views.profile_delete,name='profile_delete'),
path('posts_details/<int:user_id>/',views.posts_details,name='posts_details'),
path('posts_delete/<int:user_id>/',views.posts_delete,name='posts_delete'),
]