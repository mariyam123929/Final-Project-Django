from django.urls import path
from . import views

app_name = 'articles'

urlpatterns = [
    path('', views.index, name='index'),                         # Главная страница (новости, популярное и т.д.)
    path('list/', views.article_list, name='article_list'),       # Все статьи
    path('popular/', views.popular_list, name='popular'),         # Популярные статьи
    path('create/', views.article_create, name='article_create'), # Создание статьи

    path('<int:pk>/', views.article_detail, name='article_detail'),  # Просмотр конкретной статьи

    # Действия с лайками, дизлайками, закладками и рейтингом
    path('<int:pk>/toggle-like/', views.toggle_like, name='toggle_like'),
    path('<int:pk>/toggle-dislike/', views.toggle_dislike, name='toggle_dislike'),
    path('<int:pk>/toggle-bookmark/', views.toggle_bookmark, name='toggle_bookmark'),
    path('<int:pk>/rate/', views.rate_article, name='rate_article'),

    # Личные страницы пользователя
    path('bookmarks/', views.my_bookmarks, name='bookmarks'),  # Мои закладки
    path('my/', views.my_articles, name='my_articles'),        # Мои статьи
]
