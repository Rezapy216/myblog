from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=50)
    content = models.TextField()
    author = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL,
        related_name='posts',
        verbose_name="author",
        null=True
    )
    created_date = models.DateTimeField(auto_now_add=True)
    published_date = models.DateTimeField(null=True, blank=True)
    updated_date = models.DateTimeField(auto_now=True)
    counted_views = models.IntegerField(default=0) 
    comments = models.IntegerField(default=0)
    status = models.BooleanField(default=0)
    category = models.ManyToManyField(Category)
    image = models.ImageField(null=True)
    class Meta:
        ordering = ['-created_date']

    def __str__(self):
        return f'{self.id}, {self.title}'


