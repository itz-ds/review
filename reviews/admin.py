from django.contrib import admin
from .models import Author, Category, Review

# Register your models here.

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'profile_pic_url', 'joined_on')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'content',
        'post_by',
        'category',
        'cover_url',
        'published_on'
    )
