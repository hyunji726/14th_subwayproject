from django.contrib import admin
from django.urls import path
from villains import views

urlpatterns = [
    path("", views.villains, name="villains"),
    path("villain_list/", views.villain_list, name="villain_list"),
    path("villain_detail/<int:villain_id>/", views.villain_detail, name="villain_detail"),
    path("villain_update/<int:villain_id>/", views.villain_update, name="villain_update"),
    path("villain_delete/<int:villain_id>/", views.villain_delete, name="villain_delete"),

    path("templates/villain_create", views.villain_create, name="create_villain"),
    path('villain_create_comment/<int:id>/', views.villain_create_comment, name='villain_create_comment'),
    path('villain_update_comment/<int:villain_id>/<int:com_id>/', views.villain_update_comment, name='villain_update_comment'),
    path('villain_delete_comment/<int:villain_id>/<int:com_id>/', views.villain_delete_comment, name='villain_delete_comment'),
]