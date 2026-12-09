from django.contrib import admin
from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
from django.utils import timezone


class Blog(models.Model):
    title = models.CharField("Заголовок", max_length=100, unique_for_date="posted")
    description = models.TextField("Краткое содержание")
    content = models.TextField("Полное содержание")
    image = models.ImageField("Изображение", upload_to="posts/", blank=True)
    posted = models.DateTimeField("Опубликована", default=timezone.now, db_index=True)

    author = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, verbose_name="Автор")

    def get_absolute_url(self):
        return reverse("blogpost", args=[self.pk])

    def __str__(self):
        return self.title

    class Meta:
        db_table = "Posts"
        ordering = ["-posted", "-pk"]
        verbose_name = "статья блога"
        verbose_name_plural = "статьи блога"


admin.site.register(Blog)


class Comment(models.Model):
    post = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name="comments",
                             verbose_name="Статья")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    date = models.DateTimeField("Дата добавления", default=timezone.now)
    text = models.TextField("Комментарий")

    class Meta:
        db_table = "Comments"
        ordering = ["-date", "-pk"]
        verbose_name = "комментарий"
        verbose_name_plural = "комментарии"

    def __str__(self):
        return self.text[:70]


admin.site.register(Comment)
