from django.urls import path
from . import views

urlpatterns = [
    path("", views.upload_card, name="upload"),
    path("history/", views.history, name="history"),
]
