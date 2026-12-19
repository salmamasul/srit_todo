from django.test import TestCase
from django.urls import reverse

from .models import Todo


class TodoListTests(TestCase):
    def test_list_displays_tasks_and_adds_task(self):
        existing = Todo.objects.create(title='Existing task')

        response = self.client.get(reverse('todo_list'))
        self.assertContains(response, existing.title)

        response = self.client.post(reverse('todo_list'), {'title': 'New task'})

        self.assertRedirects(response, reverse('todo_list'))
        self.assertTrue(Todo.objects.filter(title='New task').exists())

    def test_task_can_be_marked_completed_and_deleted(self):
        todo = Todo.objects.create(title='Finish project')

        response = self.client.post(reverse('toggle_todo', args=[todo.pk]))
        self.assertRedirects(response, reverse('todo_list'))
        todo.refresh_from_db()
        self.assertTrue(todo.completed)

        response = self.client.post(reverse('delete_todo', args=[todo.pk]))
        self.assertRedirects(response, reverse('todo_list'))
        self.assertFalse(Todo.objects.filter(pk=todo.pk).exists())

    def test_toggle_and_delete_reject_get_requests(self):
        todo = Todo.objects.create(title='Keep safe')

        self.assertEqual(
            self.client.get(reverse('toggle_todo', args=[todo.pk])).status_code,
            405,
        )
        self.assertEqual(
            self.client.get(reverse('delete_todo', args=[todo.pk])).status_code,
            405,
        )
        self.assertTrue(Todo.objects.filter(pk=todo.pk).exists())
