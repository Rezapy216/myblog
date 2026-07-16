from django import template
from blog.models import Post, Category

register = template.Library()


@register.inclusion_tag("header_posts.html")
def header_posts():
    posts = Post.objects.filter(status=1)
    return {"posts": posts}


@register.inclusion_tag('index_blog_posts.html')
def index_blog_posts(arg=4):
    posts = Post.objects.filter(status=1).order_by('-published_date')[:arg]
    return {'posts': posts}


@register.inclusion_tag('recent-posts-sidebar.html')
def recent_posts(arg=4):
    posts = Post.objects.filter(status=1).order_by('-published_date')[:arg]
    return {'posts': posts}


@register.inclusion_tag('posts-section.html')
def posts_section(arg=8):
    posts = Post.objects.filter(status=1).order_by('-published_date')[:arg]
    return {'posts': posts}

@register.inclusion_tag('tags-sidebar.html')
def sidebar_tags():
    categories = Category.objects.all()
    return {'categories': categories}

