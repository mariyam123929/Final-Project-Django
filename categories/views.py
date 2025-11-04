from django.shortcuts import render, get_object_or_404
from .models import Category
from articles.models import Article

def category_list(request):
    qs = Category.objects.all()
    return render(request, 'categories/category_list.html', {'categories': qs})

def category_detail(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    articles = Article.objects.filter(category=cat).order_by('-created_at')
    return render(request, 'categories/category_list.html', {'categories': [cat], 'articles': articles, 'title': cat.name})
