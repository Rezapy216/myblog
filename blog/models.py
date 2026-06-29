from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=50)
    content = models.TextField()
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, # اگر کاربر حذف شد، پست‌هایش هم حذف شوند
        related_name='posts',     # برای دسترسی راحت از طرف کاربر به پست‌هایش
        verbose_name="author"
    )
    created_date = models.DateTimeField(auto_now_add=True)
    published_date = models.DateTimeField(null=True, blank=True)
    updated_date = models.DateTimeField(auto_now=True)
    counted_views = models.IntegerField(default=0) 
    comments = models.IntegerField(default=0)
    status = models.BooleanField(default=0)

    def __str__(self):
        return f'{self.id}, {self.title}'


