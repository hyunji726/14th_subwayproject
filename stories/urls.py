from django.contrib import admin
from django.urls import path
from stories import views

urlpatterns = [
    path("", views.story_list, name="stories"),
    path("story_list", views.story_list, name="story_list"),
    path("story_detail/<int:story_id>/", views.story_detail, name="story_detail"),
    path("story_update/<int:story_id>/", views.story_update, name="story_update"),
    path("story_delete/<int:story_id>/", views.story_delete, name="story_delete"),

    path("templates/story_create", views.story_create, name="create_story"),
    path('story_create_comment/<int:id>/', views.story_create_comment, name='story_create_comment'),
    path('story_update_comment/<int:story_id>/<int:com_id>/', views.story_update_comment, name='story_update_comment'),
    path('story_delete_comment/<int:story_id>/<int:com_id>/', views.story_delete_comment, name='story_delete_comment'),

]