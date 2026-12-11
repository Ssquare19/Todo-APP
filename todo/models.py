from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    priority = models.IntegerField(default=0)
    
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(title=""),
                name="title_not_empty"
            )
        ]

    def __str__(self):
        return self.title