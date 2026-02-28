from django.db import models

class AITool(models.Model):
    name = models.CharField(max_length=100)        
    company = models.CharField(max_length=100)    
    category = models.CharField(max_length=100)   
    description = models.TextField(blank=True, null=True)
    is_trending = models.BooleanField(default=False) 

    def __str__(self):
        return self.name