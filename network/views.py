from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import SignUpForm, PostForm, CommentForm, ProfileForm
from .models import Post, Like, Follow, Profile

def feed(request):
    posts = Post.objects.select_related("author").prefetch_related("likes", "comments__author")
    post_form = PostForm()
    comment_form = CommentForm()
    liked_ids = set()
    following_ids = set()
    if request.user.is_authenticated:
        liked_ids = set(Like.objects.filter(user=request.user).values_list("post_id", flat=True))
        following_ids = set(Follow.objects.filter(follower=request.user).values_list("following_id", flat=True))
    return render(request, "network/feed.html", {
        "posts": posts, "post_form": post_form, "comment_form": comment_form,
        "liked_ids": liked_ids, "following_ids": following_ids,
    })

def signup_view(request):
    if request.user.is_authenticated:
        return redirect("feed")
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account was created successfully.")
            return redirect("feed")
    else:
        form = SignUpForm()
    return render(request, "network/form_page.html", {"form": form, "heading": "Create an account", "button": "Sign up"})

@login_required
@require_POST
def create_post(request):
    form = PostForm(request.POST)
    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        messages.success(request, "Post published.")
    else:
        messages.error(request, "Please enter a post before publishing.")
    return redirect("feed")

@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if post.author_id != request.user.id:
        messages.error(request, "You can delete only your own posts.")
    else:
        post.delete()
        messages.success(request, "Post deleted.")
    return redirect("feed")

@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    return redirect(request.POST.get("next") or "feed")

@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
    else:
        messages.error(request, "Comment cannot be empty.")
    return redirect("feed")

@login_required
@require_POST
def toggle_follow(request, username):
    target = get_object_or_404(User, username=username)
    if target == request.user:
        messages.error(request, "You cannot follow yourself.")
    else:
        relation, created = Follow.objects.get_or_create(follower=request.user, following=target)
        if not created:
            relation.delete()
    return redirect("profile", username=username)

@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile", username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, "network/form_page.html", {"form": form, "heading": "Edit profile", "button": "Save changes"})

def profile_view(request, username):
    person = get_object_or_404(User.objects.select_related("profile"), username=username)
    profile, _ = Profile.objects.get_or_create(user=person)
    posts = person.posts.select_related("author").prefetch_related("likes", "comments__author")
    is_following = request.user.is_authenticated and Follow.objects.filter(follower=request.user, following=person).exists()
    liked_ids = set()
    if request.user.is_authenticated:
        liked_ids = set(Like.objects.filter(user=request.user, post__author=person).values_list("post_id", flat=True))
    return render(request, "network/profile.html", {
        "person": person, "profile": profile, "posts": posts,
        "is_following": is_following, "liked_ids": liked_ids,
    })
