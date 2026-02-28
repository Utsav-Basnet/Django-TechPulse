from django.db import models
from ai_tools.models import AITool 

class NewsArticle(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)
    related_tool = models.ForeignKey(AITool, on_delete=models.CASCADE, related_name='news')

    def __str__(self):
        return self.title