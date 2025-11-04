from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import user_passes_test
from functools import wraps

def role_required(*roles):
    def check(user):
        return user.is_authenticated and (user.role in roles or user.is_superuser)
    return user_passes_test(check, login_url='users:login')

def not_banned(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and getattr(request.user, 'is_banned', False):
            return HttpResponseForbidden('Ваш аккаунт забанен.')
        return view(request, *args, **kwargs)
    return wrapper
