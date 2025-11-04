from django.shortcuts import render, redirect, get_object_or_404
from .forms import UserRegistrationForm
from .models import CustomUser
from django.contrib.auth import login
from django.db.models import Count
from articles.models import Article
from .models import CustomUser

def authors_list(request):
    qs = CustomUser.objects.filter(role__in=['user','admin','superadmin']).annotate(published_count=Count('article', filter=models.Q(article__status='published'))).order_by('-published_count','username')
    return render(request, 'users/authors_list.html', {'authors': qs})

def author_detail(request, pk):
    author = get_object_or_404(CustomUser, pk=pk)
    arts = Article.objects.filter(author=author, status='published').order_by('-created_at')
    return render(request, 'users/author_detail.html', {'author': author, 'articles': arts})


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('articles:index')
    else:
        form = UserRegistrationForm()
    return render(request, 'users/register.html', {'form': form})

def profile(request, pk):
    user = get_object_or_404(CustomUser, pk=pk)
    return render(request, 'users/profile.html', {'profile_user': user})


from django.contrib.auth import get_user_model
from django.shortcuts import render, get_object_or_404

User = get_user_model()

def authors_list(request):
    authors = User.objects.all()
    return render(request, 'users/authors_list.html', {'authors': authors})

def author_detail(request, pk):
    author = get_object_or_404(User, pk=pk)
    articles = author.article_set.all()
    return render(request, 'users/author_detail.html', {
        'author': author,
        'articles': articles
    })
