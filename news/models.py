from django.db import models
from django.conf import settings  


class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class NewsPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)  # ← ここを修正
    thumbnail = models.ImageField(upload_to='news_thumbnails/', blank=True, null=True)
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
