from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('content/<int:id>/', views.content, name='content'),
    path('author/<int:id>/', views.author, name = 'author'),
    path('category/<int:id>/', views.category, name = 'category'),
    path('post/', views.post, name = 'post'),
]