# content/urls.py
from django.urls import path
from .views import (
    ContentListView, ContentDetailView,
    ContentCreateView, ContentUpdateView, ContentDeleteView
)

urlpatterns = [
    path('', ContentListView.as_view(), name='content-list'),           # root → list
    path('<int:pk>/', ContentDetailView.as_view(), name='content-detail'),
    path('new/', ContentCreateView.as_view(), name='content-create'),
    path('<int:pk>/edit/', ContentUpdateView.as_view(), name='content-update'),
    path('<int:pk>/delete/', ContentDeleteView.as_view(), name='content-delete'),
]