"""
studentportal URL Configuration
Delegates everything to the `portal` app's own urls.py.
This keeps the project file thin and each app self-contained
— the recommended production pattern for multi-app Django projects.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('portal.urls')),
]
