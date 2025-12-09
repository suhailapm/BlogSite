
from django.urls import path
from . import views

urlpatterns = [

    path('',views.createRegistration,name='register'),
    path('login/',views.login,name='login'),
    path('profile/',views.profile,name='profile'),
    path('update_user/<int:user_id>/',views.update_user,name='update_user'),
    path('logout/',views.logout,name='logout'),
path('update_password/<int:user_id>/',views.update_password,name='update_password'),
    path('blogdetails/',views.blogdetails,name='blogdetails'),
    path('post/',views.createpost,name='post'),
    path('update_post/<int:user_id>/',views.update_post,name='update_post'),
    path('post_details/<int:user_id>/',views.post_details,name='post_details'),
    path('delete_post/<int:user_id>/',views.post_delete,name='post_delete'),
    path('comment_post/',views.createComment,name='comment_post'),
    path('password/',views.createpassword,name='password'),
    path('comment_update/<int:user_id>/',views.comment_update,name='update_comment'),
    path('delete_comment/<int:user_id>/',views.delete_comment,name='delete_comment'),
    path('search_post/',views.search_blog,name='search_post'),



]