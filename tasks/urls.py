from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # frontend pages
    path("", views.index, name="index"),
    path("login/", auth_views.LoginView.as_view(template_name="tasks/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
    path("register/", views.register_view, name="register"),

    # API endpoints
    path("api/tasks/", views.TaskListCreateAPIView.as_view(), name="api_task_list_create"),
    path("api/tasks/<int:pk>/", views.TaskRetrieveUpdateDestroyAPIView.as_view(), name="api_task_detail"),
    path("api/tasks/<int:pk>/complete/", views.mark_task_completed, name="api_task_complete"),
]
