from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import AITool

class ToolListView(ListView):
    model = AITool
    template_name = 'ai_tools/tool_list.html'
    context_object_name = 'tools'

    def get_queryset(self):
        query = self.request.GET.get('q') 
        if query:
            return AITool.objects.filter(name__icontains=query)
        return AITool.objects.all()

class ToolDetailView(DetailView):
    model = AITool
    template_name = 'ai_tools/tool_detail.html'

class ToolCreateView(CreateView):
    model = AITool
    template_name = 'ai_tools/tool_form.html'
    fields = ['name', 'company', 'category', 'is_trending']
    success_url = reverse_lazy('tool_list')