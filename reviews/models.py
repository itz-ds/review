from django.db import models
from django.utils import timezone
import datetime

# Create your models here.

class Author(models.Model):
    name = models.CharField(max_length = 128)
    profile_pic_url = models.URLField(null=True)
    joined_on = models.DateField(default=datetime.date.today)

    def __str__(self):
        return self.name
    
class Category(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name

class Review(models.Model):

    title = models.CharField(max_length= 256)
    content = models.TextField()
    post_by = models.ForeignKey(Author, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    cover_url = models.URLField(null=True)
    published_on = models.DateField(default=datetime.date.today)

    def __str__(self):
        return self.title