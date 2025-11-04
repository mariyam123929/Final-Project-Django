from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from users.permissions import not_banned, role_required
from .models import Article, Rating
from .forms import ArticleForm

def index(request):
    popular = Article.objects.filter(status='published', rating__gte=4).order_by('-created_at')[:6]
    latest = Article.objects.filter(status='published').order_by('-created_at')[:10]
    return render(request, 'index.html', {'popular': popular, 'latest': latest})

def article_list(request):
    qs = Article.objects.filter(status='published').order_by('-created_at')
    return render(request, 'articles/article_list.html', {'articles': qs})

def popular_list(request):
    qs = Article.objects.filter(status='published', rating__gte=4).order_by('-rating','-created_at')
    return render(request, 'articles/article_list.html', {'articles': qs, 'title': 'Популярные'})

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if article.status != 'published' and not (request.user.is_authenticated and (request.user == article.author or request.user.role in ['admin','superadmin'] or request.user.is_superuser)):
        # запрещаем смотреть непубликованные
        return redirect('articles:index')
    return render(request, 'articles/article_detail.html', {'article': article})

@login_required
@not_banned
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            art = form.save(commit=False)
            art.author = request.user
            art.status = 'pending'  # на модерацию
            art.save()
            form.save_m2m()
            return redirect('articles:article_detail', pk=art.pk)
    else:
        form = ArticleForm()
    return render(request, 'articles/article_form.html', {'form': form})

@login_required
@not_banned
def toggle_like(request, pk):
    art = get_object_or_404(Article, pk=pk)
    if request.user in art.likes.all():
        art.likes.remove(request.user)
    else:
        art.likes.add(request.user)
        art.dislikes.remove(request.user)  # нельзя и лайк и дизлайк
    return redirect('articles:article_detail', pk=pk)

@login_required
@not_banned
def toggle_dislike(request, pk):
    art = get_object_or_404(Article, pk=pk)
    if request.user in art.dislikes.all():
        art.dislikes.remove(request.user)
    else:
        art.dislikes.add(request.user)
        art.likes.remove(request.user)
    return redirect('articles:article_detail', pk=pk)

@login_required
@not_banned
def toggle_bookmark(request, pk):
    art = get_object_or_404(Article, pk=pk)
    if request.user in art.bookmarks.all():
        art.bookmarks.remove(request.user)
    else:
        art.bookmarks.add(request.user)
    return redirect('articles:article_detail', pk=pk)

@login_required
@not_banned
def rate_article(request, pk):
    art = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        value = int(request.POST.get('value', 0))
        if 1 <= value <= 5:
            Rating.objects.update_or_create(user=request.user, article=art, defaults={'value': value})
    return redirect('articles:article_detail', pk=pk)

@login_required
def my_bookmarks(request):
    qs = request.user.bookmarked_articles.filter(status='published').order_by('-created_at')
    return render(request, 'articles/article_list.html', {'articles': qs, 'title': 'Мои закладки'})

@login_required
@not_banned
def my_articles(request):
    # Показываем только статьи текущего пользователя
    qs = Article.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'articles/article_list.html', {'articles': qs, 'title': 'Мои статьи'})
