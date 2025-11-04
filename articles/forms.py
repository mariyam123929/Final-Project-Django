from django import forms
from .models import Article
from categories.models import Category

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'image', 'category']
        widgets = {
            'content': forms.Textarea(attrs={'rows':8}),
            'title': forms.TextInput(attrs={'placeholder':'Заголовок статьи'}),
        }
