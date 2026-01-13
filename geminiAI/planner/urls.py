from django.urls import path
from . import views

app_name = 'planner'

urlpatterns = [
    path('', views.PlannerListView.as_view(), name='list'),
    path('create/', views.PlannerCreateView.as_view(), name='create'),
    path('<int:pk>/', views.PlannerDetailView.as_view(), name='detail'),
    path('<int:pk>/update/', views.PlannerUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.PlannerDeleteView.as_view(), name='delete'),
]
