from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer


# ---------------------------
# Frontend views
# ---------------------------

def index(request):
    """Main frontend page"""
    return render(request, "tasks/index.html")


def register_view(request):
    """User registration"""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("index")
    else:
        form = UserCreationForm()
    return render(request, "tasks/register.html", {"form": form})


# ---------------------------
# API views
# ---------------------------

class TaskListCreateAPIView(generics.ListCreateAPIView):
    """
    GET: List tasks (filter by status if ?status=Pending/Completed)
    POST: Create a new task
    """
    serializer_class = TaskSerializer

    def get_queryset(self):
        queryset = Task.objects.all().order_by("-id")
        status_param = self.request.query_params.get("status")
        if status_param in ["Pending", "Completed"]:
            queryset = queryset.filter(status=status_param)
        return queryset


class TaskRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Retrieve a task
    PUT/PATCH: Update a task
    DELETE: Delete a task
    """
    queryset = Task.objects.all()
    serializer_class = TaskSerializer


@api_view(["POST"])
def mark_task_completed(request, pk):
    """Mark a task as completed"""
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response({"detail": "Task not found."}, status=status.HTTP_404_NOT_FOUND)

    task.status = "Completed"
    task.save()
    return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)
