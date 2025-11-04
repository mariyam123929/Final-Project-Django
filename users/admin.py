from django.contrib import admin
from .models import CustomUser

@admin.action(description="Забанить выбранных")
def ban_users(modeladmin, request, queryset):
    queryset.update(is_banned=True)

@admin.action(description="Разбанить выбранных")
def unban_users(modeladmin, request, queryset):
    queryset.update(is_banned=False)

@admin.action(description="Сделать админами")
def make_admins(modeladmin, request, queryset):
    queryset.update(role='admin')

@admin.action(description="Сделать обычными пользователями")
def make_users(modeladmin, request, queryset):
    queryset.update(role='user')

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username','email','role','is_banned','is_staff','is_superuser')
    list_filter = ('role','is_banned','is_staff','is_superuser')
    actions = [ban_users, unban_users, make_admins, make_users]
