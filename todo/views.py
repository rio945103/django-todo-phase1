from django.shortcuts import get_object_or_404
from django.db.models import Case, When, Value, IntegerField
from django.shortcuts import render, redirect

from .forms import TodoForm
from .models import Todo

from datetime import timedelta
from django.utils import timezone


def todo_list(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("todo:list")
    else:
        form = TodoForm()

    show_done = request.GET.get("show_done", "1") == "1"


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

    today = timezone.localdate()
    soon = today + timedelta(days=3)  # 「もうすぐ」は3日以内（好みで変更OK）

    if not show_done:
        todos = todos.filter(is_done=False)


    for t in todos:
        t.row_class = ""
        t.due_badge_text = ""
        t.due_badge_class = ""
        t.due_relative_text = ""

        if t.due_date:
            diff_days = (t.due_date - today).days
            if diff_days < 0:
                t.due_relative_text = f"{abs(diff_days)}日超過"
            elif diff_days == 0:
                t.due_relative_text = "今日"
            else:
                t.due_relative_text = f"あと{diff_days}日"

        if t.due_date and (not t.is_done):
            if t.due_date < today:
                t.row_class = "list-group-item-danger"
                t.due_badge_text = "期限切れ"
                t.due_badge_class = "text-bg-danger"
            elif t.due_date == today:
                t.row_class = "list-group-item-warning"
                t.due_badge_text = "今日"
                t.due_badge_class = "text-bg-warning"
            elif t.due_date <= soon:
                t.row_class = "list-group-item-info"
                t.due_badge_text = "もうすぐ"
                t.due_badge_class = "text-bg-info"


    return render(request, "todo/todo_list.html", {"todos": todos, "form": form, "show_done": show_done})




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

def todo_toggle_done(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == "POST":
        todo.is_done = not todo.is_done
        todo.save(update_fields=["is_done"])
        return redirect("todo:list")

    return redirect("todo:list")

def done_bulk_delete_confirm(request):
    done_count = Todo.objects.filter(is_done=True).count()
    return render(request, "todo/done_bulk_delete_confirm.html", {"done_count": done_count})

def done_bulk_delete(request):
    if request.method == "POST":
        Todo.objects.filter(is_done=True).delete()
    return redirect("todo:list")



