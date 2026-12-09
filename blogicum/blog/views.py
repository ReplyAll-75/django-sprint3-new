from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


POSTS_ON_MAIN = 5


def get_published_posts():
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now()
    )


def index(request):
    context = {
        'posts': get_published_posts()[:POSTS_ON_MAIN]
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    post = get_object_or_404(
        get_published_posts(),
        pk=id
    )
    context = {
        'post': post
    }
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )

    posts = get_published_posts().filter(
        category=category
    )

    context = {
        'category': category,
        'posts': posts,
    }
    return render(request, 'blog/category.html', context)
