from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Rating
from django.db import models

def _recalc(article):
    agg = article.ratings.aggregate(avg=models.Avg('value'))
    article.rating = agg['avg'] or 0
    article.save(update_fields=['rating'])

@receiver(post_save, sender=Rating)
def rating_saved(sender, instance, **kwargs):
    _recalc(instance.article)

@receiver(post_delete, sender=Rating)
def rating_deleted(sender, instance, **kwargs):
    _recalc(instance.article)
