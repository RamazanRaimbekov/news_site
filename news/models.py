from django.contrib.auth.models import User
from django.db import models

# Create your models here.


class Blog(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    image = models.ImageField(upload_to='blogs/')
    date = models.DateField()

    def __str__(self):
        return self.title


class BlogIndex4(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=200)
    image = models.ImageField(upload_to='blogs/')
    date = models.DateField()

    def __str__(self):
        return self.title


class Subscribe(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email



# comment
class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True, default='')
    message = models.TextField()
    page = models.CharField(max_length=50, default='blog-details-2')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} - {self.message[:40]}"


#contact

class Contact(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True, default='')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} - {self.message[:40]}"



#reklama

class Adv(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='adv/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.URLField(blank=True, default='#')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    POSITION_CHOICES = [
        ('index_1', 'Bosh sahifa (1020x186)'),
        ('index_4', 'Index 4 footer banner'),
    ]
    position = models.CharField(max_length=20, choices=POSITION_CHOICES, default='index_1')




