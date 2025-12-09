from django.db import models

# Create your models here.
class UserProfile(models.Model):
    username = models.CharField(max_length=200)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.EmailField()
    picture = models.ImageField(upload_to = 'pic_media')
    contact_number=models.CharField(max_length=200)
    password = models.CharField(max_length=200)
    password2=models.CharField(max_length=200)
    def __str__(self):
        return '{}'.format(self.username)
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to = 'pic_media')
    def __str__(self):
        return '{}'.format(self.title)
class Comment(models.Model):
    comment = models.CharField(max_length=200)
    def __str__(self):
        return '{}'.format(self.comment)
