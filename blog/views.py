from django.shortcuts import render, get_object_or_404
from blog.models import Post


def index_view(request):
    post = Post.objects.filter(status=1)
    context = {"post": post}
    return render(request, 'blog/index.html', context)


def blog_view(request):
    post = Post.objects.filter(status=1)
    context = {"post": post}
    return render(request, 'blog/blog.html', context=context)


def about_view(request):
    return render(request, 'blog/about.html')


def contact_view(request):
    return render(request, 'blog/contact.html')


def post_details_view(request, pid):
    posts = Post.objects.filter(status=1)
    post = get_object_or_404(posts, pk=pid)
    context = {'post': post, 'posts': posts}
    return render(request, 'blog/post-details.html', context)
