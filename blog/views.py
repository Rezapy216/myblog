from django.shortcuts import render


def index_view(request):
    return render(request, 'blog/index.html')

def blog_view(request):
    return render(request, 'blog/blog.html')

def about_view(request):
    return render(request, 'blog/about.html')

def contact_view(request):
    return render(request, 'blog/contact.html')

def post_details_view(request):
    return render(request, 'blog/post-details.html')