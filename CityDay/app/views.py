from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from django.contrib.auth.views import redirect_to_login

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .forms import BlogForm, CommentForm, FeedbackForm
from .models import Blog


def home(request):
    return render(request, "app/index.html", {"title": "День города Чебоксары 2025"})


def info(request):
    return render(request, "app/info.html", {"title": "Программа мероприятий ко Дню города"})


def gallery(request):
    return render(request, "app/foto.html", {"title": "Галерея"})


def links(request):
    return render(request, "app/links.html", {"title": "Полезные ресурсы"})


def pool(request):
    data = None
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            answers = form.cleaned_data
            sections = dict(form.SECTIONS)
            data = [
                ("Имя", answers["name"]),
                ("Электронная почта", answers["email"] or "Не указана"),
                ("Общая оценка сайта", answers["rating"] + " из 5"),
                ("Поиск информации", dict(form.NAVIGATION)[answers["navigation"]]),
                ("Полезные разделы", ", ".join(sections[key] for key in answers["sections"]) or "Не выбраны"),
                ("Отзыв и пожелания", answers["message"]),
            ]
            form = None
    else:
        form = FeedbackForm()

    return render(request, "app/pool.html", {
        "title": "Обратная связь", "form": form, "data": data,
    })


def registration(request):
    if request.user.is_authenticated:
        return redirect('home')
    regform = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and regform.is_valid():
        regform.save()
        return redirect('home')
    return render(request, 'app/registration.html', {
        'title': 'Регистрация', 'regform': regform,
    })


def blog(request):
    return render(request, "app/blog.html", {"title": "Блог", "posts": Blog.objects.all()})


def blogpost(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    if request.method == "POST" and not request.user.is_authenticated:
        return redirect_to_login(request.path, login_url="login")

    form = CommentForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
        return redirect(post)

    return render(request, "app/blogpost.html", {
        "title": post.title, "post": post, "form": form,
        "comments": post.comments.select_related("author"),
    })


@login_required(login_url="login")
def newpost(request):
    if not request.user.is_superuser:
        raise PermissionDenied
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("blog")
    else:
        form = BlogForm()
    return render(request, "app/newpost.html", {"title": "Добавить статью", "form": form})


def videopost(request):
    return render(request, "app/videopost.html", {"title": "Видео"})
