from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TodoForm
from .models import Todo


def todo_list(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    else:
        form = TodoForm()

    todos = Todo.objects.order_by('-created_at', '-pk')
    return render(request, 'my_todo/todo_list.html', {
        'form': form,
        'todos': todos,
    })


def toggle_todo(request, pk):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save(update_fields=['completed'])
    return redirect('todo_list')


def delete_todo(request, pk):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    todo = get_object_or_404(Todo, pk=pk)
    todo.delete()
    return redirect('todo_list')
