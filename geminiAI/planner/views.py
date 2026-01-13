from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView, View
from django.urls import reverse_lazy
from .models import PlannerEntry, Task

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

class TaskCreateView(CreateView):
    model = Task
    template_name = 'planner/task_form.html'
    fields = ['name']
    
    def form_valid(self, form):
        form.instance.planner_entry = get_object_or_404(PlannerEntry, pk=self.kwargs['pk'])
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('planner:detail', kwargs={'pk': self.kwargs['pk']})

class TaskToggleView(View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.is_completed = not task.is_completed
        task.save()
        return redirect('planner:detail', pk=task.planner_entry.pk)

class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'planner/task_confirm_delete.html'
    
    def get_success_url(self):
        return reverse_lazy('planner:detail', kwargs={'pk': self.object.planner_entry.pk})
