from django.urls import path
from . import views

app_name = "todo"

urlpatterns = [
    path("", views.todo_list, name="list"),
    path("<int:pk>/edit/", views.todo_edit, name="edit"),
    path("<int:pk>/delete/", views.todo_delete, name="delete"),
]
