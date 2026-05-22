from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard),
    path("profile/", views.profile),
]