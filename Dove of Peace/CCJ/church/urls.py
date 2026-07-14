from django.urls import path

from . import views

app_name = "church"

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("ministries/", views.ministries, name="ministries"),
    path("events/", views.events, name="events"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
]
