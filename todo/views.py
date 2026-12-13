from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer


@api_view(["GET", "POST"])
def task_list_create(request):
    if request.method == "GET":
        tasks = Task.objects.all().order_by("-created_at")
        return Response(TaskSerializer(tasks, many=True).data)

    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        with transaction.atomic():
            serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def task_detail(request, task_id):
    task = get_object_or_404(Task, pk=task_id)

    if request.method == "GET":
        return Response(TaskSerializer(task).data)
    if request.method in ("PUT", "PATCH"):
        serializer = TaskSerializer(
            task, data=request.data, partial=request.method == "PATCH"
        )
        if serializer.is_valid():
            try:
                with transaction.atomic():
                    serializer.save()
                    return Response(
                        {"message": f"Task {task_id} updated successfully."},
                        status=status.HTTP_200_OK
                    )
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    try:
        with transaction.atomic():
            # raise Exception("Delete is not allowed")
            task.delete()

        return Response(
            {"message": f"Task {task_id} deleted successfully."},
            status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(["POST"])
def task_toggle_complete(request, task_id):
    with transaction.atomic():
        task = get_object_or_404(Task, pk=task_id)
        task.completed = not task.completed
        task.save(update_fields=["completed", "updated_at"])
    return Response(TaskSerializer(task).data)


@api_view(["GET", "POST"])
def task_view_preference(request):
    """Exchange a view preference through a header without server-side state."""
    if request.method == "GET":
        view = request.headers.get("X-Task-View", "all")
        if view not in {"all", "open", "completed"}:
            view = "all"
        response = Response({"view": view})
        response["X-Task-View"] = view
        return response

    view = request.data.get("view", "all")
    if view not in {"all", "open", "completed"}:
        return Response({"view": "Choose all, open, or completed."}, status=400)
    response = Response({"view": view})
    response["X-Task-View"] = view
    return response
