from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=225, unique=True)

    def __str__(self):
        return self.name



class Book(models.Model):
    name = models.CharField(max_length=255)
    content = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="images/",blank=True,null=True)
    video = models.FileField(upload_to="videos/",blank=True,null=True)
    author = models.CharField(max_length=150,blank=True,null=True)
    views = models.IntegerField(default=0,blank=True,null=True)
    created = models.DateTimeField(auto_now_add=True,blank=True,null=True)
    updates = models.DateTimeField(auto_now_add=True,blank=True,null=True)
    published = models.BooleanField(default=True,blank=True,null=True)