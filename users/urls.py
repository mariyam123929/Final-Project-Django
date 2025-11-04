from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'users'

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='articles:index'), name='logout'),
    path('register/', views.register, name='register'),
    path('profile/<int:pk>/', views.profile, name='profile'),

    # 👇 новые пути для авторов
    path('authors/', views.authors_list, name='authors_list'),
    path('authors/<int:pk>/', views.author_detail, name='author_detail'),
]
