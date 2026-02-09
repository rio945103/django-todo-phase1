from django.db.models import Case, When, Value, IntegerField
from django.shortcuts import render, redirect

from .forms import TodoForm
from .models import Todo

def todo_list(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("todo:list")
    else:
        form = TodoForm()

    todos = (
        Todo.objects.annotate(
            due_is_null=Case(
                When(due_date__isnull=True, then=Value(1)),
                default=Value(0),
                output_field=IntegerField(),
            )
        )
        .order_by("is_done", "due_is_null", "due_date", "-created_at")
    )

    return render(request, "todo/todo_list.html", {"todos": todos, "form": form})

from django.shortcuts import get_object_or_404

def todo_edit(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == "POST":
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect("todo:list")
    else:
        form = TodoForm(instance=todo)

    return render(request, "todo/todo_form.html", {"form": form, "todo": todo})

def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == "POST":
        todo.delete()
        return redirect("todo:list")

    return render(request, "todo/todo_confirm_delete.html", {"todo": todo})
