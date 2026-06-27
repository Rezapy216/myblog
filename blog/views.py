from django.shortcuts import render, get_object_or_404
from blog.models import Post


def index_view(request):
    return render(request, 'blog/index.html')

def blog_view(request):
    post = Post.objects.filter(status=1)
    context = {"post": post}
    return render(request, 'blog/blog.html', context=context)

def about_view(request):
    return render(request, 'blog/about.html')

def contact_view(request):
    return render(request, 'blog/contact.html')

def post_details_view(request):
    return render(request, 'blog/post-details.html')

def test(request, pid):
    #post = Post.objects.get(id=pid)
    post = get_object_or_404(Post, pk=pid)
    context = {'post': post}
    return render(request, 'test.html', context=context)