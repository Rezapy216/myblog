from django.shortcuts import render, get_object_or_404
from blog.models import Post, Category
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger


def index_view(request):
    posts = Post.objects.filter(status=1)
    context = {"posts": posts}
    return render(request, 'blog/index.html', context)


def blog_view(request, cat_name=None, author_username=None):
    posts = Post.objects.filter(status=1)
    if cat_name:
        posts = posts.filter(category__name=cat_name)

    if author_username:
        posts = posts.filter(author__username=author_username)

    posts = Paginator(posts, 3)

    try:
        page_number = request.GET.get('page')
        posts = posts.get_page(page_number)

    except EmptyPage:
        posts = posts.get_page(1)

    context = {"posts": posts}
    return render(request, 'blog/blog.html', context)


def about_view(request):
    return render(request, 'blog/about.html')


def contact_view(request):
    return render(request, 'blog/contact.html')


def post_details_view(request, pid):
    posts = Post.objects.filter(status=1)
    post = get_object_or_404(posts, pk=pid)
    context = {'post': post, 'posts': posts}
    return render(request, 'blog/post-details.html', context)


def blog_search(request):
    posts = Post.objects.filter(status=1)
    if request.method == 'GET':
        if s := request.GET.get('s'):
            posts = posts.filter(content__contains=s)

    context = {"posts": posts}
    return render(request, 'blog/blog.html', context)
