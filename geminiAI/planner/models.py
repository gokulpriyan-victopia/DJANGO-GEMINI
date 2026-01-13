from django.db import models
from django.urls import reverse

class PlannerEntry(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Planner Entry'
        verbose_name_plural = 'Planner Entries'

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('planner:detail', kwargs={'pk': self.pk})
