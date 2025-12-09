from django import forms
from .models import UserProfile, Post, Comment


class UserPic(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['picture','username','first_name','last_name','email','contact_number']

class passwordForm(forms.ModelForm):
    class Meta:
        model=UserProfile
        fields=['password','password2']

class postForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=['title','content','image']
class commentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['comment']

