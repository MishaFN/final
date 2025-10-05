from django.db import models

class Tasks(models.Model):
    task = models.CharField(max_length=200)
    complete = models.BooleanField(default=False)
    time = models.DateTimeField(auto_now_add=True)   
    class Meta:
        verbose_name = 'zadacha'
        verbose_name_plural = 'zadachi' 
    def __str__(self):
        return self.task