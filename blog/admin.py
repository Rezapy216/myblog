from django.contrib import admin
from .models import Post


class PostAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    empty_value_display = "-empty-"
    list_display = ('title', 'author', 'status')
    list_filter = ('author', 'published_date')


admin.site.register(Post, PostAdmin)