from django.contrib import admin
from django.urls import path, include
from pages.views import home, about, contact

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('accounts/', include('accounts.urls')),
    path('tasks/', include('tasks.urls')),
    path('', include('django.contrib.auth.urls')),
]
