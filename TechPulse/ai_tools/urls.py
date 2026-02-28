from django.urls import path
from .views import ToolListView, ToolCreateView, ToolDetailView

urlpatterns = [
    path('', ToolListView.as_view(), name='tool_list'),
    path('tool/add/', ToolCreateView.as_view(), name='tool_create'),
    path('tool/<int:pk>/', ToolDetailView.as_view(), name='tool_detail'),
]