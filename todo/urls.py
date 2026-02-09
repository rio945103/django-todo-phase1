from django.urls import path
from . import views

app_name = "todo"

urlpatterns = [
    path("", views.todo_list, name="list"),
    path("<int:pk>/edit/", views.todo_edit, name="edit"),
    path("<int:pk>/delete/", views.todo_delete, name="delete"),
    path("<int:pk>/toggle/", views.todo_toggle_done, name="toggle"),
    path("done/delete/confirm/", views.done_bulk_delete_confirm, name="done_delete_confirm"),
    path("done/delete/", views.done_bulk_delete, name="done_delete"),
]
