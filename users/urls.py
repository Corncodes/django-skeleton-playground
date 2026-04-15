from . import views
from django.urls import path

urlpatterns = [
    path("", views.user_view, name="user_view"),
]
