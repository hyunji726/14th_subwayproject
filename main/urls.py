from django.contrib import admin
from django.urls import path
from main import views

urlpatterns = [
    path("", views.main, name="main"),

    path("crowd/", views.crowd_list, name="crowd"),
    path("crowd/create/", views.create_crowd, name="create_crowd"),

    path("villain/", views.villain_list, name="villain"),
    path("villain/create/", views.create_villain, name="create_villain"),

    path("story/", views.story_list, name="story"),
    path("story/create/", views.create_story, name="create_story"),
]