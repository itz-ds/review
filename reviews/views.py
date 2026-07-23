from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Author, Category, Review
from .forms import ReviewForm

# Create your views here.

def home(request):
    latest_reviews = Review.objects.order_by('-published_on')[:10]

    return render(request, 'index.html', {'reviews': latest_reviews})

def content(reqest, id):
    content = Review.objects.get(id=id)
    return render(reqest, 'content.html', {'content': content})

def author(reqest, id):
    reviews = Review.objects.filter(post_by=id).order_by('-published_on')
    author = Author.objects.get(id=id)
    return render(reqest, 'author.html', {'reviews': reviews, 'author': author})

def category(reqest, id):
    reviews = Review.objects.filter(category=id).order_by('-published_on')
    category = Category.objects.get(id=id)
    return render(reqest, 'category.html', {'reviews': reviews, 'category': category})

def post(request):
    authors = Author.objects.order_by('name')
    categories = Category.objects.all()
    if request.method == 'POST':
        title = request.POST.get("title")
        content = request.POST.get("content")
        post_by = Author.objects.get(
            id=request.POST.get("post_by")
        )
        category = Category.objects.get(
            id=request.POST.get("category")
        )
        cover_url = request.POST.get("cover_url")
        print(post_by)

        Review.objects.create(
            title = title,
            content = content,
            post_by = post_by,
            category = category,
            cover_url = cover_url
        )
        return redirect('home')
    return render(request, 'post.html', {'authors': authors, 'categories': categories})