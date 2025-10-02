from django.urls import path
from . import views

urlpatterns = [
    # add new task
    path('addTask/',views.addTask,name='addTask'),
    
    # mark as done task
    path('mark_as_done/<int:pk>/',views.mark_as_done,name='mark_as_done'),
    
    # mark as undone task
    path('mark_as_undone/<int:pk>/',views.mark_as_undone,name='mark_as_undone'),
    
    
    # delete task
    path('delete_task/<int:pk>/',views.delete_task,name='delete_task'),

    # edit task
    path('edit_task/<int:pk>/',views.edit_task,name='edit_task')
]