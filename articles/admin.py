from django.contrib import admin
from .models import Article, Rating

@admin.action(description="Опубликовать выбранные")
def publish_articles(modeladmin, request, queryset):
    queryset.update(status='published')

@admin.action(description="Отклонить выбранные")
def reject_articles(modeladmin, request, queryset):
    queryset.update(status='rejected')

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title','author','category','status','rating','created_at')
    list_filter = ('status','category','created_at')
    search_fields = ('title','content')
    actions = [publish_articles, reject_articles]

admin.site.register(Rating)
