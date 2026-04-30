from django.contrib import admin
from django.urls import path
from crowds import views

urlpatterns = [
    path("", views.crowds, name="crowd"),
    path("crowd_list/", views.crowd_list, name="crowd_list"),
    path("crowd_detail/<int:crowd_id>/", views.crowd_detail, name="crowd_detail"),
    path("crowd_update/<int:crowd_id>/", views.crowd_update, name="crowd_update"),
    path("crowd_delete/<int:crowd_id>/", views.crowd_delete, name="crowd_delete"),

    path("templates/crowd_create", views.crowd_create, name="create_crowd"),
    path('create_comment/<int:id>/', views.crowd_create_comment, name='crowd_create_comment'),
    path('update_comment/<int:crowd_id>/<int:com_id>/', views.update_comment, name='update_comment'),
    path('delete_comment/<int:crowd_id>/<int:com_id>/', views.delete_comment, name='delete_comment'),
]