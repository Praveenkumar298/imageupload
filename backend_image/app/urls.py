from django.urls import path
from .views import ImageAPI, Home

urlpatterns = [
    path("image/", ImageAPI.as_view()),
    path("", Home.as_view()),
]