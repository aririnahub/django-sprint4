
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from pages.views import RegistrationView


urlpatterns = [
    path('admin/', admin.site.urls),

    # Регистрация
    path(
        'auth/registration/',
        RegistrationView.as_view(),
        name='registration'
    ),

    # Встроенные страницы авторизации Django
    path('auth/', include('django.contrib.auth.urls')),

    # Статичные страницы
    path('pages/', include('pages.urls', namespace='pages')),

    # Блог — в конце
    path('', include('blog.urls', namespace='blog')),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )


handler403 = 'pages.views.permission_denied'
handler404 = 'pages.views.page_not_found'
handler500 = 'pages.views.server_error'
