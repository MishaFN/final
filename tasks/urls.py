from django.contrib import admin
from django.conf.urls.static import static
from django.urls import path,include
from django.conf import settings
from .views import homepage
urlpatterns = [
    path('home/',homepage,name='homepage')
]