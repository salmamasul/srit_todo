from django.urls import path

from . import views


urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('<int:pk>/toggle/', views.toggle_todo, name='toggle_todo'),
    path('<int:pk>/delete/', views.delete_todo, name='delete_todo'),
]