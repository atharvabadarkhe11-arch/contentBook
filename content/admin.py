# content/admin.py
from django.contrib import admin
from .models import Content

@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date')  # Columns shown in the list
    list_filter = ('published_date', 'author')           # Filters on the right sidebar
    search_fields = ('title', 'author')                  # Search box at the top
    ordering = ('-published_date',)                      # Newest first (optional)