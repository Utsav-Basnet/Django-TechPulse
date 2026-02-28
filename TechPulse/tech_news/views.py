from django.shortcuts import render
from .models import NewsArticle

def news_list(request):
    articles = NewsArticle.objects.all().order_by('-published_date')
    return render(request, 'tech_news/news_list.html', {'articles': articles})