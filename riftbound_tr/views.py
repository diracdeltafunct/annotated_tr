from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .models import Comment, Post

# Create your views here.


def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by(
        "-published_date"
    )
    return render(request, "riftbound_tr/post_list.html", {"posts": posts})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    comments = post.comments.filter(approved=True)
    return render(
        request, "riftbound_tr/post_detail.html", {"post": post, "comments": comments}
    )


def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        author = request.POST.get("author")
        text = request.POST.get("text")
        if author and text:
            Comment.objects.create(post=post, author=author, text=text)
            return redirect("post_detail", slug=slug)
    return redirect("post_detail", slug=slug)
