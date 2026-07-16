from django.urls import path
from blog.views import *

app_name = 'blog'

urlpatterns = [
    path('', index_view, name='index'),
    path('blog/', blog_view, name='blog'),
    path('about', about_view, name='about'),
    path('contact', contact_view, name='contact'),
    path('blog/<int:pid>', post_details_view, name='post-details'),
    path('blog/category/<str:cat_name>', blog_view, name='category'),
    path('blog/author/<str:author_username>', blog_view, name='author'),
    path('search/', blog_search, name='search')
]