from django.views.generic import *
from django.urls import reverse_lazy
from .models import Content  # Changed

class ContentListView(ListView):
    model = Content
    template_name = 'content/content_list.html'      # Changed path
    context_object_name = 'contents'                 # Optional: plural

class ContentDetailView(DetailView):
    model = Content
    template_name = 'content/content_detail.html'    # Changed

class ContentCreateView(CreateView):
    model = Content
    fields = ['title', 'author', 'published_date']
    template_name = 'content/content_form.html'       # Changed
    success_url = reverse_lazy('content-list')

class ContentUpdateView(UpdateView):
    model = Content
    fields = ['title', 'author', 'published_date']
    template_name = 'content/content_form.html'       # Changed
    success_url = reverse_lazy('content-list')

class ContentDeleteView(DeleteView):
    model = Content
    template_name = 'content/content_confirm_delete.html'  # Changed
    success_url = reverse_lazy('content-list')