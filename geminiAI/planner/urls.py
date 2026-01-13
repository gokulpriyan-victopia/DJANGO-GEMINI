from django.urls import path
from . import views

app_name = 'planner'

urlpatterns = [
    path('', views.PlannerListView.as_view(), name='list'),
    path('create/', views.PlannerCreateView.as_view(), name='create'),
    path('<int:pk>/', views.PlannerDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', views.PlannerUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.PlannerDeleteView.as_view(), name='delete'),
    path('<int:pk>/task/add/', views.TaskCreateView.as_view(), name='task_create'),
    path('task/<int:pk>/toggle/', views.TaskToggleView.as_view(), name='task_toggle'),
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),
]
