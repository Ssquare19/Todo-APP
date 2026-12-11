from django.urls import path

from . import views

app_name = "todo"

urlpatterns = [
    path("tasks/", views.task_list_create, name="task-list-create"),
    path("tasks/<int:task_id>/", views.task_detail, name="task-detail"),
    path("tasks/<int:task_id>/toggle-complete/", views.task_toggle_complete, name="task-toggle-complete"),
    path("preferences/task-view/", views.task_view_preference, name="task-view-preference"),
]
