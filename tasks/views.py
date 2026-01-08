from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import JsonResponse
from .models import Task

@login_required
def task_list(request):
    query = request.GET.get('q', '')

    tasks_queryset = Task.objects.filter(
        user=request.user,
        title__icontains=query
    ).order_by('-created_at')

    paginator = Paginator(tasks_queryset, 5)
    page_number = request.GET.get('page')
    tasks = paginator.get_page(page_number)

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'query': query
    })

@login_required
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')

        if title:
            Task.objects.create(
                user=request.user,
                title=title
            )

    return redirect('tasks')

@login_required
def edit_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.completed = 'completed' in request.POST
        task.save()
        return redirect('tasks')

    return render(request, 'tasks/edit_task.html', {'task': task})

@login_required
def delete_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)
    task.delete()
    return redirect('tasks')

@login_required
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()

    return JsonResponse({
        'status': 'success',
        'completed': task.completed
    })
