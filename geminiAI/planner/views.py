from django.shortcuts import render
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import PlannerEntry

class PlannerListView(ListView):
    model = PlannerEntry
    template_name = 'planner/planner_list.html'
    context_object_name = 'planner_entries'
    ordering = ['-created_at']

class PlannerCreateView(CreateView):
    model = PlannerEntry
    template_name = 'planner/planner_form.html'
    fields = ['title', 'description']
    success_url = reverse_lazy('planner:list')

class PlannerDetailView(DetailView):
    model = PlannerEntry
    template_name = 'planner/planner_detail.html'
    context_object_name = 'planner_entry'

class PlannerUpdateView(UpdateView):
    model = PlannerEntry
    template_name = 'planner/planner_form.html'
    fields = ['title', 'description']
    success_url = reverse_lazy('planner:list')

class PlannerDeleteView(DeleteView):
    model = PlannerEntry
    template_name = 'planner/planner_confirm_delete.html'
    success_url = reverse_lazy('planner:list')