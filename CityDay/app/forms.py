"""
Definition of forms.
"""

from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _

from .models import Blog, Comment


class BootstrapAuthenticationForm(AuthenticationForm):
    """Authentication form which uses boostrap CSS."""
    username = forms.CharField(label="Логин", max_length=150,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Логин'}))
    password = forms.CharField(strip=False, label="Пароль",
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder':'Пароль'}))


class FeedbackForm(forms.Form):
    RATINGS = [(str(score), str(score)) for score in range(1, 6)]
    NAVIGATION = [
        ("easy", "Легко нашёл всё нужное"),
        ("some", "Пришлось поискать"),
        ("hard", "Нужную информацию найти не удалось"),
    ]
    SECTIONS = [
        ("event", "О событии"),
        ("program", "Программа и места"),
        ("gallery", "Галерея"),
        ("links", "Полезные ресурсы"),
    ]

    name = forms.CharField(label="Как к вам обращаться?", min_length=2, max_length=80,
                           widget=forms.TextInput(attrs={"autocomplete": "given-name"}))
    email = forms.EmailField(label="Электронная почта", required=False,
                             widget=forms.EmailInput(attrs={"autocomplete": "email"}))
    rating = forms.ChoiceField(label="Как вы оцениваете сайт в целом?",
                               choices=RATINGS, widget=forms.RadioSelect,
                               help_text="1 — плохо, 5 — отлично.")
    navigation = forms.ChoiceField(label="Легко ли было найти информацию о празднике?",
                                   choices=[("", "Выберите ответ")] + NAVIGATION)
    sections = forms.MultipleChoiceField(label="Какие разделы вам пригодились?",
                                         choices=SECTIONS, required=False,
                                         widget=forms.CheckboxSelectMultiple)
    message = forms.CharField(label="Что вам понравилось или что стоит улучшить?",
                              min_length=10, max_length=1500,
                              help_text="От 10 до 1500 символов.",
                              widget=forms.Textarea(attrs={"rows": 4}))


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("text",)
        widgets = {"text": forms.Textarea(attrs={"rows": 3})}


class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ("title", "description", "image", "content")
