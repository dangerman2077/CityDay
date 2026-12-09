from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from app.forms import BootstrapAuthenticationForm
from app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('info/', views.info, name='info'),
    path('foto/', views.gallery, name='gallery'),
    path('links/', views.links, name='links'),
    path('pool/', views.pool, name='pool'),
    path('registration/', views.registration, name='registration'),
    path('login/', LoginView.as_view(
        template_name='app/login.html', authentication_form=BootstrapAuthenticationForm,
        next_page='home', extra_context={'title': 'Вход'},
    ), name='login'),
    path('logout/', LogoutView.as_view(next_page='home', http_method_names=['post', 'options']), name='logout'),
    path('newpost/', views.newpost, name='newpost'),
    path('video/', views.videopost, name='videopost'),
    path('blog/', views.blog, name='blog'),
    path('blog/<int:pk>/', views.blogpost, name='blogpost'),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
