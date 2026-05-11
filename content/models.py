from django.db import models

class Content(models.Model):  # Changed from Book to Content
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title

    # def get_absolute_url(self):
    #     return reverse('content-detail', kwargs={'pk': self.pk})

    